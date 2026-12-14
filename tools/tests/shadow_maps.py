"""Fuzion Engine - draw an exported scene's shadow maps the way Iron and
Armory do, for tools/tests/lit_scene_check.py (OpenGL 4.5 through moderngl,
Mesa llvmpipe on headless Linux).

What is reproduced from Armory 26.02 (Sources/armory/renderpath/Inc.hx,
Sources/iron/object/LightObject.hx, Uniforms.hx):

- which shadow map each light gets: Inc.drawShadowMap walks
  Scene.active.lights in order and numbers the maps per type
  (shadowMap for the sun, shadowMapPoint[k] for the k-th point light,
  shadowMapSpot[k] for the k-th spot or area light). In clustered mode with
  spot lights, LightObject.updateClusters sorts that list by type first
  ("point" < "spot" < "sun"), so the order seen from the second frame on is
  the sorted one; it is used here. Maps the render path never draws are
  bound as a depth-0 texture, as an unbound shader resource reads on
  Direct3D 11 (every comparison then says "in shadow").
- 16-bit depth (render targets "DEPTH16"), depth compare with linear
  filtering (setTextureCompareMode / setCubeMapCompareMode), clamped
  addressing for 2D maps.
- the light matrices: the sun's cascades and the spot lights' matrices are
  taken from the uniforms the compiled game uploaded (casData, fzLVP,
  LWVPSpotArray, LWVPSpot), with Armory's bias (and, for cascades, the
  atlas offset) taken back out; point lights use world-aligned cube faces
  (OpenGL's face orientation) with a 90 degree perspective from the light's
  exported near and far planes at the position the game uploaded.
- each caster is drawn with its material's own shadowmap context and that
  context's cull mode (Armory: "clockwise" unless Two-Sided; D15 in
  lit-node materials), so open meshes cast shadows as Armory would draw
  them.

- Armory's bias matrix as the game was compiled with it (Uniforms.biasMat,
  read from the build's krom.js by compiled_bias). OpenGL builds address a
  map with v = 0.5y + 0.5w; Direct3D 11 builds (Krom on Windows) with
  v = -0.5y + 0.5w, because a Direct3D render target's first row is its top.
  The uniforms a Direct3D build uploads carry that bias, so its 2D maps are
  stored here with their rows reversed (orient_rows): the generated shader
  then samples them exactly as it does in Krom. Cube maps are looked up by
  direction and need no change. (Windows M2 run: without this, the spot
  maps of a Direct3D build were sampled upside down: harness defect H4,
  docs/phase3/M2_STATUS.md §7.)

Not reproduced: the shadow-map atlas (lit_s2r_atlas_* run in Krom only),
transparent shadows, Direct3D's face and texel conventions (krafix and
Kinc handle those in Krom; the Windows run checks them), shadow-map
caching between frames.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import os
import re

import numpy as np

# Armory's bias matrix (Uniforms.biasMat, Uniforms.hx:25-37): clip -> [0, 1]
# texture/depth. OpenGL (and the atlas on Direct3D):
BIAS = np.array([[0.5, 0.0, 0.0, 0.5],
                 [0.0, 0.5, 0.0, 0.5],
                 [0.0, 0.0, 0.5, 0.5],
                 [0.0, 0.0, 0.0, 1.0]])
# Direct3D 11 without the atlas (Krom on Windows): v runs from the top row
D3D_BIAS = np.array([[0.5, 0.0, 0.0, 0.5],
                     [0.0, -0.5, 0.0, 0.5],
                     [0.0, 0.0, 0.5, 0.5],
                     [0.0, 0.0, 0.0, 1.0]])
KNOWN_BIASES = {'opengl': BIAS, 'direct3d': D3D_BIAS}
BIAS_IN_KROM_JS = re.compile(r'iron_object_Uniforms\.biasMat\s*=\s*new\s+iron_math_Mat4\(([^)]*)\)')


def bias_convention(bias):
    """'opengl' or 'direct3d' for one of Armory's two bias matrices."""
    for name, known in KNOWN_BIASES.items():
        if np.allclose(bias, known):
            return name
    raise ValueError(f'not one of Armory\'s bias matrices: {np.asarray(bias).tolist()}')


