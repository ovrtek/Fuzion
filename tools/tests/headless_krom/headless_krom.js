// Fuzion Engine - run a compiled Krom game (krom.js) under Node.js, without a GPU.
//
//   node headless_krom.js <krom dir> <report.json> [--frames N] [--seconds S]
//        [--row-pitch-align BYTES] [-- <arguments the game sees after the Krom executable>]
//
// The game's JavaScript (Kha, Iron, Armory, the project's traits and logic
// nodes, Ammo physics) runs unchanged in its own V8 context, as in Krom, with
// a Krom object that serves files from <krom dir> and accepts every graphics
// and audio call without drawing or playing anything. Frames advance by 1/60 s
// of simulated time.
//
// What this can show: scene loading, trait and logic-node execution, input
// handling as the probe injects it, physics, animation, scene switches, every
// file the game asks for (and which are missing), and script exceptions.
// What it cannot show: anything the GPU or the native runtime decides
// (rendering, shader compilation, captured pixels, native errors, audio).
// It is a diagnostic aid; the real Krom run stays the acceptance test.
//
// One native behaviour is modelled because it can kill Krom without a script
// exception (Fuzion C13): Krom.getRenderTargetPixels copies RowPitch * height
// bytes into the buffer it is given (Kinc's Direct3D 11 backend), RowPitch
// being the row size rounded up by the driver. The stand-in rounds rows up to
// --row-pitch-align bytes (default 256, as many Direct3D 11 drivers do; 1 =
// tight rows, as OpenGL), fills cleared colours and padding (0xCD), and treats
// a buffer smaller than the copy as the heap overrun it is on Windows: the
// run stops there and the report names it under native_errors.
//
// The report lists every Krom call by name, file requests, log lines,
// exceptions, frames run and whether the game asked to quit.
//
// Keep this file to syntax Node.js 8.9 understands (the SDK bundles old Node).
// Provenance: original Fuzion code (docs/PROVENANCE.md).
'use strict';

var fs = require('fs');
var path = require('path');
var vm = require('vm');

function usage() {
	process.stderr.write('usage: node headless_krom.js <krom dir> <report.json> [--frames N] [--seconds S] [--row-pitch-align BYTES] [-- game args]\n');
	process.exit(2);
}

var argv = process.argv.slice(2);
if (argv.length < 2) usage();
var kromDir = path.resolve(argv[0]);
var reportPath = path.resolve(argv[1]);
var maxFrames = 3000;
var maxWallSeconds = 300;
var gameArgs = [];
var rowPitchAlign = 256;
for (var i = 2; i < argv.length; i++) {
	if (argv[i] === '--frames') maxFrames = parseInt(argv[++i], 10);
	else if (argv[i] === '--seconds') maxWallSeconds = parseFloat(argv[++i]);
	else if (argv[i] === '--row-pitch-align') rowPitchAlign = Math.max(1, parseInt(argv[++i], 10));
	else if (argv[i] === '--') { gameArgs = argv.slice(i + 1); break; }
	else usage();
}

var report = {
	krom_dir: kromDir,
	game_args: gameArgs,
	frames: 0,
	simulated_seconds: 0,
	shutdown_requested: false,
	stopped: null,
	exceptions: [],
	native_errors: [],  // what would corrupt memory in the native Krom
	crashed: null,      // the first of them: the run stops there
	row_pitch_align: rowPitchAlign,
	log: [],
	files: [],          // {call, path, found}
	missing_files: [],
	krom_calls: {},     // name -> count
	unimplemented: [],  // Krom functions called that this stand-in does not model
	window: null,
	// Light and world uniforms as the game uploads them (names in UNIFORM_NAMES),
	// last value per name; one snapshot per .ppm file the game saves (each
	// probe capture), so a test can check what that frame's shaders received
	uniforms: {},
	uniform_snapshots: []
};
// (and the shadow uniforms: cascade and spot matrices, the point lights'
// depth range, biases, so tools/tests/shadow_maps.py can draw the same maps)
var UNIFORM_NAMES = /^(fz[A-Z]|point(Pos|Col)$|sun(Col|Dir)$|spot(Dir|Right|Data)$|lightsArray|shirr$|envmapStrength$|receiveShadow$|casData$|LWVPSpot|LWVP$|lightProj$|shadowsBias$|pointBias$|smSizeUniform$|pointLightDataArray$)/;

