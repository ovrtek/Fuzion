"""Fuzion Engine extension package for ArmorySDK-2026-2.

Installed into a Fuzion SDK copy as ``armory/blender/fuzion_armory`` by
``tools/sdk/make_fuzion_sdk.py``. Armory's material node table
(``arm.material.node_meta``, extended by Fuzion patch 0003) imports this
package and calls :func:`register_material_nodes` every time the table is
(re)loaded.

Only exporter-side Python lives here. Runtime GLSL emitted into games is
kept in ``glsl/`` and tracked separately in ``docs/PROVENANCE.md``.
"""

FUZION_VERSION = (0, 1, 0)

from . import nodes  # noqa: E402


def register_material_nodes(node_meta) -> None:
    """Registers Fuzion's material node parsers with Armory.

    ``node_meta`` is Armory's ``arm.material.node_meta`` module. It is
    passed in (rather than imported) because this runs while that module
    is still being initialised.
    """
    dxdy = {
        'always': node_meta.ComputeDXDYVariant.ALWAYS,
        'never': node_meta.ComputeDXDYVariant.NEVER,
        'dynamic': node_meta.ComputeDXDYVariant.DYNAMIC,
    }
    for spec in nodes.MATERIAL_NODES:
        node_meta.register_extension_node(
            spec.type_identifier,
            node_meta.MaterialNodeMeta(parse_func=spec.parse_func, compute_dxdy_variants=dxdy[spec.dxdy]),
        )


def registered_node_types() -> list:
    """Node type identifiers this package handles (for tests and reports)."""
    return [spec.type_identifier for spec in nodes.MATERIAL_NODES]
