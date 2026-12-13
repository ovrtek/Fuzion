package arm;

import iron.Scene;
import iron.object.Object;
import iron.system.Input;
import kha.input.KeyCode;

/**
	Fuzion Engine runtime probe: a test-only trait used by
	tools/baseline/fuzion_baseline.py to verify a Krom build automatically.

	It does nothing unless Krom is started with one of these arguments
	(Armory's Play button passes none, so the trait is inert in normal use):

	  --fuzion-probe=<file.json>   run the scripted gameplay checks below and
	                               write the results as JSON
	  --fuzion-capture=<file.ppm>  render one frame into a render target and
	                               save it as a binary PPM (RGB, top row first)
	  --fuzion-seconds=<s>         seconds to run before quitting in
	                               capture-only mode (default 4)

	Gameplay checks (scene objects named as in the harness's AVTest scene):
	  traits      SimpleRotateObject rotates "Crate" while R is held
	  movement    holding W moves the rig "AV_Rig" (Keyboard down -> Translate Object)
	  objectanim  "Crate" location changes (object action)
	  skeletal    bone "Arm" of the skinned mesh "AV_Frame" changes
	  physics     rigid body "PhysBox" falls and comes to rest on "Ground"
	  logic+input Space -> Spawn Object (Bullet count grows),
	              gamepad Cross -> Apply Impulse (PhysBox rises),
	              left mouse -> Print, N -> Set Scene "Level2"
	Input is injected through Iron's own (private) input listeners, the same
	entry points Kha's real device callbacks use.

	Every line the game logs through Krom.log from script start-up on (this
	trait's FUZION_PROBE lines, the logic nodes' Print output, Kha's asset
	errors such as "Could not load blob(s)") is also written to
	<probe file>.log (or <capture file>.log): on Windows, Krom's console
	output never reaches a redirected log, because Kinc writes it with
	WriteConsoleW, and a missing asset otherwise leaves no trace at all.

	The capture also records <capture file>.diag.json: pixel statistics of the
	captured frame and a read-back self-test (a render target cleared to a
	known colour and read back), so a uniform (e.g. all-black) capture can be
	told apart from a broken read-back. A uniform frame is retried on later
	frames, up to 6 times.

	The world's spherical-harmonics irradiance as Iron loaded it is reported
	as "world_irradiance", for comparison with the exported file (Fuzion C10).

	Provenance: original Fuzion code, see docs/PROVENANCE.md ("FuzionProbe").
**/
class FuzionProbe extends iron.Trait {

	var probePath: String = null;
	var capturePath: String = null;
	var runSeconds = 4.0;

	var t0 = -1.0;
	var lastReal = -1.0;
	var frameMs: Array<Float> = [];
	var stepIndex = 0;
	var captured = false;
	var finished = false;
	var res: Dynamic = {};
	var v: Map<String, Float> = new Map();
	var isLevel2 = false;

	var captureTries = 0;
	var authoredPhysZ = Math.NaN;

	// Shared by the AVTest and Level2 instances (one JavaScript runtime).
	// No initializers: __init__ runs before Haxe assigns static initializers.
	static var logLines: Array<String>;
	static var logPath: String;
	static var logDirty: Int;
	static var logHooked: Bool;
	static inline var LOG_CAP = 4000;
	static inline var CAPTURE_TRIES = 6;

	// Runs when krom.js loads, before Kha and Iron start, so that asset errors
	// raised while the first scene loads are kept too.
	static function __init__() {
		#if kha_krom
		var path: String = null;
		for (i in 0...Krom.getArgCount()) {
			var a = Krom.getArg(i);
			if (StringTools.startsWith(a, "--fuzion-probe=")) path = a.substr(15);
			else if (path == null && StringTools.startsWith(a, "--fuzion-capture=")) path = a.substr(17);
		}
		if (path == null) return;
		logPath = path + ".log";
		logLines = [];
		logDirty = 0;
		try {
			var original: Dynamic = js.Syntax.code("Krom.log");
			var hook = function(s: Dynamic) {
				appendLog(Std.string(s));
				js.Syntax.code("{0}.call(Krom, {1})", original, s);
			};
			js.Syntax.code("Krom.log = {0}", hook);
			logHooked = true;
		}
		catch (e: Dynamic) {
			logHooked = false;
		}
		#end
	}