function save() {
	fs.writeFileSync(reportPath, JSON.stringify(report, null, 1));
}

var LOG_LIMIT = 20000;
function log(line) {
	if (report.log.length < LOG_LIMIT) report.log.push(line);
	process.stdout.write(line + '\n');
}

// -- Host side (Node realm). The Krom object itself is built inside the game's
// context below, so the ArrayBuffers the game receives belong to its realm.
var host = {
	readFile: function(rel) {
		var p = path.isAbsolute(rel) ? rel : path.join(kromDir, rel);
		try {
			var b = fs.readFileSync(p);
			return b;
		}
		catch (e) {
			return null;
		}
	},
	writeFile: function(p, u8) {
		try {
			fs.mkdirSync(path.dirname(p), { recursive: true });
		}
		catch (e) {}
		fs.writeFileSync(p, Buffer.from(u8.buffer, u8.byteOffset, u8.byteLength));
	},
	fileRequest: function(call, rel, found) {
		report.files.push({ call: call, path: rel, found: found });
		if (!found) {
			report.missing_files.push(rel);
			log('HEADLESS_KROM missing file (' + call + '): ' + rel);
		}
	},
	call: function(name) {
		report.krom_calls[name] = (report.krom_calls[name] || 0) + 1;
	},
	unimplemented: function(name) {
		if (report.unimplemented.indexOf(name) < 0) report.unimplemented.push(name);
	},
	log: function(s) { log(String(s)); },
	exception: function(text) {
		report.exceptions.push(text);
		log('HEADLESS_KROM exception: ' + text);
	},
	shutdown: function() { report.shutdown_requested = true; },
	rowPitchAlign: rowPitchAlign,
	overrun: function(text) {
		report.native_errors.push(text);
		if (!report.crashed) report.crashed = text;
		log('HEADLESS_KROM native buffer overrun: ' + text);
	},
	setWindow: function(w) { report.window = w; },
	uniform: function(name, values) {
		if (UNIFORM_NAMES.test(name)) report.uniforms[name] = values;
	},
	snapshot: function(what) {
		report.uniform_snapshots.push({ frame: report.frames, file: what, uniforms: JSON.parse(JSON.stringify(report.uniforms)) });
	},
	args: ['Krom', kromDir, kromDir + '-resources'].concat(gameArgs),
	filesLocation: kromDir
};

