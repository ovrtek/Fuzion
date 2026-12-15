package fuzion;

import iron.RenderPath;
import iron.Scene;
import iron.data.MaterialData;
import iron.data.SceneFormat.TLightData;
import iron.math.Mat4;
import iron.math.Quat;
import iron.math.Vec4;
import iron.object.LightObject;
import iron.object.Object;
import kha.arrays.Float32Array;

/**
	Fuzion Engine: light data in Goo Engine's units for lit-node materials
	(docs/phase3/PHASE3_PLAN.md, sections 3.2 and 3.3).

	Armory's own light uniforms (sunCol, pointCol, lightsArray: colour times
	strength, positions, directions) are used as they are. This class adds,
	per light, what Goo's lighting needs on top of them, as computed by the
	exporter (engine/fuzion_armory/lights.py):

	  diff, spec   radiance per unit of Armory colour * strength, for the
	               diffuse and specular terms (Goo's shape power over Armory's
	               strength scale, times the light's Diffuse/Specular factor)
	  radius       Goo's shading radius (sun: tan(angle / 2))
	  soft         soft falloff: the light is a disk facing the point
	  1 / R^2      R = Goo's influence radius, recomputed every frame from the
	               current colour and strength, so animated lights follow
	  spot blend   Goo's cone blend, (1 - cos(size / 2)) * blend

	Shadows (Phase 3 M2, PHASE3_PLAN.md section 9.4, M2_STATUS.md section 2), per light:
	  bias         Goo's shadow bias in world units (exporter: 0.05 * Bias)
	  near         Goo's shadow clip start: lower clamp of the biased distance
	  rotation     the light's world rotation: Goo measures a point or spot
	               light's shadow distance along the light's own axes
	  slot         which of Armory's shadowMapPoint[] / shadowMapSpot[] maps
	               holds the light's shadow: numbered as Inc.drawShadowMap
	               draws them (visible lights, points and spot/area lights
	               counted separately, in Scene.active.lights order), not by
	               the light's cluster index, which the stock shaders use
	               (stock defect C16)
	  lightProj    the light's own depth projection (near and far planes);
	               Armory's _lightPlaneProj holds that of the last light drawn
	  matrix       a single sun's or spot light's own view-projection matrix
	               (with Armory's bias matrix); Armory's single-light links
	               follow the last light drawn (_biasLightViewProjectionMatrix,
	               Fuzion F1) or are never uploaded outside clustered projects
	               (_biasLightViewProjectionMatrixSpotArray, stock defect C17)

	Uniforms (links):
	  _fzSunData      vec4  diff, radius, spec, shadow bias       (the sun)
	  _fzPointData    vec4  diff, radius, soft, 1 / R^2          (single point/spot)
	  _fzPointData2   vec4  spot blend, spec, shadow near, 0
	  _fzPointShadow  vec4  shadow bias, lightProj.x, lightProj.y, shadow slot
	  _fzPointRot     vec4  the light's world rotation (quaternion x, y, z, w)
	  _fzLightsArray  vec4[maxLights * 4], at the same index as
	                  LightObject.lightsArray (clustered lights): the layout of
	                  _fzPointData, _fzPointData2, _fzPointShadow and _fzPointRot
	  _fzLightCount   int   lights in _fzLightsArray this frame
	  _fzWorldAmbient vec4  rgb: a uniform world's colour * strength, w: 1 when
	                  the active world has one (else 0: use Armory's probe)
	  _fzSunShadowMatrix  mat4  the sun's view-projection * bias (* atlas tile)
	  _fzSpotShadowMatrix mat4  the single spot light's view-projection * bias

	Light groups (Shader Info gate 2b, D26; SHADER_INFO_PLAN.md section 14):
	a light's four 32-bit group words in Fuzion's canonical numbering
	(exporter: fz_groups_0..3, engine/fuzion_armory/groups.py; absent for the
	default group only, word 3's bit 31), each word as two exact 16-bit
	halves (low, high) in floats. Read with Reflect.field, so Iron's
	TLightData needs no new field. Linked only by shaders that declare them
	(Shader Info nodes whose groups leave a light out):
	  _fzSunGroups    vec4[2]  the sun's
	  _fzPointGroups  vec4[2]  the single point or spot light's
	  _fzLightGroups  vec4[maxLights * 2], at the same index as
	                  LightObject.lightsArray (clustered lights)

	Compiled in only with the rp_fuzion_lights define, which the exporter adds
	when a project has lit-node materials.

	Provenance: original Fuzion code; see docs/PROVENANCE.md.
**/
class Lights {

