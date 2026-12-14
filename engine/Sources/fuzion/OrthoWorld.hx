package fuzion;

import iron.RenderPath;
import iron.Scene;

/**
	Fuzion Engine: the World background for orthographic cameras (stock
	defect C20; docs/phase3/C20_PROPOSAL.md, decisions D19 and D20).

	Armory draws the World background as a sky dome, a unit sphere centred
	3.5 below the camera and scaled to 0.95 x its far plane. An orthographic
	camera looking down with a far plane below about 70 sees little or none
	of it, so its background is never drawn (black, or the previous frame).

	For an orthographic camera the exporter marked (fz_ortho_world, written
	by the Fuzion extension only when the project opts in and has Goo-node
	materials), the render paths call draw() in place of drawSkydome(). It
	draws the world's '_fz_ortho' context: the world's own fragment shader on
	a full-screen triangle at the far plane, depth tested (less or equal) and
	writing no depth, so it fills exactly the pixels no geometry covers. Its
	direction is the camera's forward axis, the same for every pixel, as an
	orthographic view's rays are parallel. Every other camera returns false
	and gets the sky dome, as in stock Armory.

	Compiled only with the khafile define rp_fuzion_ortho_world.

	Provenance: original Fuzion code (zlib); see docs/PROVENANCE.md.
**/
class OrthoWorld {
	static var loaded: String = null;

	public static function draw(path: RenderPath): Bool {
		var camera = Scene.active.camera;
		if (camera == null || camera.data.raw.ortho == null) return false;
		if (Reflect.field(camera.data.raw, "fz_ortho_world") != true) return false;
		var world = Scene.active.raw.world_ref;
		var handle = "shader_datas/World_" + world + "/World_" + world + "_fz_ortho";
		if (handle != loaded) {
			// Another world: forget the previous world's context, load this one's
			if (loaded != null) @:privateAccess path.cachedShaderContexts.remove(loaded);
			path.loadShader(handle);
			loaded = handle;
		}
		var cc = @:privateAccess path.cachedShaderContexts.get(handle);
		if (cc == null || cc.context == null) return false; // Not loaded (yet): the sky dome, as stock
		path.drawShader(handle);
		return true;
	}
}