// -- The Krom stand-in, evaluated inside the game's context.
var KROM_SOURCE = [
	'(function(host) {',
	'"use strict";',
	'var simTime = 0;',
	'var win = { w: 1280, h: 720 };',
	'var callbacks = {};',
	'var current = null;',  // the render target between begin and end
	'function toArrayBuffer(buf) {',
	'  var ab = new ArrayBuffer(buf.length);',
	'  new Uint8Array(ab).set(buf);',
	'  return ab;',
	'}',
	'function handle(kind, extra) {',
	'  var h = { headless: kind };',
	'  if (extra) for (var k in extra) h[k] = extra[k];',
	'  return h;',
	'}',
	'function imageSize(u8) {',
	'  if (u8.length >= 24 && u8[0] === 0x89 && u8[1] === 0x50) {',
	'    var dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);',
	'    return [dv.getUint32(16), dv.getUint32(20)];',
	'  }',
	'  if (u8.length > 4 && u8[0] === 0xFF && u8[1] === 0xD8) {',
	'    var i = 2;',
	'    while (i + 9 < u8.length) {',
	'      if (u8[i] !== 0xFF) { i++; continue; }',
	'      var m = u8[i + 1];',
	'      if (m === 0xD8 || m === 0x01 || (m >= 0xD0 && m <= 0xD7)) { i += 2; continue; }',
	'      var seg = (u8[i + 2] << 8) | u8[i + 3];',
	'      if (m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC)',
	'        return [(u8[i + 7] << 8) | u8[i + 8], (u8[i + 5] << 8) | u8[i + 6]];',
	'      i += 2 + seg;',
	'    }',
	'  }',
	'  if (u8.length > 2 && u8[0] === 0x23 && u8[1] === 0x3F) {',
	'    var text = "";',
	'    for (var j = 0; j < Math.min(u8.length, 4096); j++) text += String.fromCharCode(u8[j]);',
	'    var mm = /([-+]Y) (\\d+) ([-+]X) (\\d+)/.exec(text);',
	'    if (mm) return [parseInt(mm[4], 10), parseInt(mm[2], 10)];',
	'  }',
	'  return [1, 1];',
	'}',
	'function texture(w, h, extra) {',
	'  return handle("texture", { width: w, height: h, realWidth: w, realHeight: h, depth: 1, stride: w * 4 });',
	'}',
	'var vbStride = new WeakMap();',
	'var impl = {',
	'  init: function(title, w, h) { win.w = w; win.h = h; host.setWindow({ title: title, width: w, height: h }); },',
	'  setApplicationName: function() {},',
	'  log: function(s) { host.log(s); },',
	'  getTime: function() { return simTime; },',
	'  windowWidth: function() { return win.w; },',
	'  windowHeight: function() { return win.h; },',
	'  screenDpi: function() { return 96; },',
	'  displayCount: function() { return 1; },',
	'  displayWidth: function() { return 1920; },',
	'  displayHeight: function() { return 1080; },',
	'  displayX: function() { return 0; },',
	'  displayY: function() { return 0; },',
	'  displayFrequency: function() { return 60; },',
	'  displayIsPrimary: function() { return true; },',
	'  systemId: function() { return "Windows"; },',
	'  getArgCount: function() { return host.args.length; },',
	'  getArg: function(i) { return host.args[i]; },',
	'  getFilesLocation: function() { return host.filesLocation; },',
	'  requestShutdown: function() { host.shutdown(); },',
	'  sysCommand: function() { return 0; },',
	'  renderTargetsInvertedY: function() { return false; },',
	'  canLockMouse: function() { return false; },',
	'  isMouseLocked: function() { return false; },',
	'  getSamplesPerSecond: function() { return 44100; },',
	'  loadBlob: function(p) {',
	'    var b = host.readFile(p);',
	'    host.fileRequest("loadBlob", p, b !== null);',
	'    return b === null ? undefined : toArrayBuffer(b);',
	'  },',
	'  loadImage: function(p, readable) {',
	'    var b = host.readFile(p);',
	'    host.fileRequest("loadImage", p, b !== null);',
	'    if (b === null) return undefined;',
	'    var s = imageSize(b);',
	'    return texture(s[0], s[1]);',
	'  },',
	'  loadSound: function(p) {',
	'    var b = host.readFile(p);',
	'    host.fileRequest("loadSound", p, b !== null);',
	'    if (b === null) return undefined;',
	'    return new ArrayBuffer(4410 * 2 * 4);',  // 0.1 s of stereo silence
	'  },',
	'  fileSaveBytes: function(p, ab) {',
	'    if (/\\.ppm$/.test(p)) host.snapshot(p);',
	'    host.writeFile(p, new Uint8Array(ab));',
	'  },',
	'  createVertexBuffer: function(count, elements) {',
	'    var h = handle("vertexbuffer", { count: count });',
	'    vbStride.set(h, Math.max(1, elements.length) * 64);',
	'    return h;',
	'  },',
	'  lockVertexBuffer: function(vb, start, end) { return new ArrayBuffer(Math.max(0, end - start) * vbStride.get(vb)); },',
	'  createIndexBuffer: function(count) { return handle("indexbuffer", { data: new Uint32Array(count) }); },',
	'  lockIndexBuffer: function(ib) { return ib.data; },',
	'  createTexture: function(w, h) { return texture(w, h); },',
	'  createTexture3D: function(w, h, d) { var t = texture(w, h); t.depth = d; return t; },',
	'  createTextureFromBytes: function(data, w, h) { return texture(w, h); },',
	'  createTextureFromBytes3D: function(data, w, h, d) { var t = texture(w, h); t.depth = d; return t; },',
	'  createTextureFromEncodedBytes: function(data) { var s = imageSize(new Uint8Array(data)); return texture(s[0], s[1]); },',
	'  createRenderTarget: function(w, h) { return handle("rendertarget", { width: w, height: h, fill: 0 }); },',
	'  begin: function(target) { current = target && target.renderTarget_ ? target.renderTarget_ : null; },',
	'  end: function() { current = null; },',
	'  clear: function(flags, color) { if ((flags & 1) && current) current.fill = color >>> 0; },',
	'  createRenderTargetCubeMap: function(size) { return handle("rendertargetcube", { width: size, height: size }); },',
	'  lockTexture: function(t) { return new ArrayBuffer(t.width * t.height * 16); },',
	'  getTexturePixels: function(t) { return new ArrayBuffer(t.width * t.height * 16); },',
	'  setFloat: function(l, x) { if (l) host.uniform(l.name, [x]); },',
	'  setFloat2: function(l, x, y) { if (l) host.uniform(l.name, [x, y]); },',
	'  setFloat3: function(l, x, y, z) { if (l) host.uniform(l.name, [x, y, z]); },',
	'  setFloat4: function(l, x, y, z, w) { if (l) host.uniform(l.name, [x, y, z, w]); },',
	'  setInt: function(l, x) { if (l) host.uniform(l.name, [x]); },',
	'  setBool: function(l, x) { if (l) host.uniform(l.name, [x ? 1 : 0]); },',
	'  setFloats: function(l, values) {',
	'    if (!l) return;',
	'    var a = values instanceof ArrayBuffer ? new Float32Array(values) : values;',
	'    host.uniform(l.name, Array.prototype.slice.call(a));',
	'  },',
	// Kha passes a matrix as 16 floats, column by column (krom/Graphics.hx),
	// the same layout as the float arrays above.
	'  setMatrix: function(l, buffer) { if (l) host.uniform(l.name, Array.prototype.slice.call(new Float32Array(buffer, 0, 16))); },',
	'  getRenderTargetPixels: function(rt, ab) {',
	'    var tight = rt.width * 4;',
	'    var pitch = Math.ceil(tight / host.rowPitchAlign) * host.rowPitchAlign;',
	'    var copy = pitch * rt.height;',
	'    var u8 = new Uint8Array(ab);',
	'    if (copy > u8.length) host.overrun("getRenderTargetPixels on a " + rt.width + "x" + rt.height +',
	'      " render target copies " + copy + " bytes (" + pitch + " per row) into a buffer of " + u8.length);',
	'    var c = rt.fill >>> 0;',
	'    var px = [(c >>> 16) & 255, (c >>> 8) & 255, c & 255, c >>> 24];',
	'    var n = Math.min(copy, u8.length);',
	'    for (var i = 0; i < n; i++) {',
	'      var x = i % pitch;',
	'      u8[i] = x < tight ? px[x & 3] : 0xCD;',
	'    }',
	'  },',
	'  createPipeline: function() { return handle("pipeline"); },',
	'  getConstantLocation: function(p, name) { return handle("constant", { name: name }); },',
	'  getTextureUnit: function(p, name) { return handle("textureunit", { name: name }); },',
	'  getConstantLocationCompute: function(s, name) { return handle("constant", { name: name }); },',
	'  getTextureUnitCompute: function(s, name) { return handle("textureunit", { name: name }); },',
	'  setCallback: function(f) { callbacks.frame = f; },',
	'  setAudioCallback: function(f) { callbacks.audio = f; }',
	'};',
	'var noop = ["begin", "end", "beginFace", "clear", "viewport", "scissor", "disableScissor", "setPipeline",',
	'  "compilePipeline", "deletePipeline", "setVertexBuffer", "setVertexBuffers", "setIndexBuffer",',
	'  "unlockVertexBuffer", "unlockIndexBuffer", "deleteVertexBuffer", "deleteIndexBuffer",',
	'  "drawIndexedVertices", "drawIndexedVerticesInstanced", "setRenderTarget", "setTexture",',
	'  "setTextureDepth", "setImageTexture", "setTextureParameters", "setTexture3DParameters",',
	'  "setTextureCompareMode", "setCubeMapCompareMode", "setBool", "setInt", "setFloat", "setFloat2",',
	'  "setFloat3", "setFloat4", "setFloats", "setMatrix", "setMatrix3", "unlockTexture", "unloadImage",',
	'  "generateTextureMipmaps", "generateRenderTargetMipmaps", "setMipmaps", "setDepthStencilFrom",',
	'  "clearTexture", "deleteShader", "deleteShaderCompute", "writeAudioBuffer", "showMouse", "lockMouse",',
	'  "unlockMouse", "setWindowTitle", "setKeyboardDownCallback", "setKeyboardUpCallback",',
	'  "setKeyboardPressCallback", "setMouseDownCallback", "setMouseUpCallback", "setMouseMoveCallback",',
	'  "setMouseWheelCallback", "setPenDownCallback", "setPenUpCallback", "setPenMoveCallback",',
	'  "setGamepadAxisCallback", "setGamepadButtonCallback", "setDropFilesCallback",',
	'  "setCutCopyPasteCallback", "setApplicationStateCallback"];',
	'noop.forEach(function(n) { if (!impl[n]) impl[n] = function() {}; });',
	'var creators = ["createVertexShader", "createVertexShaderFromSource", "createFragmentShader",',
	'  "createFragmentShaderFromSource", "createGeometryShader", "createTessellationControlShader",',
	'  "createTessellationEvaluationShader", "createShaderCompute"];',
	'creators.forEach(function(n) { impl[n] = function() { return handle(n); }; });',
	'var krom = new Proxy(impl, {',
	'  get: function(target, name) {',
	'    if (typeof name !== "string") return target[name];',
	'    var f = target[name];',
	'    if (f === undefined) {',
	'      host.unimplemented(name);',
	'      return function() { host.call(name); return undefined; };',
	'    }',
	'    if (typeof f !== "function") return f;',
	'    return function() { host.call(name); return f.apply(null, arguments); };',
	'  }',
	'});',
	'return {',
	'  krom: krom,',
	'  advance: function(dt) { simTime += dt; },',
	'  time: function() { return simTime; },',
	'  frame: function() { if (callbacks.frame) callbacks.frame(); return !!callbacks.frame; }',
	'};',
	'})'
].join('\n');