	public function new() {
		super();
		readArgs();
		if (probePath == null && capturePath == null) return;
		if (logHooked != true) captureTraces();
		notifyOnInit(function() {
			var name = Scene.active.raw.name;
			// JSON builds name the scene "Level2.json", binary builds "Level2".
			isLevel2 = name == "Level2" || StringTools.startsWith(name, "Level2.");
			trace("FUZION_PROBE start scene=" + name + " object=" + object.name);
		});
		notifyOnRender(onRender);
	}

	// Fallback when Krom.log could not be wrapped: keeps the trace output only.
	function captureTraces() {
		if (logLines == null) {
			logLines = [];
			logDirty = 0;
			logPath = (probePath != null ? probePath : capturePath) + ".log";
		}
		logHooked = true;
		var previous = haxe.Log.trace;
		haxe.Log.trace = function(v: Dynamic, ?infos: haxe.PosInfos) {
			appendLog(Std.string(v));
			previous(v, infos);
		};
	}

	static function appendLog(line: String) {
		if (logLines == null) return;
		var probeLine = line.indexOf("FUZION_PROBE") >= 0;
		if (logLines.length >= LOG_CAP && !probeLine) return;
		logLines.push(line);
		logDirty++;
		if (probeLine || line.indexOf("Could not") >= 0 || line.indexOf("rror") >= 0 || logDirty >= 25) flushLog();
	}

	static function flushLog() {
		if (logLines == null || logPath == null) return;
		logDirty = 0;
		saveText(logPath, logLines.join("\n") + "\n");
	}

	function readArgs() {
		#if kha_krom
		for (i in 0...Krom.getArgCount()) {
			var a = Krom.getArg(i);
			if (StringTools.startsWith(a, "--fuzion-probe=")) probePath = a.substr(15);
			else if (StringTools.startsWith(a, "--fuzion-capture=")) capturePath = a.substr(17);
			else if (StringTools.startsWith(a, "--fuzion-seconds=")) runSeconds = Std.parseFloat(a.substr(17));
		}
		#end
	}

	function onRender(g: kha.graphics4.Graphics) {
		var now = kha.Scheduler.time();
		var real = kha.Scheduler.realTime();
		if (t0 < 0) t0 = now;
		var t = now - t0;
		if (lastReal >= 0 && t > 0.5 && !finished) frameMs.push((real - lastReal) * 1000.0);
		lastReal = real;

		if (logDirty > 0) flushLog();

		if (isLevel2) {
			if (t > 0.5 && !finished) {
				finished = true;
				trace("FUZION_PROBE scene_loaded Level2");
				if (probePath != null) saveText(probePath + ".level2.json", '{"scene_loaded": "Level2"}');
				shutdown();
			}
			return;
		}

		if (capturePath != null && !captured && t > 1.0 + captureTries * 0.25) {
			captureTries++;
			captured = capture(captureTries == CAPTURE_TRIES);
		}

		if (probePath != null) {
			runSteps(t);
		}
		else if (t > runSeconds && !finished) {
			finished = true;
			writeTimings(capturePath + ".json");
			shutdown();
		}
	}

