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
	  --fuzion-states=<file>       capture-only mode: after the first
	                               capture, apply each state listed in
	                               <file> (a JSON file in the build's krom
	                               folder, loaded as a Kha blob), let it
	                               settle, record what the runtime holds and
	                               capture <capture file>.<state>.ppm
	  --fuzion-perf-seconds=<s>    capture-only mode: after the capture and
	                               --fuzion-warmup-seconds (default 2), time
	                               every frame for at least <s> seconds and
	                               300 frames, write <capture file>.perf.json
	                               and quit (use with VSync off)

	States (Phase 3 test plan, section 6.1): each state starts from the
	authored scene, then sets
	  objects  {"<name>": {"loc": [x, y, z], "rot": [x, y, z, w]}}  (local
	           location; rotation quaternion in Iron's x, y, z, w order)
	  lights   {"<name>": {"color": [r, g, b], "strength_scale": k}}  (the
	           exported strength times k)
	  actions  {"<mesh>": {"action": "<name>", "frame_index": i, "bone": "<b>"}}
	           plays the action on the mesh's skeleton, holds it at track
	           frame i (no interpolation) and pauses it
	  cameras  {"<camera>": {"type": "perspective", "fov": f, "near": n, "far": f}}
	           makes the camera perspective with the same Iron calls as
	           Armory's Set Camera Type logic node (C20 negative control)
	and reports, per state, the values the runtime then holds (world
	positions, rotations, light colour and strength, the bone's matrix and
	its rotation about its X axis) in <capture file>.states.json.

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

	Render-target pixels are never read through kha.Image.getPixels() (Fuzion
	C13): Kinc's Direct3D 11 backend copies RowPitch * height bytes, RowPitch
	being the driver's row size including padding, into a buffer that Kha
	sizes as width * 4 * height bytes. When the driver pads rows, the copy runs
	past the buffer and corrupts Krom's heap; Krom then dies later, without a
	script exception. The probe measures how many bytes Krom copies per row and
	reads into its own buffer, large enough for the padding (readTarget). The
	diag file records the row sizes measured, including for a 4-pixel-wide
	target, the size the round-3 probe's self-test used.

	While it runs, the probe also writes <probe or capture file>.progress.json
	(frames, game and real time, the step reached, results so far) after every
	step and every half second, so a run that ends early shows how far it got.

	The world's spherical-harmonics irradiance as Iron loaded it is reported
	as "world_irradiance", for comparison with the exported file (Fuzion C10).

	Provenance: original Fuzion code, see docs/PROVENANCE.md ("FuzionProbe").
**/
class FuzionProbe extends iron.Trait {

	var probePath: String = null;
	var capturePath: String = null;
	var runSeconds = 4.0;
	var statesName: String = null;
	var perfSeconds = 0.0;
	var warmupSeconds = 2.0;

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
	var frames = 0;
	var realStart = -1.0;
	var lastProgress = -1.0;
	var progressPath: String = null;
	var lastEvent: String = null;

	// Shared by the AVTest and Level2 instances (one JavaScript runtime).
	// No initializers: __init__ runs before Haxe assigns static initializers.
	static var logLines: Array<String>;
	static var logPath: String;
	static var logDirty: Int;
	static var logHooked: Bool;
	static var lastFlush: Float;
	static inline var LOG_CAP = 4000;
	static inline var CAPTURE_TRIES = 6;
	// Seconds between log rewrites for ordinary lines (probe lines and asset
	// errors are written at once): the log file is rewritten whole each time.
	static inline var FLUSH_INTERVAL = 0.25;
	static inline var PROGRESS_INTERVAL = 0.5;
	// Bytes allowed past width * 4 per row, and after the last row, when
	// reading render targets (driver row padding is far smaller).
	static inline var ROW_SLACK = 4096;
	static inline var READ_MARGIN = 65536;
	static var STEP_TIMES = [0.2, 0.3, 0.8, 1.5, 1.6, 1.7, 2.0, 2.1, 2.2, 2.5, 2.6, 2.9, 3.2, 3.4];
	static inline var PERF_MIN_FRAMES = 300;
	static inline var STATES_LOAD_TIMEOUT = 15.0;

	// States mode.
	var states: Array<Dynamic> = null;
	var statesError: String = null;
	var settleFrames = 3;
	var stateIndex = 0;
	var settle = -1;
	var stateResults: Array<Dynamic> = [];
	var authored: Map<String, Dynamic> = new Map();

	// Performance mode.
	var perfStart = -1.0;
	var perfLast = -1.0;
	var perfMs: Array<Float> = [];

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
		progressPath = (probePath != null ? probePath : capturePath) + ".progress.json";
		if (statesName != null && probePath == null) loadStates();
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
		// Ordinary lines are written by onRender at most every FLUSH_INTERVAL
		// seconds (or here, every 200 lines, before rendering starts).
		if (probeLine || line.indexOf("Could not") >= 0 || logDirty >= 200) flushLog();
	}

	static function flushLog() {
		if (logLines == null || logPath == null) return;
		logDirty = 0;
		lastFlush = kha.Scheduler.realTime();
		saveText(logPath, logLines.join("\n") + "\n");
	}

	function readArgs() {
		#if kha_krom
		for (i in 0...Krom.getArgCount()) {
			var a = Krom.getArg(i);
			if (StringTools.startsWith(a, "--fuzion-probe=")) probePath = a.substr(15);
			else if (StringTools.startsWith(a, "--fuzion-capture=")) capturePath = a.substr(17);
			else if (StringTools.startsWith(a, "--fuzion-seconds=")) runSeconds = Std.parseFloat(a.substr(17));
			else if (StringTools.startsWith(a, "--fuzion-states=")) statesName = a.substr(16);
			else if (StringTools.startsWith(a, "--fuzion-perf-seconds=")) perfSeconds = Std.parseFloat(a.substr(22));
			else if (StringTools.startsWith(a, "--fuzion-warmup-seconds=")) warmupSeconds = Std.parseFloat(a.substr(24));
		}
		#end
	}

	function onRender(g: kha.graphics4.Graphics) {
		var now = kha.Scheduler.time();
		var real = kha.Scheduler.realTime();
		if (t0 < 0) {
			t0 = now;
			realStart = real;
		}
		var t = now - t0;
		frames++;
		if (lastReal >= 0 && t > 0.5 && !finished) frameMs.push((real - lastReal) * 1000.0);
		lastReal = real;

		if (logDirty > 0 && !(real - lastFlush < FLUSH_INTERVAL)) flushLog();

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
			writeProgress(t, kha.Scheduler.realTime(), captured ? "captured" : "capture attempt " + captureTries + " uniform");
		}

		if (probePath != null) {
			runSteps(t);
		}
		else if (statesName != null) {
			if (!finished) runStates(t, real);
		}
		else if (perfSeconds > 0) {
			if (!finished) runPerf(t, real);
		}
		else if (t > runSeconds && !finished) {
			finished = true;
			writeTimings(capturePath + ".json");
			writeProgress(t, real, "finished");
			shutdown();
		}
		if (!finished && !(real - lastProgress < PROGRESS_INTERVAL)) writeProgress(t, real, null);
	}

	// How far the probe got, rewritten after every step and every
	// PROGRESS_INTERVAL seconds: shows where a run that ended early stopped.
	function writeProgress(t: Float, real: Float, event: String) {
		lastProgress = real;
		if (event != null) lastEvent = event;
		var p = {
			frames: frames,
			game_time_s: Math.round(t * 1000) / 1000,
			real_time_s: Math.round((real - realStart) * 1000) / 1000,
			step: stepIndex,
			steps: probePath != null ? STEP_TIMES.length : 0,
			next_step_at_s: probePath != null && stepIndex < STEP_TIMES.length ? STEP_TIMES[stepIndex] : null,
			captured: captured,
			capture_tries: captureTries,
			last_event: lastEvent,
			world_irradiance: Reflect.field(res, "world_irradiance"),
			checks: Reflect.field(res, "checks")
		};
		saveText(progressPath, haxe.Json.stringify(p));
	}

	// One step per frame at most, so key down and key up land in different frames.
	function runSteps(t: Float) {
		if (stepIndex >= STEP_TIMES.length || t < STEP_TIMES[stepIndex]) return;
		var s = stepIndex;
		stepIndex++;
		runStep(s);
		writeProgress(t, kha.Scheduler.realTime(), "step " + s);
	}

	function runStep(s: Int) {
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
		return captureTo(capturePath, last, captureTries);
	}

	function captureTo(path: String, last: Bool, attempt: Int): Bool {
		var w = iron.App.w();
		var h = iron.App.h();
		// Bytes per row as Krom copies them (see C13 in the class comment).
		var row = measureRow(w);
		var stride = row.rowBytes >= w * 4 ? row.rowBytes : w * 4;
		var target = kha.Image.createRenderTarget(w, h, kha.graphics4.TextureFormat.RGBA32,
			kha.graphics4.DepthStencilFormat.DepthOnly);
		iron.RenderPath.active.renderFrame(target.g4);
		var px = readTarget(target, stride);
		target.unload();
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
				var i = sy * stride + x * 4;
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
			trace("FUZION_PROBE capture attempt " + attempt + " uniform rgba=" + mins.join(","));
			return false;
		}
		var n = Math.max(1, w * h);
		// The size the round-3 probe's self-test read with getPixels() (4 x 4).
		var row4 = measureRow(4);
		var diag = {
			attempts: attempt,
			width: w,
			height: h,
			inverted_y: flip,
			uniform: uniform,
			min_rgba: mins,
			max_rgba: maxs,
			mean_rgba: [for (c in 0...4) Math.round(sums[c] / n * 100) / 100],
			readback_test: {expected_rgba: READBACK_RGBA, got: row.first},
			row_bytes: {width: w, tight: w * 4, copied: row.rowBytes},
			row_bytes_4px: {tight: 16, copied: row4.rowBytes,
				getpixels_overrun_4x4: row4.rowBytes > 16 ? row4.rowBytes * 4 - 64 : 0}
		};
		#if kha_krom
		Krom.fileSaveBytes(path, out.getData());
		#end
		saveText(path + ".diag.json", haxe.Json.stringify(diag));
		trace("FUZION_PROBE captured " + path + " " + w + "x" + h + " invertedY=" + flip + " uniform=" + uniform
			+ " row bytes " + row.rowBytes + " (tight " + (w * 4) + ")");
		return true;
	}

	static var READBACK_RGBA = [0x20, 0x60, 0xA0, 0xFF];

	// Reads a render target into a buffer with room for stride + ROW_SLACK
	// bytes per row, so a copy of RowPitch * height bytes always fits (C13).
	static function readTarget(img: kha.Image, stride: Int): haxe.io.Bytes {
		#if kha_krom
		var b = haxe.io.Bytes.alloc((stride + ROW_SLACK) * img.height + READ_MARGIN);
		Krom.getRenderTargetPixels(@:privateAccess img.renderTarget_, b.getData());
		return b;
		#else
		return img.getPixels();
		#end
	}

	// Measures how many bytes Krom copies for one row of an RGBA32 render
	// target of width w: a one-row target, cleared to READBACK_RGBA, is read
	// into buffers prefilled with two different sentinel bytes; the last byte
	// that differs from its sentinel in either buffer ends the copy. Also
	// returns the first pixel read, the read-back self-test.
	static function measureRow(w: Int): {rowBytes: Int, first: Array<Int>} {
		#if kha_krom
		var rt = kha.Image.createRenderTarget(w, 1, kha.graphics4.TextureFormat.RGBA32);
		rt.g4.begin();
		rt.g4.clear(kha.Color.fromBytes(READBACK_RGBA[0], READBACK_RGBA[1], READBACK_RGBA[2], READBACK_RGBA[3]));
		rt.g4.end();
		var size = w * 4 + ROW_SLACK + READ_MARGIN;
		var last = -1;
		var first: Array<Int> = null;
		for (sentinel in [0x5A, 0xA5]) {
			var b = haxe.io.Bytes.alloc(size);
			b.fill(0, size, sentinel);
			Krom.getRenderTargetPixels(@:privateAccess rt.renderTarget_, b.getData());
			var i = size - 1;
			while (i >= 0 && b.get(i) == sentinel) i--;
			if (i > last) last = i;
			if (first == null) first = [b.get(0), b.get(1), b.get(2), b.get(3)];
		}
		rt.unload();
		return {rowBytes: last + 1, first: first};
		#else
		return {rowBytes: w * 4, first: null};
		#end
	}

	// ------------------------------------------------------------------
	// States mode.

	function loadStates() {
		iron.data.Data.getBlob(statesName, function(b: kha.Blob) {
			try {
				var spec: Dynamic = haxe.Json.parse(b.toString());
				if (spec.settle_frames != null) settleFrames = spec.settle_frames;
				states = spec.states;
				trace("FUZION_PROBE states loaded " + states.length);
			}
			catch (e: Dynamic) {
				statesError = "could not parse " + statesName + ": " + Std.string(e);
				trace("FUZION_PROBE states error " + statesError);
			}
		});
	}

	function runStates(t: Float, real: Float) {
		if (!captured) return;
		if (states == null) {
			if (statesError != null || t > STATES_LOAD_TIMEOUT) {
				if (statesError == null) statesError = statesName + " was not loaded within " + STATES_LOAD_TIMEOUT + " s";
				finishStates(t, real);
			}
			return;
		}
		if (stateIndex >= states.length) {
			finishStates(t, real);
			return;
		}
		var st: Dynamic = states[stateIndex];
		if (settle < 0) {
			restoreAuthored();
			var problems = applyState(st);
			Reflect.setField(st, "_problems", problems);
			settle = settleFrames;
			writeProgress(t, real, "state " + st.name + " applied");
			return;
		}
		if (settle > 0) {
			settle--;
			return;
		}
		var r = recordState(st);
		var path = capturePath + "." + st.name + ".ppm";
		r.capture = captureTo(path, true, 1) ? path : null;
		stateResults.push(r);
		trace("FUZION_PROBE state " + st.name + " recorded");
		writeProgress(t, real, "state " + st.name + " captured");
		stateIndex++;
		settle = -1;
	}

	function finishStates(t: Float, real: Float) {
		finished = true;
		restoreAuthored();
		saveText(capturePath + ".states.json", haxe.Json.stringify({
			states_file: statesName, settle_frames: settleFrames, error: statesError, states: stateResults}));
		writeTimings(capturePath + ".json");
		writeProgress(t, real, "states finished");
		shutdown();
	}

	function findObject(name: String): Object {
		var l = Scene.active.getLight(name);
		return l != null ? l : Scene.active.getChild(name);
	}

	// Remembers an object's authored transform (and a light's colour and
	// strength, and a skeleton's action) the first time a state changes it.
	function remember(name: String, o: Object) {
		if (authored.exists(name)) return;
		var a: Dynamic = {
			loc: [o.transform.loc.x, o.transform.loc.y, o.transform.loc.z],
			rot: [o.transform.rot.x, o.transform.rot.y, o.transform.rot.z, o.transform.rot.w]
		};
		if (Std.isOfType(o, iron.object.LightObject)) {
			var l = cast(o, iron.object.LightObject);
			a.color = [l.data.raw.color[0], l.data.raw.color[1], l.data.raw.color[2]];
			a.strength = l.data.raw.strength;
		}
		if (o.animation != null) a.action = o.animation.action;
		if (Std.isOfType(o, iron.object.CameraObject)) {
			var raw = cast(o, iron.object.CameraObject).data.raw;
			a.cam = {ortho: raw.ortho == null ? null : [raw.ortho[0], raw.ortho[1], raw.ortho[2], raw.ortho[3]],
				fov: raw.fov, near: raw.near_plane, far: raw.far_plane};
		}
		authored.set(name, a);
	}

	function restoreAuthored() {
		for (name in authored.keys()) {
			var o = findObject(name);
			if (o == null) continue;
			var a: Dynamic = authored.get(name);
			o.transform.loc.set(a.loc[0], a.loc[1], a.loc[2]);
			o.transform.rot.set(a.rot[0], a.rot[1], a.rot[2], a.rot[3]);
			o.transform.buildMatrix();
			if (a.color != null) {
				var l = cast(o, iron.object.LightObject);
				for (i in 0...3) l.data.raw.color[i] = a.color[i];
				l.data.raw.strength = a.strength;
			}
			if (o.animation != null && a.action != null) {
				o.animation.play(a.action);
				o.animation.resume();
			}
			if (a.cam != null && Std.isOfType(o, iron.object.CameraObject)) {
				var c = cast(o, iron.object.CameraObject);
				var raw = c.data.raw;
				if (a.cam.ortho != null) {
					var ortho = new kha.arrays.Float32Array(4);
					for (i in 0...4) ortho[i] = a.cam.ortho[i];
					raw.ortho = ortho;
				}
				else raw.ortho = null;
				raw.fov = a.cam.fov;
				raw.near_plane = a.cam.near;
				raw.far_plane = a.cam.far;
				c.buildProjection();
			}
		}
	}

	function applyState(st: Dynamic): Array<String> {
		var problems: Array<String> = [];
		var objs: Dynamic = st.objects;
		if (objs != null) for (name in Reflect.fields(objs)) {
			var o = findObject(name);
			if (o == null) { problems.push("no object " + name); continue; }
			remember(name, o);
			var spec: Dynamic = Reflect.field(objs, name);
			if (spec.loc != null) o.transform.loc.set(spec.loc[0], spec.loc[1], spec.loc[2]);
			if (spec.rot != null) o.transform.rot.set(spec.rot[0], spec.rot[1], spec.rot[2], spec.rot[3]);
			o.transform.buildMatrix();
		}
		var lights: Dynamic = st.lights;
		if (lights != null) for (name in Reflect.fields(lights)) {
			var l = Scene.active.getLight(name);
			if (l == null) { problems.push("no light " + name); continue; }
			remember(name, l);
			var spec: Dynamic = Reflect.field(lights, name);
			if (spec.color != null) for (i in 0...3) l.data.raw.color[i] = spec.color[i];
			if (spec.strength_scale != null) {
				var a: Dynamic = authored.get(name);
				l.data.raw.strength = a.strength * spec.strength_scale;
			}
		}
		var actions: Dynamic = st.actions;
		if (actions != null) for (name in Reflect.fields(actions)) {
			var o = Scene.active.getChild(name);
			if (o == null || o.animation == null) { problems.push("no animated object " + name); continue; }
			remember(name, o);
			var spec: Dynamic = Reflect.field(actions, name);
			var err = holdFrame(o.animation, spec.action, spec.frame_index);
			if (err != null) problems.push(name + ": " + err);
		}
		var cams: Dynamic = st.cameras;
		if (cams != null) for (name in Reflect.fields(cams)) {
			var o = Scene.active.getChild(name);
			if (o == null || !Std.isOfType(o, iron.object.CameraObject)) { problems.push("no camera " + name); continue; }
			remember(name, o);
			var spec: Dynamic = Reflect.field(cams, name);
			if (spec.type != "perspective") { problems.push(name + ": camera type " + spec.type + " not handled"); continue; }
			// What SetCameraTypeNode does for 'Perspective'
			var c = cast(o, iron.object.CameraObject);
			c.data.raw.ortho = null;
			c.data.raw.fov = spec.fov;
			c.data.raw.near_plane = spec.near;
			c.data.raw.far_plane = spec.far;
			c.buildProjection();
		}
		return problems;
	}

	// Plays the action and holds it exactly at track frame i: Iron's
	// Animation.setFrame() assumes a track's first frame is 0, so the frame
	// index and time are set from the track itself, and one zero-length
	// update samples the pose before the animation is paused.
	function holdFrame(anim: iron.object.Animation, action: String, i: Int): String {
		anim.play(action, null, 0.0, 1.0, true);
		#if arm_skin
		if (Std.isOfType(anim, iron.object.BoneAnimation)) {
			var ba = cast(anim, iron.object.BoneAnimation);
			// Typed, not Dynamic: kha.arrays.Uint32Array is a byte view on Krom, so
			// frames[i] only reads a value through the abstract's array access.
			var track: iron.data.SceneFormat.TTrack = null;
			@:privateAccess for (b in ba.skeletonBones) if (b.anim != null) { track = b.anim.tracks[0]; break; }
			if (track == null) return "action " + action + " has no bone track";
			if (i < 0 || i >= track.frames.length) return "frame_index " + i + " outside 0.." + (track.frames.length - 1);
			ba.frameIndex = i;
			@:privateAccess ba.time = track.frames[i] * ba.frameTime;
			ba.update(0.0);
			ba.pause();
			return null;
		}
		#end
		return "not a skeleton animation";
	}

	function recordState(st: Dynamic): Dynamic {
		var r: Dynamic = {name: st.name, frame: frames, problems: Reflect.field(st, "_problems")};
		var objs: Dynamic = {};
		var objSpec: Dynamic = st.objects;
		if (objSpec != null) for (name in Reflect.fields(objSpec)) {
			var o = findObject(name);
			if (o == null) continue;
			var q = o.transform.rot;
			Reflect.setField(objs, name, {world_loc: [o.transform.worldx(), o.transform.worldy(), o.transform.worldz()],
				rot: [q.x, q.y, q.z, q.w]});
		}
		r.objects = objs;
		var lights: Dynamic = {};
		var lightSpec: Dynamic = st.lights;
		if (lightSpec != null) for (name in Reflect.fields(lightSpec)) {
			var l = Scene.active.getLight(name);
			if (l == null) continue;
			Reflect.setField(lights, name, {color: [l.data.raw.color[0], l.data.raw.color[1], l.data.raw.color[2]],
				strength: l.data.raw.strength, authored_strength: (authored.get(name): Dynamic).strength});
		}
		r.lights = lights;
		r.light_matrices = lightMatrices();
		var acts: Dynamic = {};
		var actSpec: Dynamic = st.actions;
		if (actSpec != null) for (name in Reflect.fields(actSpec)) {
			var o = Scene.active.getChild(name);
			var spec: Dynamic = Reflect.field(actSpec, name);
			Reflect.setField(acts, name, boneReport(o, spec.bone));
		}
		r.actions = acts;
		r.camera = cameraReport();
		return r;
	}

	// The active camera as Iron uses it this frame (C18): the exported planes
	// and ortho box, the projection matrix built from them (column by column),
	// and the camera's properties (the C18 scenes store Get Camera Scale's
	// result there with a Set Property logic node).
	function cameraReport(): Dynamic {
		var cam = Scene.active.camera;
		if (cam == null) return null;
		var raw = cam.data.raw;
		var m = cam.P;
		var v = cam.V;
		var props: Dynamic = {};
		if (cam.properties != null) for (k in cam.properties.keys()) Reflect.setField(props, k, cam.properties.get(k));
		return {name: cam.name, ortho: raw.ortho == null ? null : [raw.ortho[0], raw.ortho[1], raw.ortho[2], raw.ortho[3]],
			near: raw.near_plane, far: raw.far_plane, fov: raw.fov,
			// C20: the flag the Fuzion extension writes for the full-screen World pass
			fz_ortho_world: Reflect.field(raw, "fz_ortho_world") == true,
			world_loc: [cam.transform.worldx(), cam.transform.worldy(), cam.transform.worldz()],
			p: [m._00, m._01, m._02, m._03, m._10, m._11, m._12, m._13,
				m._20, m._21, m._22, m._23, m._30, m._31, m._32, m._33],
			v: [v._00, v._01, v._02, v._03, v._10, v._11, v._12, v._13,
				v._20, v._21, v._22, v._23, v._30, v._31, v._32, v._33],
			properties: props};
	}

	// Every light's own view-projection matrix as Iron built it for this
	// frame (the matrix its shadow map is drawn with), in Scene.active.lights
	// order, column by column as Kha uploads a matrix. Shadow uniforms that
	// read RenderPath.active.light hold whichever light was drawn last, so a
	// test that redraws the shadow maps needs each light's matrix from here.
	function lightMatrices(): Array<Dynamic> {
		var out: Array<Dynamic> = [];
		for (l in Scene.active.lights) {
			var m = l.VP;
			out.push({name: l.name, type: l.data.raw.type, visible: l.visible, cast_shadow: l.data.raw.cast_shadow,
				near: l.data.raw.near_plane, far: l.data.raw.far_plane,
				vp: [m._00, m._01, m._02, m._03, m._10, m._11, m._12, m._13,
					m._20, m._21, m._22, m._23, m._30, m._31, m._32, m._33]});
		}
		return out;
	}

	function boneReport(o: Object, boneName: String): Dynamic {
		#if arm_skin
		if (o == null || o.animation == null || !Std.isOfType(o.animation, iron.object.BoneAnimation)) return null;
		var anim = cast(o.animation, iron.object.BoneAnimation);
		var bone = anim.getBone(boneName);
		if (bone == null) return {error: "no bone " + boneName};
		var m = anim.getBoneMat(bone);
		if (m == null) return {error: "no matrix for bone " + boneName};
		return {action: anim.action, frame_index: anim.frameIndex, paused: anim.paused,
			// Rotation about the bone's X axis: atan2(row 2 col 1, row 1 col 1); Iron's _cr is column c, row r.
			angle_x: Math.atan2(m._12, m._11),
			matrix: [m._00, m._01, m._02, m._03, m._10, m._11, m._12, m._13, m._20, m._21, m._22, m._23, m._30, m._31, m._32, m._33]};
		#else
		return {error: "built without skinning"};
		#end
	}

	// ------------------------------------------------------------------
	// Performance mode.

	function runPerf(t: Float, real: Float) {
		if (!captured || t < warmupSeconds) return;
		if (perfStart < 0) {
			perfStart = real;
			perfLast = real;
			writeProgress(t, real, "timing started");
			return;
		}
		perfMs.push((real - perfLast) * 1000.0);
		perfLast = real;
		if (real - perfStart >= perfSeconds && perfMs.length >= PERF_MIN_FRAMES) {
			finished = true;
			var sorted = perfMs.copy();
			sorted.sort(function(a, b) return a < b ? -1 : (a > b ? 1 : 0));
			var n = sorted.length;
			var sum = 0.0;
			for (x in sorted) sum += x;
			var perf = {
				frames: n,
				seconds: Math.round((real - perfStart) * 1000) / 1000,
				mean_ms: sum / n,
				p50_ms: sorted[Std.int(n * 0.5)],
				p95_ms: sorted[Std.int(Math.min(n - 1, n * 0.95))],
				p99_ms: sorted[Std.int(Math.min(n - 1, n * 0.99))],
				min_ms: sorted[0],
				max_ms: sorted[n - 1],
				warmup_seconds: warmupSeconds,
				width: iron.App.w(),
				height: iron.App.h(),
				system: kha.System.systemId,
				display_hz: kha.Display.primary != null ? kha.Display.primary.frequency : -1
			};
			saveText(capturePath + ".perf.json", haxe.Json.stringify(perf));
			trace("FUZION_PROBE perf " + haxe.Json.stringify(perf));
			writeTimings(capturePath + ".json");
			writeProgress(t, real, "timing finished");
			shutdown();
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