def bias_from_krom_js(text):
    """(matrix, convention) of Uniforms.biasMat as Haxe compiled it into
    krom.js (Iron's Mat4 constructor takes the rows in reading order)."""
    m = BIAS_IN_KROM_JS.search(text)
    if not m:
        raise ValueError('krom.js has no iron_object_Uniforms.biasMat initialiser')
    vals = [float(v) for v in m.group(1).split(',')]
    if len(vals) != 16:
        raise ValueError(f'Uniforms.biasMat has {len(vals)} values, not 16')
    bias = np.array(vals, dtype=np.float64).reshape(4, 4)
    return bias, bias_convention(bias)


def compiled_bias(build):
    """(matrix, convention, path) of the bias matrix the build's game uses:
    read from <build>/debug/krom/krom.js (or krom/, release/krom/). The
    uniforms a game uploads carry this bias, so the maps drawn here must
    follow it."""
    for sub in (('debug', 'krom'), ('krom',), ('release', 'krom')):
        path = os.path.join(build, *sub, 'krom.js')
        if os.path.isfile(path):
            with open(path, encoding='utf-8', errors='replace') as f:
                bias, convention = bias_from_krom_js(f.read())
            return bias, convention, path
    raise FileNotFoundError(f'no compiled krom.js under {build} to read Armory\'s shadow bias from')


def orient_rows(depth, bias):
    """A map drawn here (OpenGL: first row = bottom, v = 0.5y + 0.5w) in the
    row order `bias` addresses: reversed for Direct3D's v = -0.5y + 0.5w."""
    return np.ascontiguousarray(depth[::-1]) if bias[1, 1] < 0 else depth


def verify_bias(uniforms, light_vps, lights, bias, worlds=(), spot_slots=None, rtol=1e-3, atol=1e-4):
    """Checks the compiled bias against the matrices the game uploaded and
    the light matrices the probe recorded (light.VP):
      fzSunShadowMatrix, fzSpotShadowMatrix = bias @ VP (fuzion.Lights) for
        the scene's sun and its single spot light;
      LWVPSpotArray[k] = bias @ VP @ W (LightObject.updateLWVPMatrixArray),
        W the worldUnpack of the object drawn last (one of `worlds`).
    Returns {uniform: result}. Raises if the other convention reproduces an
    uploaded matrix and the compiled one does not: the maps would then be
    sampled mirrored, as in the Windows M2 run before this check existed."""
    out = {}
    checks = []
    suns = [o['name'] for o, d in lights if d['type'] == 'sun']
    spots = [o['name'] for o, d in lights if d['type'] in ('spot', 'area')]
    if 'fzSunShadowMatrix' in uniforms and len(suns) == 1 and suns[0] in light_vps:
        checks.append(('fzSunShadowMatrix', glsl_mat4(uniforms['fzSunShadowMatrix']), [light_vps[suns[0]]]))
    if 'fzSpotShadowMatrix' in uniforms and len(spots) == 1 and spots[0] in light_vps:
        checks.append(('fzSpotShadowMatrix', glsl_mat4(uniforms['fzSpotShadowMatrix']), [light_vps[spots[0]]]))
    if 'LWVPSpotArray' in uniforms and worlds:
        for name, k in sorted((spot_slots or {}).items(), key=lambda kv: kv[1]):
            if name in light_vps and (k + 1) * 16 <= len(uniforms['LWVPSpotArray']):
                checks.append((f'LWVPSpotArray[{k}]', glsl_mat4(uniforms['LWVPSpotArray'], k),
                               [light_vps[name] @ w for w in worlds]))
    mine = bias_convention(bias)
    for label, up, expected in checks:
        fits = {conv: any(np.allclose(up, b @ x, rtol=rtol, atol=atol) for x in expected)
                for conv, b in KNOWN_BIASES.items()}
        if fits[mine]:
            out[label] = f'matches the compiled {mine} bias'
        elif any(fits.values()):
            other = next(c for c, ok in fits.items() if ok)
            raise RuntimeError(f'{label} was uploaded with the {other} bias, but the build was read as {mine}')
        else:
            out[label] = "not verified: matches neither bias with the probe's matrix (different frames?)"
    return out


# OpenGL cube faces: direction and up vector (+X, -X, +Y, -Y, +Z, -Z)
CUBE_FACES = [((1, 0, 0), (0, -1, 0)), ((-1, 0, 0), (0, -1, 0)), ((0, 1, 0), (0, 0, 1)),
              ((0, -1, 0), (0, 0, -1)), ((0, 0, 1), (0, -1, 0)), ((0, 0, -1), (0, -1, 0))]