	public static inline var VEC4_PER_LIGHT = 4;
	// Armory's non-atlas shader arrays: shadowMapPoint[4], shadowMapSpot[4]
	public static inline var SHADOW_SLOTS = 4;

	public static var lightsArray: Float32Array = null;
	public static var groupsArray: Float32Array = null;
	static var sunGroups = new Float32Array(8);
	static var pointGroups = new Float32Array(8);
	public static var count = 0;

	static var registered = false;
	static var warnedCap = false;
	static var warnedSlots = false;
	static var warnedData = new Map<String, Bool>();
	static var vec = new Vec4();
	static var mat = Mat4.identity();
	static var tile = Mat4.identity();
	static var loc = new Vec4();
	static var scl = new Vec4();
	static var rot = new Quat();

	// Blender's defaults, used only for a light exported without Fuzion data
	static inline var DEFAULT_RADIUS = 0.001; // Goo: max(0.001, radius), radius 0 by default
	static inline var DEFAULT_SUN_RADIUS = 0.0045902; // tan(0.526 deg / 2)

	public static function register() {
		if (registered) return;
		registered = true;
		if (iron.object.Uniforms.externalVec4Links == null) iron.object.Uniforms.externalVec4Links = [];
		if (iron.object.Uniforms.externalFloatsLinks == null) iron.object.Uniforms.externalFloatsLinks = [];
		if (iron.object.Uniforms.externalIntLinks == null) iron.object.Uniforms.externalIntLinks = [];
		if (iron.object.Uniforms.externalMat4Links == null) iron.object.Uniforms.externalMat4Links = [];
		iron.object.Uniforms.externalVec4Links.push(vec4Link);
		iron.object.Uniforms.externalFloatsLinks.push(floatsLink);
		iron.object.Uniforms.externalIntLinks.push(intLink);
		iron.object.Uniforms.externalMat4Links.push(mat4Link);
	}

	// --- Values per light --------------------------------------------------

	static function data(l: LightObject): TLightData {
		var d = l.data.raw;
		if (d.fz_diff == null && !warnedData.exists(d.name)) {
			warnedData.set(d.name, true);
			trace('Fuzion: light data "${d.name}" has no Fuzion light values; using Blender defaults (re-export the project)');
		}
		return d;
	}

	// Word i of the light's canonical group set (exporter: fz_groups_i, a
	// signed 32-bit scalar; absent: the default group only, bit 31 of word 3)
	public static function groupWord(d: TLightData, i: Int): Int {
		var v: Dynamic = Reflect.field(d, "fz_groups_" + i);
		return v != null ? Std.int(v) : (i == 3 ? (1 << 31) : 0);
	}

	// The eight 16-bit halves (low, high per word) of the light's set at o
	public static function writeGroups(a: Float32Array, o: Int, d: TLightData) {
		for (i in 0...4) {
			var w = groupWord(d, i);
			a[o + i * 2] = w & 0xFFFF;
			a[o + i * 2 + 1] = (w >>> 16) & 0xFFFF;
		}
	}

	public static function radius(d: TLightData): Float {
		return d.fz_radius != null ? d.fz_radius : (d.type == "sun" ? DEFAULT_SUN_RADIUS : DEFAULT_RADIUS);
	}

	public static function diffScale(d: TLightData): Float {
		if (d.fz_diff != null) return d.fz_diff;
		var r = radius(d);
		// Goo shape power over Armory's strength scale, diffuse factor 1
		return d.type == "sun" ? (1.0 + 1.0 / (r * r)) / Math.PI / 0.325 : 1.0 / (4.0 * Math.PI * Math.PI * r * r) / 0.01;
	}

	public static function specScale(d: TLightData): Float {
		return d.fz_spec != null ? d.fz_spec : diffScale(d);
	}

	public static function soft(d: TLightData): Float {
		return (d.fz_soft == null || d.fz_soft) ? 1.0 : 0.0;
	}

	public static function invSqrInfluence(d: TLightData): Float {
		var r2: Float;
		if (d.fz_cutoff != null && d.fz_cutoff > 0.0) {
			r2 = d.fz_cutoff * d.fz_cutoff;
		}
		else {
			// Goo: R^2 = max(colour) * |energy / 100| * max(diff, spec) / threshold;
			// fz_infl holds everything but max(colour) * |strength|
			var c = d.color;
			var maxc = Math.max(c[0], Math.max(c[1], c[2]));
			var infl = d.fz_infl != null ? d.fz_infl : 1.0 / (100.0 * 0.01 * 0.01);
			r2 = Math.max(1e-16, maxc * Math.abs(d.strength) * infl);
		}
		return 1.0 / Math.max(1e-4, r2);
	}

