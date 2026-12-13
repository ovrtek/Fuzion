"""Static checks on generated GLSL.

Provenance: original Fuzion code; see docs/PROVENANCE.md.
"""
import os
import re


def outputs_read_before_written(glsl):
    """Output variables of a vertex shader that main() reads before its
    first assignment to them (undefined values: Fuzion C15)."""
    outs = re.findall(r'^\s*out\s+\w+\s+(\w+)\s*;', glsl, re.M)
    body = glsl[glsl.find('void main()'):] if 'void main()' in glsl else ''
    bad = []
    for name in outs:
        for line in body.splitlines():
            if not re.search(r'\b' + name + r'\b', line):
                continue
            # first statement that mentions it: must assign it
            if not re.match(r'\s*' + name + r'(\.\w+)?\s*=[^=]', line):
                bad.append(name)
            break
    return bad


def shaders_reading_outputs_early(shader_dir, suffix='.vert.glsl'):
    """{file: [outputs]} for every shader in `shader_dir` whose main() reads
    an output before writing it."""
    found = {}
    for f in sorted(os.listdir(shader_dir)) if os.path.isdir(shader_dir) else []:
        if f.endswith(suffix):
            with open(os.path.join(shader_dir, f), encoding='utf-8', errors='replace') as fh:
                bad = outputs_read_before_written(fh.read())
            if bad:
                found[f] = bad
    return found