def defines(shaders_dir):
    """The #define names of the build's compiled.inc."""
    path = os.path.join(shaders_dir, 'compiled.inc')
    out = set()
    if os.path.isfile(path):
        with open(path, encoding='utf-8') as f:
            for line in f:
                if line.startswith('#define '):
                    out.add(line.split()[1])
    return out


def compiled_const(shaders_dir, name, default=None):
    """A `const ... name = value;` of compiled.inc as text."""
    path = os.path.join(shaders_dir, 'compiled.inc')
    if os.path.isfile(path):
        with open(path, encoding='utf-8') as f:
            for line in f:
                parts = line.replace(';', '').split()
                if len(parts) >= 5 and parts[0] == 'const' and parts[2] == name:
                    return ' '.join(parts[4:])
    return default


def glsl_mat4(floats, index=0):
    """A mat4 uploaded as 16 floats (column-major, as setFloats sends it)
    as a NumPy matrix that multiplies column vectors."""
    a = np.asarray(floats, dtype=np.float64)[index * 16:(index + 1) * 16]
    if a.size != 16:
        raise ValueError('not enough floats for a mat4')
    return a.reshape(4, 4).T


def look_at(eye, direction, up):
    f = np.asarray(direction, dtype=np.float64)
    f = f / np.linalg.norm(f)
    s = np.cross(f, up)
    s = s / np.linalg.norm(s)
    u = np.cross(s, f)
    m = np.identity(4)
    m[0, :3], m[1, :3], m[2, :3] = s, u, -f
    m[:3, 3] = -m[:3, :3] @ np.asarray(eye, dtype=np.float64)
    return m


def perspective90(near, far):
    m = np.zeros((4, 4))
    m[0, 0] = m[1, 1] = 1.0
    m[2, 2] = -(far + near) / (far - near)
    m[2, 3] = -2.0 * far * near / (far - near)
    m[3, 2] = -1.0
    return m


def walk(objs):
    for o in objs or []:
        yield o
        yield from walk(o.get('children'))


def scene_lights(scene):
    """[(object, light data)] in the order Iron adds them to
    Scene.active.lights (scene file order)."""
    datas = {d['name']: d for d in scene.get('light_datas') or []}
    return [(o, datas[o['data_ref']]) for o in walk(scene['objects'])
            if o.get('type') == 'light_object' and o.get('data_ref') in datas]


def iron_light_order(lights, defs):
    """Scene.active.lights as the render path sees it from the second frame
    on: sorted by type (stable, V8's TimSort) when clusters and spot lights
    are on (LightObject.updateClusters)."""
    if '_Clusters' in defs and '_Spot' in defs:
        return sorted(lights, key=lambda ld: ld[1]['type'])
    return list(lights)


def shadow_assignment(lights, defs):
    """Which shadow-map target each light renders into (Inc.drawShadowMap)
    and its index in the clustered light arrays (updateLightsArray skips
    suns and lights of strength 0)."""
    out = []
    point = spot = cluster = 0
    for obj, data in iron_light_order(lights, defs):
        kind = data['type']
        entry = {'name': obj['name'], 'type': kind, 'data': data, 'cast_shadow': bool(data.get('cast_shadow'))}
        if kind == 'sun':
            entry['target'] = 'shadowMap'
        elif kind == 'point':
            entry['target'] = f'shadowMapPoint[{point}]'
            point += 1
        else:
            entry['target'] = f'shadowMapSpot[{spot}]'
            spot += 1
        if kind != 'sun' and data.get('strength', 1.0) != 0.0:
            entry['cluster_index'] = cluster
            cluster += 1
        out.append(entry)
    return out


def material_cull_mode(scene, material, context):
    """The cull mode Iron draws `context` of `material` with: the material's
    override_context cull_mode when it has one (Two-Sided, or Fuzion's D15
    'none' for a lit-node material with Backface Culling off: ShaderContext
    applies it to every context of the material), else the context's own."""
    for m in scene.get('material_datas') or []:
        if m.get('name') == material:
            over = (m.get('override_context') or {}).get('cull_mode')
            if over is not None:
                return over
            break
    return context.get('cull_mode')


def cull(ctx, mode):
    import moderngl
    if mode in (None, 'none'):
        ctx.disable(moderngl.CULL_FACE)
        return
    ctx.enable(moderngl.CULL_FACE)
    ctx.front_face = 'ccw'
    # Kha: CullMode.Clockwise culls clockwise triangles, i.e. the back faces
    # of Blender's counter-clockwise meshes
    ctx.cull_face = 'back' if mode == 'clockwise' else 'front'