	// One step per frame at most, so key down and key up land in different frames.
	function runSteps(t: Float) {
		var schedule = [0.2, 0.3, 0.8, 1.5, 1.6, 1.7, 2.0, 2.1, 2.2, 2.5, 2.6, 2.9, 3.2, 3.4];
		if (stepIndex >= schedule.length || t < schedule[stepIndex]) return;
		var s = stepIndex;
		stepIndex++;
		var kb = Input.getKeyboard();
		var mouse = Input.getMouse();
		var pad = Input.getGamepad(0);
		switch (s) {
			case 0:
				record("start");
				recordIrradiance();
				authoredPhysZ = authoredZ("PhysBox");
			case 1:
				@:privateAccess kb.downListener(KeyCode.R);
				@:privateAccess kb.downListener(KeyCode.W);
			case 2:
				@:privateAccess kb.upListener(KeyCode.R);
				@:privateAccess kb.upListener(KeyCode.W);
			case 3:
				record("after");
				check("character_movement", "Holding W moved AV_Rig (Keyboard -> Translate Object)", Math.abs(v["after_rig_y"] - v["start_rig_y"]) > 0.2);
				check("traits_keyboard", "Crate rotated while R was held (SimpleRotateObject)", v["start_crate_rot"] != v["after_crate_rot"]);
				check("object_animation", "Crate location changed (object action)", Math.abs(v["start_crate_z"] - v["after_crate_z"]) > 1e-4);
				check("skeletal_animation", "Bone Arm of AV_Frame changed over time", v["start_bone"] != v["after_bone"] && !Math.isNaN(v["after_bone"]));
			case 4: @:privateAccess kb.downListener(KeyCode.Space);
			case 5: @:privateAccess kb.upListener(KeyCode.Space);
			case 6:
				record("spawned");
				check("logic_keyboard_spawn", "Space spawned a Bullet (Keyboard -> Spawn Object)", v["spawned_bullets"] > v["start_bullets"]);
			case 7: @:privateAccess mouse.downListener(0, Std.int(iron.App.w() / 2), Std.int(iron.App.h() / 2));
			case 8: @:privateAccess mouse.upListener(0, Std.int(iron.App.w() / 2), Std.int(iron.App.h() / 2));
			case 9:
				record("before_impulse");
				// Iron's first frame after loading advances the clock by the whole
				// loading time (Time.lastTime starts at 0), so the box may already
				// have landed at step 0: compare with its authored height instead.
				v["authored_phys_z"] = authoredPhysZ;
				check("physics_fall", "PhysBox fell from its authored height and rests above Ground",
					v["after_phys_z"] < authoredPhysZ - 0.5 && v["after_phys_z"] > 0.2
					&& Math.abs(v["before_impulse_phys_z"] - v["after_phys_z"]) < 0.05);
				@:privateAccess pad.buttonListener(0, 1.0); // 0 = cross
			case 10: @:privateAccess pad.buttonListener(0, 0.0);
			case 11:
				record("after_impulse");
				check("logic_gamepad_impulse", "Gamepad Cross raised PhysBox (Gamepad -> Apply Impulse)", v["after_impulse_phys_z"] > v["before_impulse_phys_z"] + 0.2);
			case 12:
				Reflect.setField(res, "values", mapToObject(v));
				writeTimings(null);
				saveText(probePath, haxe.Json.stringify(res));
				trace("FUZION_PROBE result " + haxe.Json.stringify(res));
			case 13:
				// Scene transition: the Level2 instance of this trait reports and quits.
				@:privateAccess kb.downListener(KeyCode.N);
			default:
		}
	}

	function record(prefix: String) {
		var crate = Scene.active.getChild("Crate");
		var phys = Scene.active.getChild("PhysBox");
		if (crate != null) {
			var q = crate.transform.rot;
			v[prefix + "_crate_rot"] = q.x * 1000 + q.y * 100 + q.z * 10 + q.w;
			v[prefix + "_crate_z"] = crate.transform.worldz();
		}
		if (phys != null) v[prefix + "_phys_z"] = phys.transform.worldz();
		var rig = Scene.active.getChild("AV_Rig");
		if (rig != null) v[prefix + "_rig_y"] = rig.transform.worldy();
		v[prefix + "_bone"] = boneSignature();
		var bullets = 0;
		for (o in Scene.active.getChildren(true)) if (StringTools.startsWith(o.name, "Bullet")) bullets++;
		v[prefix + "_bullets"] = bullets;
	}

	function authoredZ(name: String): Float {
		var o = Scene.active.getChild(name);
		if (o == null || o.raw == null || o.raw.transform == null) return Math.NaN;
		return iron.math.Mat4.fromFloat32Array(o.raw.transform.values).getLoc().z;
	}

	function recordIrradiance() {
		var world = Scene.active.world;
		if (world == null || world.probe == null || world.probe.irradiance == null) return;
		var irr = world.probe.irradiance;
		Reflect.setField(res, "world_irradiance", [for (i in 0...irr.length) irr[i]]);
	}

	function boneSignature(): Float {
		#if arm_skin
		var body = Scene.active.getChild("AV_Frame");
		if (body == null || body.animation == null) return Math.NaN;
		var anim = cast(body.animation, iron.object.BoneAnimation);
		var bone = anim.getBone("Arm");
		if (bone == null) return Math.NaN;
		var m = anim.getBoneMat(bone);
		if (m == null) return Math.NaN;
		return m._00 + m._01 * 3 + m._02 * 5 + m._10 * 7 + m._11 * 11 + m._12 * 13 + m._20 * 17 + m._21 * 19 + m._22 * 23;
		#else
		return Math.NaN;
		#end
	}

	function check(id: String, description: String, ok: Bool) {
		var checks: Array<Dynamic> = Reflect.field(res, "checks");
		if (checks == null) {
			checks = [];
			Reflect.setField(res, "checks", checks);
		}
		checks.push({id: id, description: description, ok: ok});
		trace("FUZION_PROBE check " + id + " " + (ok ? "PASS" : "FAIL") + " - " + description);
	}

