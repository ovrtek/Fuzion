"""The World background for orthographic cameras (stock defect C20;
docs/phase3/C20_PROPOSAL.md, decisions D19 and D20).

Armory draws the World background as a sky dome (a unit sphere 3.5 below
the camera, scaled to 0.95 x its far plane). An orthographic camera looking
down with a far plane below about 70 sees little or none of it, so most of
its background is never drawn.

One project setting, off by default, fixes it for orthographic scene
cameras (approach A, D19):

    fz_ortho_world_fill   each exported world gets a second shader context,
                          '<world>_fz_ortho': the world's own fragment shader
                          on a full-screen triangle at the far plane, depth
                          tested (less or equal), no depth write, no culling,
                          with the camera's forward axis as its direction;
                          each orthographic scene camera is marked
                          (fz_ortho_world), and the render paths draw that
                          context for a marked orthographic camera in place
                          of the sky dome (SDK patch 0016, fuzion.OrthoWorld)

It is honoured only in a project with Goo-node materials whose render path
draws the World background (D20); elsewhere the export is exactly stock
Armory's and a note says why. The world gets the pass's context only when an
exported scene has an orthographic camera (Armory builds the worlds before
it exports the scenes, so the scenes' camera objects are read); a project
whose cameras are all perspective exports as with the setting off.
Perspective cameras and the Play-in-viewport camera never reach the camera
hook, so they keep the sky dome. It neither needs nor changes the C18
settings (D16, D17).

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import copy

SETTING = 'fz_ortho_world_fill'
LABEL = 'Fill the World Background for Orthographic Cameras (C20)'
DESCRIPTION = (
    "Draw the World background behind orthographic cameras as Goo Engine does: every pixel no geometry "
    "covers, in the world's colour along the camera's forward axis (Armory's sky dome misses most of the "
    "view of an orthographic camera looking down with a short Clip End). Only in projects with Goo-node "
    "materials and the World background; perspective cameras keep Armory's sky dome")

DEFINE = 'rp_fuzion_ortho_world'
WORLD_DEF = '_FzOrthoWorld'
SUFFIX = '_fz_ortho'
FIELD = 'fz_ortho_world'

# The world vertex shader's outputs (make_world: normal = nor, the dome's
# inward normal; b/m/wposition = pos, the dome point; texCoord = 1, 1) and
# what the full-screen pass writes for them: the fragment shader's direction
# is pos = -normalize(normal), so normal = -cameraLook gives the forward axis
OUTPUTS = {
    'vec3 normal': 'normal = -cameraLook;',
    'vec3 bposition': 'bposition = cameraLook;',
    'vec3 mposition': 'mposition = cameraLook;',
    'vec3 wposition': 'wposition = cameraLook;',
    'vec2 texCoord': 'texCoord = vec2(1.0, 1.0);',
}


def vertex_shader(outs) -> str:
    """The full-screen pass's vertex shader for a world vertex shader with
    the outputs `outs` (Shader.outs, e.g. ['vec3 normal']). Raises
    ValueError for an output it does not know."""
    unknown = [o for o in outs if o not in OUTPUTS]
    if unknown:
        raise ValueError(f'world vertex outputs not handled: {unknown}')
    lines = ['#version 450', 'in vec2 pos;']
    lines += [f'out {o};' for o in outs]
    lines += ['uniform vec3 cameraLook;', 'void main() {']
    lines += [f'\t{OUTPUTS[o]}' for o in outs]
    # At the far plane (depth 1, the cleared value): drawn only where the
    # depth test (less or equal) finds no geometry
    lines += ['\tgl_Position = vec4(pos, 1.0, 1.0);', '}']
    return '\n'.join(lines) + '\n'


def ortho_context(context: dict) -> dict:
    """The '_fz_ortho' context from the world's own context data: the same
    fragment shader, texture units and fragment constants; its own vertex
    shader, the full-screen triangle's vertex element, cameraLook in place
    of the dome matrix, less-or-equal depth test, no culling."""
    ctx = copy.deepcopy(context)
    ctx['name'] = context['name'] + SUFFIX
    ctx['vertex_shader'] = context['name'] + SUFFIX + '.vert'
    ctx['vertex_elements'] = [{'name': 'pos', 'data': 'float2'}]
    ctx['depth_write'] = False
    ctx['compare_mode'] = 'less_equal'
    ctx['cull_mode'] = 'none'
    consts = [c for c in ctx.get('constants', []) if c.get('link') != '_skydomeMatrix']
    if not any(c.get('name') == 'cameraLook' for c in consts):
        consts.append({'name': 'cameraLook', 'type': 'vec3', 'link': '_cameraLook'})
    ctx['constants'] = consts
    return ctx


def read_setting(world) -> bool:
    from .cameras import read_setting as read
    return read(world, SETTING)


def project_has_ortho_camera(data) -> bool:
    """True when a scene Armory exports (arm_export) has an orthographic
    camera object: the cameras the camera hook will mark."""
    for scene in getattr(data, 'scenes', None) or []:
        if not getattr(scene, 'arm_export', True):
            continue
        for obj in scene.objects:
            if obj.type == 'CAMERA' and getattr(obj.data, 'type', None) == 'ORTHO':
                return True
    return False


def world_background(rpdat) -> bool:
    return getattr(rpdat, 'rp_background', None) == 'World'


def declined_note(goo_nodes: bool, background: bool) -> str:
    why = []
    if not goo_nodes:
        why.append('this project has no Goo-node materials')
    if not background:
        why.append("the render path's Background is not World")
    return (f'Fuzion: {LABEL} is on, but {" and ".join(why)}, so worlds and orthographic cameras are exported '
            f'as stock Armory exports them (C20 setting applies only to projects with Goo-node materials and '
            f'the World background)')
