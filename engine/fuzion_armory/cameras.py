"""Orthographic camera planes and lens shift (stock defect C18;
docs/phase3/C18_PROPOSAL.md, decisions D16 and D17).

Armory's exporter (extract_ortho) reads row 3 of the camera matrix, which is
always (0, 0, 0, 1) for an orthographic camera. It therefore writes
near_plane = -(clip_end - clip_start), far_plane = +(clip_end - clip_start)
and an ortho box centred on the camera whatever the lens shift.

Two project settings, both off by default, correct it through SDK patch
0014's 'export_ortho_camera' hook:

    fz_correct_ortho_clip   (D16) near_plane, far_plane = the camera's clip
                            start and end, as Blender and Goo Engine use them
    fz_correct_ortho_shift  (D17) the ortho box from the matrix's column 3,
                            which holds the lens shift

Each is honoured only in a project with Goo-node materials (litnodes.
project_has_goo_nodes); elsewhere cameras are exported exactly as stock
Armory exports them, and a note says so. Neither setting turns the other on.
Perspective cameras and the Play-in-viewport camera never reach the hook.

The settings live on Armory's project world (bpy.data.worlds['Arm']) next to
Armory's own project settings, and are shown in a "Fuzion" panel under
Render Properties > Armory Project.

The panel also shows C20's setting (orthoworld.py, SDK patch 0016).

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
SETTING_CLIP = 'fz_correct_ortho_clip'
SETTING_SHIFT = 'fz_correct_ortho_shift'
SETTINGS = (SETTING_CLIP, SETTING_SHIFT)

CLIP_LABEL = 'Correct Orthographic Clipping (C18)'
SHIFT_LABEL = 'Correct Orthographic Lens Shift (C18)'
CLIP_DESCRIPTION = (
    "Export orthographic cameras with their Clip Start and Clip End as near and far planes, as Goo Engine "
    "renders them (Armory exports -(End - Start) to +(End - Start)). Only in projects with Goo-node "
    "materials. The camera then also clips the stock Armory materials it draws")
SHIFT_DESCRIPTION = (
    "Export orthographic cameras with their lens shift, as Goo Engine renders them (Armory centres the view). "
    "Only in projects with Goo-node materials. Get Camera Scale then reports the shifted view's width "
    "(2 x its right edge), and Set Camera Scale and Set Camera Type drop the shift")


def stock_ortho(proj) -> dict:
    """What stock Armory's extract_ortho writes for the matrix `proj`
    (rows, Blender's mathutils indexing): the values the hook starts from."""
    o = {'ortho': [-(1 + proj[3][0]) / proj[0][0], (1 - proj[3][0]) / proj[0][0],
                   -(1 + proj[3][1]) / proj[1][1], (1 - proj[3][1]) / proj[1][1]]}
    o['near_plane'] = 2 * (1 + proj[3][2]) / proj[2][2]
    o['far_plane'] = 2 * -(1 - proj[3][2]) / proj[2][2]
    return o


def corrected_planes(camera) -> tuple:
    """(near, far) of the orthographic camera: its clip start and end, the
    values Blender builds its matrix from (proj[2][2] = -2 / (end - start))."""
    return float(camera.clip_start), float(camera.clip_end)


def corrected_box(proj) -> list:
    """[left, right, bottom, top] of the view box, lens shift included:
    the translation is in column 3 (proj[0][3], proj[1][3]), which
    extract_ortho never reads."""
    return [-(1 + proj[0][3]) / proj[0][0], (1 - proj[0][3]) / proj[0][0],
            -(1 + proj[1][3]) / proj[1][1], (1 - proj[1][3]) / proj[1][1]]


def read_setting(world, name) -> bool:
    """A setting's value on Armory's project world: the registered property,
    or the stored custom property when the panel is not registered (the
    .blend keeps the value either way)."""
    if world is None:
        return False
    try:
        value = getattr(world, name)
    except AttributeError:
        value = None
    if value is None:
        try:
            value = world.get(name, False)
        except (AttributeError, TypeError):
            value = False
    return bool(value)


def project_settings(world=None) -> dict:
    if world is None:
        import bpy
        world = bpy.data.worlds.get('Arm')
    return {name: read_setting(world, name) for name in SETTINGS}


def correct(camera, proj, out_camera, settings, goo_nodes) -> list:
    """Applies the settings that are on to an exported orthographic camera
    (out_camera, already filled by extract_ortho). Returns what changed as
    [(key, stock value, new value)]; [] when nothing applies (both settings
    off, or no Goo-node materials in the project: stock export)."""
    if not goo_nodes:
        return []
    changes = []
    if settings.get(SETTING_CLIP):
        near, far = corrected_planes(camera)
        changes += [('near_plane', out_camera['near_plane'], near), ('far_plane', out_camera['far_plane'], far)]
        out_camera['near_plane'], out_camera['far_plane'] = near, far
    if settings.get(SETTING_SHIFT):
        box = corrected_box(proj)
        changes.append(('ortho', list(out_camera['ortho']), box))
        out_camera['ortho'] = box
    return changes


def describe(name, changes) -> str:
    def fmt(v):
        return '[' + ', '.join(f'{x:.6g}' for x in v) + ']' if isinstance(v, (list, tuple)) else f'{v:.6g}'
    return (f'Fuzion: orthographic camera "{name}" exported with ' +
            '; '.join(f'{key} {fmt(new)} (stock Armory: {fmt(old)})' for key, old, new in changes) +
            ' (C18; project settings ' +
            ', '.join(s for s, on in ((CLIP_LABEL, any(k != 'ortho' for k, _o, _n in changes)),
                                      (SHIFT_LABEL, any(k == 'ortho' for k, _o, _n in changes))) if on) + ')')


def declined_note(settings) -> str:
    on = [label for name, label in ((SETTING_CLIP, CLIP_LABEL), (SETTING_SHIFT, SHIFT_LABEL)) if settings.get(name)]
    return (f'Fuzion: {" and ".join(on)} {"is" if len(on) == 1 else "are"} on, but this project has no Goo-node '
            f'materials, so its orthographic cameras are exported as stock Armory exports them (C18 settings '
            f'apply only to projects with Goo-node materials)')


# --- Settings and panel (SDK patch 0014: 'register_ui' / 'unregister_ui') ---

_REGISTERED = []


def _panel_class():
    import bpy

    class FUZION_PT_ProjectPanel(bpy.types.Panel):
        """Fuzion's project settings, under Armory Project."""
        bl_label = 'Fuzion'
        bl_space_type = 'PROPERTIES'
        bl_region_type = 'WINDOW'
        bl_context = 'render'
        bl_parent_id = 'ARM_PT_ArmoryProjectPanel'
        bl_options = {'DEFAULT_CLOSED'}

        def draw(self, context):
            layout = self.layout
            wrd = bpy.data.worlds.get('Arm')
            if wrd is None:
                layout.label(text='Armory project settings are created on the first export')
                return
            col = layout.column(align=True)
            col.label(text='Orthographic cameras (Goo-node projects only):')
            col.prop(wrd, SETTING_CLIP)
            col.prop(wrd, SETTING_SHIFT)
            from . import orthoworld  # here, so this module also loads on its own (unit tests)
            if hasattr(bpy.types.World, orthoworld.SETTING):
                col.prop(wrd, orthoworld.SETTING)
            box = layout.box().column(align=True)
            box.scale_y = 0.8
            if getattr(wrd, SETTING_CLIP, False):
                box.label(text='Clip Start/End also clip stock materials this camera draws', icon='INFO')
            if getattr(wrd, SETTING_SHIFT, False):
                box.label(text='Get Camera Scale reports 2 x the shifted right edge', icon='INFO')
                box.label(text='Set Camera Scale and Set Camera Type drop the shift', icon='INFO')
            if getattr(wrd, orthoworld.SETTING, False):
                box.label(text='World background only; perspective cameras keep the sky dome', icon='INFO')

    return FUZION_PT_ProjectPanel


def register_ui() -> None:
    """Adds the settings to bpy.types.World and the panel. Safe to call again
    (an Armory reload): what is already registered is replaced."""
    import bpy
    unregister_ui()
    bpy.types.World.fz_correct_ortho_clip = bpy.props.BoolProperty(
        name=CLIP_LABEL, description=CLIP_DESCRIPTION, default=False)
    bpy.types.World.fz_correct_ortho_shift = bpy.props.BoolProperty(
        name=SHIFT_LABEL, description=SHIFT_DESCRIPTION, default=False)
    from . import orthoworld
    bpy.types.World.fz_ortho_world_fill = bpy.props.BoolProperty(
        name=orthoworld.LABEL, description=orthoworld.DESCRIPTION, default=False)
    panel = _panel_class()
    try:
        bpy.utils.register_class(panel)
        _REGISTERED.append(panel)
    except RuntimeError:  # Armory's project panel missing: the settings still work
        pass


def unregister_ui() -> None:
    import bpy
    while _REGISTERED:
        cls = _REGISTERED.pop()
        try:
            bpy.utils.unregister_class(cls)
        except RuntimeError:
            pass
    from . import orthoworld
    for name in SETTINGS + (orthoworld.SETTING,):
        if hasattr(bpy.types.World, name):
            try:
                delattr(bpy.types.World, name)
            except (AttributeError, RuntimeError):
                pass