class Caster:
    """One mesh object drawn into shadow maps with its shadowmap context."""

    def __init__(self, ctx, obj, world, prog, vao, cull_mode, material):
        self.obj, self.world, self.prog, self.vao, self.cull_mode, self.material = \
            obj, world, prog, vao, cull_mode, material

    def draw(self, ctx, light_clip):
        import moderngl
        if 'LWVP' in self.prog:
            self.prog['LWVP'].write(np.ascontiguousarray((light_clip @ self.world).T, dtype=np.float32).tobytes())
        cull(ctx, self.cull_mode)
        self.vao.render(moderngl.TRIANGLES)


def quantize16(depth):
    return np.rint(np.clip(depth, 0.0, 1.0) * 65535.0) / 65535.0


def render_depth(ctx, size, casters, clips, viewports=None):
    """Depth (float, 16-bit values) of the casters seen through each clip
    matrix, into one texture of `size` (w, h), each clip into its viewport."""
    import moderngl
    tex = ctx.depth_texture(size)
    fbo = ctx.framebuffer(depth_attachment=tex)
    fbo.use()
    ctx.enable(moderngl.DEPTH_TEST)
    ctx.depth_func = '<'
    fbo.clear(depth=1.0)
    for i, clip in enumerate(clips):
        vp = viewports[i] if viewports else (0, 0, size[0], size[1])
        ctx.viewport = vp
        fbo.viewport = vp
        for c in casters:
            c.draw(ctx, clip)
    depth = np.frombuffer(tex.read(), dtype=np.float32).reshape(size[1], size[0])
    ctx.disable(moderngl.CULL_FACE)
    fbo.release()
    return tex, quantize16(depth)


def shadow_texture_2d(ctx, size, depth):
    tex = ctx.depth_texture(size, data=np.ascontiguousarray(depth, dtype=np.float32).tobytes())
    tex.compare_func = '<='
    tex.repeat_x = tex.repeat_y = False
    import moderngl
    tex.filter = (moderngl.LINEAR, moderngl.LINEAR)
    return tex


def zero_shadow_textures(ctx):
    """Depth-0 stand-ins for maps the render path never draws."""
    import moderngl
    t2 = ctx.depth_texture((1, 1), data=np.zeros(1, np.float32).tobytes())
    t2.compare_func = '<='
    t2.filter = (moderngl.LINEAR, moderngl.LINEAR)
    tc = ctx.depth_texture_cube((1, 1))
    for face in range(6):
        tc.write(face, np.zeros(1, np.float32).tobytes())
    tc.compare_func = '<='
    tc.filter = (moderngl.LINEAR, moderngl.LINEAR)
    return t2, tc