function stackOf(e) {
	if (e && e.stack) return String(e.stack);
	return String(e);
}

var context = vm.createContext({});
var bridge = vm.runInContext(KROM_SOURCE, context, { filename: 'headless_krom_stub.js' })(host);
context.Krom = bridge.krom;

var source;
try {
	source = fs.readFileSync(path.join(kromDir, 'krom.js'), 'utf8');
}
catch (e) {
	report.stopped = 'no krom.js in ' + kromDir;
	save();
	process.exit(1);
}

var started = Date.now();
try {
	vm.runInContext(source, context, { filename: 'krom.js' });
}
catch (e) {
	host.exception(stackOf(e));
}

var DT = 1 / 60;
function step() {
	if (report.crashed) return finish('stopped where the native Krom would corrupt its heap: ' + report.crashed);
	if (report.shutdown_requested) return finish(null);
	if (report.frames >= maxFrames) return finish('stopped after ' + maxFrames + ' frames');
	if ((Date.now() - started) / 1000 > maxWallSeconds) return finish('stopped after ' + maxWallSeconds + ' s');
	bridge.advance(DT);
	try {
		if (!bridge.frame()) return finish('the game never registered a frame callback');
	}
	catch (e) {
		host.exception(stackOf(e));
	}
	report.frames++;
	// Let promise jobs and timers run between frames, as Krom's loop does.
	setImmediate(step);
}

function finish(why) {
	report.stopped = why;
	report.simulated_seconds = Math.round(bridge.time() * 1000) / 1000;
	report.wall_seconds = (Date.now() - started) / 1000;
	save();
	process.exit(0);
}

setImmediate(step);
