"""Fuzion Engine extension package for ArmorySDK-2026-2.

Installed into a Fuzion SDK copy as ``armory/blender/fuzion_armory`` by
``tools/sdk/make_fuzion_sdk.py``. Armory's material node table
(``arm.material.node_meta``, extended by Fuzion patch 0003) imports this
package and calls :func:`register_material_nodes` every time the table is
(re)loaded.

Only exporter-side Python lives here. Runtime GLSL emitted into games is
kept in ``glsl/``, runtime Haxe in ``engine/Sources/fuzion`` (installed as
``armory/Sources/fuzion``); both are tracked in ``docs/PROVENANCE.md``.
"""

FUZION_VERSION = (0, 2, 0)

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
    # Conditional nodes need SDK patch 0015 (EXTENSION_CONDITIONS); without it
    # they are left to Armory, which then treats them as stock does.
    if hasattr(node_meta, 'EXTENSION_CONDITIONS'):
        for spec in nodes.CONDITIONAL_NODES:
            node_meta.register_extension_node(
                spec.type_identifier,
                node_meta.MaterialNodeMeta(parse_func=spec.parse_func, compute_dxdy_variants=dxdy[spec.dxdy]),
                applies=spec.applies,
            )


def register_hooks(node_meta) -> None:
    """Registers Fuzion's exporter hooks (lit-node materials, Goo light units)
    with Armory's extension hook table (SDK patch 0007)."""
    from . import hooks
    hooks.register(node_meta)


def registered_node_types() -> list:
    """Node type identifiers this package handles (for tests and reports);
    the conditional ones (CONDITIONAL_NODES) only where their condition holds."""
    return [spec.type_identifier for spec in nodes.MATERIAL_NODES + nodes.CONDITIONAL_NODES]
