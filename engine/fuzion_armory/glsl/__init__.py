"""Loader for Fuzion runtime GLSL snippets.

Each ``fz_*.glsl`` file starts with a comment header (purpose and
provenance) followed by GLSL function definitions. The header is stripped
before the code is handed to Armory, because Armory de-duplicates shader
functions by the text in front of the first '(' and a shared header
would make different functions look identical.
"""
import os

_DIR = os.path.dirname(os.path.abspath(__file__))
_cache = {}


def load(name: str) -> str:
    """Returns the GLSL code of ``glsl/<name>.glsl`` without its header."""
    if name not in _cache:
        with open(os.path.join(_DIR, name + '.glsl'), encoding='utf-8') as f:
            lines = f.read().splitlines()
        while lines and (not lines[0].strip() or lines[0].lstrip().startswith('//')):
            lines.pop(0)
        if not lines:
            raise ValueError(f'GLSL snippet {name} contains no code')
        _cache[name] = '\n'.join(lines).rstrip() + '\n'
    return _cache[name]