	// Goo's defaults (bias 1 * 0.05, clip start 0.05) for data exported
	// before M2
	public static function shadowBias(d: TLightData): Float {
		return d.fz_shadow_bias != null ? d.fz_shadow_bias : 0.05;
	}

	public static function shadowNear(d: TLightData): Float {
		return d.fz_shadow_near != null ? d.fz_shadow_near : 0.05;
	}

	// The shadow map Inc.drawShadowMap draws for `l` this frame:
	// shadowMapPoint[slot] for a point light, shadowMapSpot[slot] for a spot
	// or area light; -1 when it draws none (light hidden)
	public static function shadowSlot(l: LightObject): Int {
		if (!l.visible) return -1;
		var point = l.data.raw.type == "point";
		var slot = 0;
		for (o in Scene.active.lights) {
			if (o == l) return slot;
			if (!o.visible || o.data.raw.type == "sun") continue;
			if ((o.data.raw.type == "point") == point) slot++;
		}
		return -1;
	}

	// Armory's lpToDepth constants for the light's own near and far planes
	// (Uniforms' _lightPlaneProj, for this light)
	static function setLightProj(v: Vec4, d: TLightData) {
		var near = d.near_plane;
		var far = d.far_plane;
		v.y = (far + near) / (far - near);
		v.z = 2.0 * far * near / (far - near);
	}

	// The light's world rotation (without scale), for Goo's shadow axes
	static function worldRotation(l: LightObject): Quat {
		l.transform.world.decompose(loc, rot, scl);
		return rot;
	}

	public static function spotBlend(d: TLightData): Float {
		if (d.type != "spot") return 0.0;
		if (d.fz_spot_blend != null) return d.fz_spot_blend;
		// Armory stores blend / 10 and cos(size / 2)
		return (1.0 - d.spot_size) * d.spot_blend * 10.0;
	}

	#if arm_clusters
	// --- Clustered lights (called from LightObject.updateLightsArray) ------

	public static function writeClusterLight(i: Int, l: LightObject) {
		if (lightsArray == null) lightsArray = new Float32Array(LightObject.getMaxLights() * VEC4_PER_LIGHT * 4);
		var d = data(l);
		var o = i * VEC4_PER_LIGHT * 4;
		lightsArray[o    ] = diffScale(d);
		lightsArray[o + 1] = radius(d);
		lightsArray[o + 2] = soft(d);
		lightsArray[o + 3] = invSqrInfluence(d);
		lightsArray[o + 4] = spotBlend(d);
		lightsArray[o + 5] = specScale(d);
		lightsArray[o + 6] = shadowNear(d);
		lightsArray[o + 7] = 0.0;
		setLightProj(vec, d);
		var slot = shadowSlot(l);
		lightsArray[o + 8] = shadowBias(d);
		lightsArray[o + 9] = vec.y;
		lightsArray[o + 10] = vec.z;
		lightsArray[o + 11] = slot;
		#if !arm_shadowmap_atlas
		if (slot >= SHADOW_SLOTS && d.cast_shadow && !warnedSlots) {
			warnedSlots = true;
			trace('Fuzion: light "${l.name}" is shadow map ${slot + 1} of its kind, but Armory binds only $SHADOW_SLOTS point and $SHADOW_SLOTS spot shadow maps without the shadow-map atlas; it is lit without shadows');
		}
		#end
		var q = worldRotation(l);
		lightsArray[o + 12] = q.x;
		lightsArray[o + 13] = q.y;
		lightsArray[o + 14] = q.z;
		lightsArray[o + 15] = q.w;
		if (groupsArray == null) groupsArray = new Float32Array(LightObject.getMaxLights() * 8);
		writeGroups(groupsArray, i * 8, d);
	}

	public static function setClusterCount(n: Int) {
		count = n;
		if (!warnedCap) {
			var eligible = 0;
			for (l in Scene.active.lights) {
				if (l.visible && l.data.raw.strength != 0.0 && l.data.raw.type != "sun") eligible++;
			}
			if (eligible > LightObject.getMaxLights()) {
				warnedCap = true;
				trace('Fuzion: $eligible point/spot lights are on, but at most ${LightObject.getMaxLights()} are lit (Render Path > Max Lights); the others are ignored');
			}
		}
	}

	#end

	// --- Uniform links -----------------------------------------------------