def build(ctx, shaders, assets, scene, uniforms, casters, defs, load_data, light_vps=None, bias=BIAS):
    """Renders every shadow map the scene's lights have this frame. Returns
    ({sampler name: texture}, record) for binding and the report.
    `bias` is the build's compiled bias matrix (compiled_bias): it is taken
    out of the uploaded matrices, and 2D maps are stored in its row order.
    `light_vps` ({light name: 4x4 matrix}, from the probe's state record)
    is each light's own view-projection matrix, the one Krom draws its map
    with; without it the sun and spot maps fall back to the matrices the
    camera pass received, which follow the last light drawn for the
    single-light uniforms (Fuzion F1, stock C17)."""
    light_vps = light_vps or {}
    import moderngl
    lights = scene_lights(scene)
    assign = shadow_assignment(lights, defs)
    textures, record = {}, {'assignment': [], 'maps': {}}
    spot_slots = {e['name']: e['cluster_index'] for e in assign
                  if e['type'] in ('spot', 'area') and 'cluster_index' in e}
    record['bias'] = {'convention': bias_convention(bias),
                      'verified': verify_bias(uniforms, light_vps, lights, bias,
                                              worlds=[c.world for c in casters], spot_slots=spot_slots)}
    size_2d = int(float(compiled_const(shaders, 'shadowmapSize', 'vec2(1024, 1024)').split('(')[1].split(',')[0]))
    cascades = int(compiled_const(shaders, 'shadowmapCascades', '1'))
    for e in assign:
        rec = {k: e[k] for k in ('name', 'type', 'target', 'cast_shadow') if k in e}
        if 'cluster_index' in e:
            rec['cluster_index'] = e['cluster_index']
        record['assignment'].append(rec)
        if not e['cast_shadow']:
            continue  # Armory still renders an empty (cleared) map; nothing reads it as shadow
        data = e['data']
        size = int(data.get('shadowmap_size') or size_2d)
        if e['type'] == 'sun':
            if '_CSM' in defs and 'casData' in uniforms:
                clips, vps = [], []
                for c in range(cascades):
                    b = np.array(bias, dtype=np.float64)
                    b[0, 0] /= cascades
                    b[0, 3] = b[0, 3] / cascades + c / cascades
                    clips.append(np.linalg.inv(b) @ glsl_mat4(uniforms['casData'], c))
                    vps.append((c * size, 0, size, size))
                tex, depth = render_depth(ctx, (size * cascades, size), casters, clips, vps)
                rec['source'] = 'casData'
            elif e['name'] in light_vps:
                tex, depth = render_depth(ctx, (size, size), casters, [light_vps[e['name']]])
                rec['source'] = 'light VP (probe)'
            elif 'fzLVP' in uniforms:
                clip = np.linalg.inv(bias) @ glsl_mat4(uniforms['fzLVP'])
                tex, depth = render_depth(ctx, (size, size), casters, [clip])
                rec['source'] = 'fzLVP'
            else:
                rec['skipped'] = 'no sun matrix among the uploaded uniforms'
                continue
            tex.release()
            depth = orient_rows(depth, bias)
            textures['shadowMap'] = shadow_texture_2d(ctx, depth.shape[::-1], depth)
        elif e['type'] == 'point':
            pos = light_position(uniforms, e)
            if pos is None:
                rec['skipped'] = 'no position among the uploaded uniforms'
                continue
            proj = perspective90(float(data['near_plane']), float(data['far_plane']))
            cube = ctx.depth_texture_cube((size, size))
            for face, (direction, up) in enumerate(CUBE_FACES):
                tex, depth = render_depth(ctx, (size, size), casters, [proj @ look_at(pos, direction, up)])
                tex.release()
                cube.write(face, np.ascontiguousarray(depth, dtype=np.float32).tobytes())
            cube.compare_func = '<='
            cube.filter = (moderngl.LINEAR, moderngl.LINEAR)
            textures[e['target']] = cube
            rec['position'] = [round(float(x), 6) for x in pos]
        else:
            if e['name'] in light_vps:
                clip = light_vps[e['name']]
                rec['source'] = 'light VP (probe)'
            else:
                m = spot_matrix(uniforms, e, defs)
                if m is None:
                    rec['skipped'] = 'no spot matrix among the uploaded uniforms'
                    continue
                clip = np.linalg.inv(bias) @ m
                rec['source'] = 'camera-pass uniform'
            tex, depth = render_depth(ctx, (size, size), casters, [clip])
            tex.release()
            textures[e['target']] = shadow_texture_2d(ctx, (size, size), orient_rows(depth, bias))
        record['maps'][e['target']] = {'light': e['name'], 'size': size}
    return textures, record


def light_position(uniforms, e):
    if 'cluster_index' in e and 'lightsArray' in uniforms:
        a = uniforms['lightsArray']
        i = e['cluster_index'] * 12
        if len(a) >= i + 3:
            return np.array(a[i:i + 3], dtype=np.float64)
    if 'pointPos' in uniforms:
        return np.array(uniforms['pointPos'], dtype=np.float64)
    return None


def light_vps_from_state(state_record):
    """{light name: 4x4 view-projection matrix} from a probe state record's
    light_matrices (FuzionProbe.lightMatrices; Kha's column-major order)."""
    out = {}
    for lm in (state_record or {}).get('light_matrices') or []:
        if lm.get('vp') and len(lm['vp']) == 16:
            out[lm['name']] = glsl_mat4(lm['vp'])
    return out


def spot_matrix(uniforms, e, defs):
    if '_Clusters' in defs and 'LWVPSpotArray' in uniforms and 'cluster_index' in e:
        return glsl_mat4(uniforms['LWVPSpotArray'], e['cluster_index'])
    for name in ('LWVPSpot', 'LWVPSpot[0]'):
        if name in uniforms:
            return glsl_mat4(uniforms[name])
    return None


