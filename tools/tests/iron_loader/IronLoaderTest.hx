// Fuzion Engine test: run Iron's own scene-data loaders outside Krom.
//
// Compiled to JavaScript against an SDK's Kha (Krom backend) and Iron sources
// (iron_loader.py builds it with the same defines khamake uses for Krom), then
// run under Node.js with krom_stub.js serving Krom.loadBlob from disk. So the
// code under test is the SDK's iron.data.Data / iron.data.Probe / ArmPack and
// Kha's DataView-backed typed arrays, exactly as they run in Krom.
//
// Input: a JSON file (argv) with
//   cases:        [{name, kind: "irradiance" | "scene", ref}]
//   typed_fields: {"<field>": kind, "<parent field>/<field>": kind}, derived
//                 from SceneFormat.hx by iron_loader.py; kind 0 Float32Array,
//                 1 Uint32Array, 2 Int16Array, 3 Array<Float32Array>.
// Output: one stdout line "IRON_LOADER_RESULTS <json>".
//
// Written for Fuzion; MIT, see docs/PROVENANCE.md.
package;

import iron.data.Data;
import iron.data.SceneFormat;
import iron.data.WorldData;
import kha.arrays.Float32Array;
import kha.arrays.Int16Array;
import kha.arrays.Uint32Array;

class IronLoaderTest {

	static function main() {
		var spec: Dynamic = haxe.Json.parse(js.Syntax.code("require('fs').readFileSync(process.argv[2], 'utf8')"));
		var cases: Array<Dynamic> = spec.cases;
		var out: Array<Dynamic> = [];
		for (c in cases) out.push(runCase(c, spec.typed_fields));
		js.Syntax.code("console.log('IRON_LOADER_RESULTS ' + {0})", haxe.Json.stringify(out));
	}

	static function runCase(c: Dynamic, rules: Dynamic): Dynamic {
		var r: Dynamic = {name: c.name, kind: c.kind, completed: false};
		try {
			if (c.kind == "irradiance") {
				// The world probe as WorldData creates it: Probe.setIrradiance
				// loads the blob named by TProbeData.irradiance.
				var raw: TProbeData = cast {name: "World", irradiance: c.ref, strength: 1.0};
				new Probe(raw, function(p: Probe) {
					var a = p.irradiance;
					r.length = a.length;
					r.values = [for (i in 0...a.length) a[i]];
					r.completed = true;
				});
			}
			else {
				Data.getSceneRaw(c.ref, function(f: TSceneFormat) {
					var fields: Array<Dynamic> = [];
					walk(f, "", rules, fields, "");
					r.fields = fields;
					// What Scene.createObject does with every object's transform.
					var objects = 0;
					var transformErrors: Array<String> = [];
					if (f.objects != null) for (o in f.objects) objects += transforms(o, transformErrors);
					r.objects = objects;
					r.transform_errors = transformErrors;
					r.completed = true;
				});
			}
		}
		catch (e: Dynamic) {
			r.error = Std.string(e);
		}
		return r;
	}

	static function transforms(o: TObj, errors: Array<String>): Int {
		var n = 0;
		if (o.transform != null) {
			n++;
			try {
				iron.math.Mat4.fromFloat32Array(o.transform.values);
			}
			catch (e: Dynamic) {
				if (errors.length < 5) errors.push(o.name + ": " + Std.string(e));
			}
		}
		if (o.children != null) for (ch in o.children) n += transforms(ch, errors);
		return n;
	}

	static function kindOf(rules: Dynamic, parent: String, field: String): Null<Int> {
		var k: Null<Int> = Reflect.field(rules, parent + "/" + field);
		return k != null ? k : Reflect.field(rules, field);
	}

	static function walk(node: Dynamic, key: String, rules: Dynamic, fields: Array<Dynamic>, path: String) {
		if (Std.isOfType(node, Array)) {
			var a: Array<Dynamic> = node;
			for (i in 0...a.length) {
				if (a[i] != null && js.Syntax.typeof(a[i]) == "object") walk(a[i], key, rules, fields, path + "[" + i + "]");
			}
			return;
		}
		if (Std.isOfType(node, js.lib.DataView)) return;
		for (f in Reflect.fields(node)) {
			var v: Dynamic = Reflect.field(node, f);
			if (v == null || js.Syntax.typeof(v) != "object") continue;
			var kind = kindOf(rules, key, f);
			if (kind == null) {
				walk(v, f, rules, fields, path + "." + f);
			}
			else if (kind == 3) {
				if (Std.isOfType(v, Array)) {
					var a: Array<Dynamic> = v;
					for (i in 0...a.length) fields.push(check(a[i], 0, path + "." + f + "[" + i + "]"));
				}
				else fields.push({path: path + "." + f, kind: 3, typed: false, error: "not an array"});
			}
			else fields.push(check(v, kind, path + "." + f));
		}
	}

	// Reads a field through the kha.arrays type Iron declares for it, the way
	// engine code does (a[i] -> DataView.getFloat32 / getUint32 / getInt16).
	static function check(v: Dynamic, kind: Int, path: String): Dynamic {
		var typed = Std.isOfType(v, js.lib.DataView);
		var res: Dynamic = {path: path, kind: kind, typed: typed};
		if (!typed && Std.isOfType(v, Array)) res.plain_length = (v: Array<Dynamic>).length;
		try {
			var sum = 0.0;
			var n = 0;
			switch (kind) {
				case 0:
					var a: Float32Array = v;
					n = typed ? a.length : res.plain_length;
					for (i in 0...n) sum += a[i];
				case 1:
					var a: Uint32Array = v;
					n = typed ? a.length : res.plain_length;
					for (i in 0...n) sum += a[i];
				default:
					var a: Int16Array = v;
					n = typed ? a.length : res.plain_length;
					for (i in 0...n) sum += a[i];
			}
			res.length = n;
			res.sum = sum;
		}
		catch (e: Dynamic) {
			res.error = Std.string(e);
		}
		return res;
	}
}