	static function vec4Link(object: Object, mat: MaterialData, link: String): Vec4 {
		switch (link) {
			case "_fzSunData": {
				var sun = RenderPath.active.sun;
				if (sun == null) { vec.set(0, 0, 0, 0); return vec; }
				var d = data(sun);
				vec.set(diffScale(d), radius(d), specScale(d), shadowBias(d));
				return vec;
			}
			case "_fzPointShadow": {
				var point = RenderPath.active.point;
				if (point == null) { vec.set(0, 0, 0, -1); return vec; }
				var d = data(point);
				setLightProj(vec, d);
				vec.x = shadowBias(d);
				vec.w = shadowSlot(point);
				return vec;
			}
			case "_fzPointRot": {
				var point = RenderPath.active.point;
				if (point == null) { vec.set(0, 0, 0, 1); return vec; }
				var q = worldRotation(point);
				vec.set(q.x, q.y, q.z, q.w);
				return vec;
			}
			case "_fzPointData": {
				var point = RenderPath.active.point;
				if (point == null) { vec.set(0, 0, 0, 0); return vec; }
				var d = data(point);
				vec.set(diffScale(d), radius(d), soft(d), invSqrInfluence(d));
				return vec;
			}
			case "_fzWorldAmbient": {
				var w = Scene.active.world;
				if (w == null || w.raw.fz_ambient_r == null) vec.set(0, 0, 0, 0);
				else vec.set(w.raw.fz_ambient_r, w.raw.fz_ambient_g, w.raw.fz_ambient_b, 1.0);
				return vec;
			}
			case "_fzPointData2": {
				var point = RenderPath.active.point;
				if (point == null) { vec.set(0, 0, 0, 0); return vec; }
				var d = data(point);
				vec.set(spotBlend(d), specScale(d), shadowNear(d), 0.0);
				return vec;
			}
		}
		return null;
	}

	static function mat4Link(object: Object, mat_: MaterialData, link: String): Mat4 {
		switch (link) {
			case "_fzSunShadowMatrix": {
				var sun = RenderPath.active.sun;
				if (sun == null) return null;
				mat.setFrom(sun.VP);
				mat.multmat(iron.object.Uniforms.biasMat);
				#if arm_shadowmap_atlas
				atlasTile(sun);
				#end
				return mat;
			}
			case "_fzSpotShadowMatrix": {
				var point = RenderPath.active.point;
				if (point == null) return null;
				mat.setFrom(point.VP);
				mat.multmat(iron.object.Uniforms.biasMat);
				#if arm_shadowmap_atlas
				atlasTile(point);
				#end
				return mat;
			}
		}
		return null;
	}

	#if arm_shadowmap_atlas
	// The light's tile in the shadow-map atlas, as Iron's
	// _biasLightWorldViewProjectionMatrixSun and updateLWVPMatrixArray apply it
	static function atlasTile(l: LightObject) {
		tile.setIdentity();
		tile._00 = l.tileScale[0];
		tile._11 = l.tileScale[0];
		tile._30 = l.tileOffsetX[0];
		tile._31 = l.tileOffsetY[0];
		mat.multmat(tile);
		#if (!kha_opengl)
		tile.setIdentity();
		tile._11 = -1.0;
		tile._31 = 1.0;
		mat.multmat(tile);
		#end
	}
	#end

	static function floatsLink(object: Object, mat: MaterialData, link: String): Float32Array {
		#if arm_clusters
		if (link == "_fzLightsArray") {
			if (lightsArray == null) lightsArray = new Float32Array(LightObject.getMaxLights() * VEC4_PER_LIGHT * 4);
			return lightsArray;
		}
		if (link == "_fzLightGroups") {
			if (groupsArray == null) groupsArray = new Float32Array(LightObject.getMaxLights() * 8);
			return groupsArray;
		}
		#end
		if (link == "_fzSunGroups") {
			var sun = RenderPath.active.sun;
			// No sun: no group, so a Shader Info node skips it
			if (sun == null) { for (i in 0...8) sunGroups[i] = 0; return sunGroups; }
			writeGroups(sunGroups, 0, data(sun));
			return sunGroups;
		}
		if (link == "_fzPointGroups") {
			var point = RenderPath.active.point;
			if (point == null) { for (i in 0...8) pointGroups[i] = 0; return pointGroups; }
			writeGroups(pointGroups, 0, data(point));
			return pointGroups;
		}
		return null;
	}

	static function intLink(object: Object, mat: MaterialData, link: String): Null<Int> {
		if (link == "_fzLightCount") return count;
		return null;
	}
}