	function writeTimings(path: String) {
		var sorted = frameMs.copy();
		sorted.sort(function(a, b) return a < b ? -1 : (a > b ? 1 : 0));
		var n = sorted.length;
		var sum = 0.0;
		for (x in sorted) sum += x;
		var timings = {
			frames: n,
			mean_ms: n > 0 ? sum / n : -1.0,
			p50_ms: n > 0 ? sorted[Std.int(n * 0.5)] : -1.0,
			p95_ms: n > 0 ? sorted[Std.int(Math.min(n - 1, n * 0.95))] : -1.0,
			max_ms: n > 0 ? sorted[n - 1] : -1.0,
			width: iron.App.w(),
			height: iron.App.h(),
			system: kha.System.systemId
		};
		Reflect.setField(res, "frame_timings", timings);
		if (path != null) saveText(path, haxe.Json.stringify(timings));
	}

	// Renders one frame into a render target and saves it. Returns false when
	// the frame is uniform and another try is left.
	function capture(last: Bool): Bool {
		var w = iron.App.w();
		var h = iron.App.h();
		var target = kha.Image.createRenderTarget(w, h, kha.graphics4.TextureFormat.RGBA32,
			kha.graphics4.DepthStencilFormat.DepthOnly);
		iron.RenderPath.active.renderFrame(target.g4);
		var px = target.getPixels();
		var flip = kha.Image.renderTargetsInvertedY();
		var header = haxe.io.Bytes.ofString("P6\n" + w + " " + h + "\n255\n");
		var out = haxe.io.Bytes.alloc(header.length + w * h * 3);
		out.blit(0, header, 0, header.length);
		var o = header.length;
		var mins = [255, 255, 255, 255];
		var maxs = [0, 0, 0, 0];
		var sums = [0.0, 0.0, 0.0, 0.0];
		for (y in 0...h) {
			var sy = flip ? (h - 1 - y) : y;
			for (x in 0...w) {
				var i = (sy * w + x) * 4;
				for (c in 0...4) {
					var b = px.get(i + c);
					if (b < mins[c]) mins[c] = b;
					if (b > maxs[c]) maxs[c] = b;
					sums[c] += b;
				}
				out.set(o++, px.get(i));
				out.set(o++, px.get(i + 1));
				out.set(o++, px.get(i + 2));
			}
		}
		var uniform = mins[0] == maxs[0] && mins[1] == maxs[1] && mins[2] == maxs[2];
		if (uniform && !last) {
			trace("FUZION_PROBE capture attempt " + captureTries + " uniform rgba=" + mins.join(","));
			return false;
		}
		var n = Math.max(1, w * h);
		var diag = {
			attempts: captureTries,
			width: w,
			height: h,
			inverted_y: flip,
			uniform: uniform,
			min_rgba: mins,
			max_rgba: maxs,
			mean_rgba: [for (c in 0...4) Math.round(sums[c] / n * 100) / 100],
			readback_test: readbackTest()
		};
		#if kha_krom
		Krom.fileSaveBytes(capturePath, out.getData());
		#end
		saveText(capturePath + ".diag.json", haxe.Json.stringify(diag));
		trace("FUZION_PROBE captured " + capturePath + " " + w + "x" + h + " invertedY=" + flip + " uniform=" + uniform);
		return true;
	}

	// Clears a small render target to a known colour and reads it back.
	static function readbackTest(): Dynamic {
		try {
			var rt = kha.Image.createRenderTarget(4, 4, kha.graphics4.TextureFormat.RGBA32);
			rt.g4.begin();
			rt.g4.clear(kha.Color.fromBytes(0x20, 0x60, 0xA0, 0xFF));
			rt.g4.end();
			var p = rt.getPixels();
			return {expected_rgba: [0x20, 0x60, 0xA0, 0xFF], got: [p.get(0), p.get(1), p.get(2), p.get(3)]};
		}
		catch (e: Dynamic) {
			return {error: Std.string(e)};
		}
	}

	static function mapToObject(m: Map<String, Float>): Dynamic {
		var o = {};
		for (k in m.keys()) Reflect.setField(o, k, m[k]);
		return o;
	}

	static function saveText(path: String, text: String) {
		#if kha_krom
		Krom.fileSaveBytes(path, haxe.io.Bytes.ofString(text).getData());
		#end
	}

	static function shutdown() {
		flushLog();
		#if kha_krom
		Krom.requestShutdown();
		#end
	}
}