def world_unpack(world, scale_pos):
    """Iron's Transform.worldUnpack: the world matrix with the mesh's
    scale_pos (MeshObject sets transform.scaleWorld to it) applied to the
    three basis columns, since Armory exports positions divided by it."""
    w = np.array(world, dtype=np.float64)
    w[:, :3] *= scale_pos
    return w


def make_casters(ctx, shaders, assets, scene, load_data, mesh_buffers, mesh_scale=None):
    """Every mesh object whose material has a shadowmap context. `mesh_scale`
    (object -> its mesh's scale_pos, after mesh_buffers loaded it) gives
    Iron's worldUnpack."""
    casters = []
    from glsl_exec_check import resolve_includes, row_major
    for obj in walk(scene['objects']):
        if obj.get('type') != 'mesh_object' or not obj.get('material_refs'):
            continue
        mat = obj['material_refs'][0]
        sdata = load_data(os.path.join(shaders, f'{mat}_data'))
        con = next((c for c in sdata['shader_datas'][0]['contexts'] if c['name'] == 'shadowmap'), None)
        if con is None:
            continue
        vert = resolve_includes(os.path.join(shaders, con['vertex_shader'] + '.glsl'), [shaders])
        frag = resolve_includes(os.path.join(shaders, con['fragment_shader'] + '.glsl'), [shaders])
        prog = ctx.program(vertex_shader=vert, fragment_shader=frag)
        vao = mesh_buffers(prog, obj)
        world = row_major(obj['transform']['values'])
        if mesh_scale is not None:
            world = world_unpack(world, mesh_scale(obj))
        casters.append(Caster(ctx, obj, world, prog, vao, material_cull_mode(scene, mat, con), mat))
    return casters


SAMPLER_DECL = re.compile(r'^(\s*)uniform\s+(sampler\w+)\s+(\w+)\s*(\[\s*(\w+)\s*\])?\s*;', re.M)


def assign_bindings(source, consts=None, start=0, shared=None):
    """Gives every sampler the shader source declares a texture unit of its
    own with layout(binding = N) (an array takes consecutive units), so no
    two sampler types ever share a unit. The std includes declare the same
    sampler in several #if branches with different array sizes; every
    declaration of one name gets the same first unit, and the name reserves
    as many units as its largest branch, so the unit recorded is right
    whichever branch the preprocessor keeps. New units start at `start`;
    a name in `shared` (the other stage's units) keeps its unit, since GL
    requires one binding per program-wide uniform. Returns
    (source, {name: (first unit, count)}, next free unit). `consts`
    resolves array sizes written as constants; a size no constant resolves
    belongs to a branch that cannot be active (the GLSL compiler would
    reject it otherwise) and reserves nothing extra."""
    consts = {k: v for k, v in dict(consts or {}).items() if v is not None}
    for name, value in re.findall(r'const\s+int\s+(\w+)\s*=\s*(\d+)\s*;', source):
        consts.setdefault(name, value)

    sizes = {}
    for m in SAMPLER_DECL.finditer(source):
        name, size = m.group(3), m.group(5)
        if not size:
            n = 1
        elif size.isdigit():
            n = int(size)
        elif size in consts:
            n = int(consts[size])
        else:
            n = 0
        sizes[name] = max(sizes.get(name, 0), n)
    units, nxt = {}, start
    for name, n in sizes.items():
        if shared and name in shared:
            units[name] = shared[name]
            continue
        n = max(n, 1)
        units[name] = (nxt, n)
        nxt += n

    def repl(m):
        name = m.group(3)
        return f'{m.group(1)}layout(binding = {units[name][0]}) uniform {m.group(2)} {name}{m.group(4) or ""};'
    out = SAMPLER_DECL.sub(repl, source)
    if units and '#version 450' not in out.split('\n', 1)[0]:
        raise ValueError('layout(binding) needs #version 420 or later')
    return out, units, nxt


def bind(textures, units, zero2d, zerocube):
    """Binds the shadow maps to the units assign_bindings chose; array
    elements without a drawn map get the depth-0 stand-in. Returns
    {sampler: drawn?}."""
    bound = {}
    for name in ('shadowMap', 'shadowMapPoint', 'shadowMapSpot'):
        if name not in units:
            continue
        first, n = units[name]
        for k in range(n):
            key = name if name == 'shadowMap' else f'{name}[{k}]'
            tex = textures.get(key) or (zerocube if name == 'shadowMapPoint' else zero2d)
            tex.use(location=first + k)
            bound[key] = key in textures
    return bound
