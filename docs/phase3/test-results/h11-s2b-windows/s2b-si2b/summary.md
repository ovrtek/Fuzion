| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0_armory_alone_material | armory | material | nogroups | 3 | 1 | armory 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 1/3, 1/3 | 995 | yes / yes | 0.0018 | 408 | 0 |
| G0_armory_alone_groups_op_g | armory | groups_op | groups | 3 | 1 | armory 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0025 | 408 | 0 |
| G1_goo_alone_material | goo | material | nogroups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.0018 | 361 | 0 |
| G1_goo_alone_light | goo | light | nogroups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.002 | 345 | 0 |
| G1_goo_alone_groups_op | goo | groups_op | nogroups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.0022 | 345 | 0 |
| G1_goo_alone_groups_op_g | goo | groups_op | groups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.0021 | 345 | 0 |
| G1_goo_alone_groups_light_g | goo | groups_light | groups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.0027 | 345 | 0 |
| G1_goo_alone_groups_rename_g | goo | groups_rename | groups | 3 | 0 | goo 0 | none | 0 (0) | 0 | 5/5 (after render: 0) | - | - | 995 | yes / yes | 0.0008 | 345 | 0 |
| G2_goo_armory_material | goo,armory | material | nogroups | 3 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0499 | 393 | 0 |
| G2_goo_armory_light | goo,armory | light | nogroups | 3 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | - | 0/3, 0/3 | 995 | yes / yes | 0.0489 | 377 | 0 |
| G2_goo_armory_evaluate | goo,armory | evaluate | nogroups | 3 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0518 | 393 | 0 |
| G2_goo_armory_mesh | goo,armory | mesh | nogroups | 3 | 1 | armory 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mesh yes | 0/3, 1/3 | 995 | yes / yes | 0.0027 | 408 | 0 |
| G2_goo_armory_mesh_material | goo,armory | mesh_material | nogroups | 3 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO, Mesh NO | 0/3, 0/3 | 995 | yes / yes | 0.0358 | 377 | 0 |
| G2_goo_armory_groups_op | goo,armory | groups_op | nogroups | 3 | 331 | armory 331, goo 331 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0559 | 377 | 0 |
| G2_goo_armory_material_g | goo,armory | material | groups | 3 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0457 | 377 | 0 |
| G2_goo_armory_groups_op_g | goo,armory | groups_op | groups | 3 | 331 | armory 331, goo 331 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0502 | 393 | 0 |
| G2_goo_armory_groups_light_g | goo,armory | groups_light | groups | 3 | 331 | armory 331, goo 331 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | - | 0/3, 0/3 | 995 | yes / yes | 0.0488 | 377 | 0 |
| G2_goo_armory_groups_rename_g | goo,armory | groups_rename | groups | 3 | 0 | armory 0, goo 0 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0019 | 376 | 0 |
| G3_armory_then_goo_material | armory,goo | material | nogroups | 3 | 1 | armory 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 1/3, 1/3 | 995 | yes / yes | 0.0023 | 376 | 0 |
| G3_armory_then_goo_groups_op_g | armory,goo | groups_op | groups | 3 | 1 | armory 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0033 | 376 | 0 |
| G4_goo_armory_dg_material | goo,armory_dg | material | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.0024 | 392 | 0 |
| G4_goo_armory_dg_light | goo,armory_dg | light | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | 3/3, 0/3 | 995 | yes / yes | 0.0031 | 376 | 0 |
| G4_goo_armory_dg_evaluate | goo,armory_dg | evaluate | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.0027 | 392 | 0 |
| G4_goo_armory_dg_mesh | goo,armory_dg | mesh | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mesh yes | 0/3, 1/3 | 995 | yes / yes | 0.0029 | 408 | 0 |
| G4_goo_armory_dg_mesh_material | goo,armory_dg | mesh_material | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes, Mesh yes | 3/3, 1/3 | 995 | yes / yes | 0.0028 | 376 | 0 |
| G4_goo_armory_dg_groups_op | goo,armory_dg | groups_op | nogroups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0035 | 376 | 0 |
| G4_goo_armory_dg_material_g | goo,armory_dg | material | groups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.003 | 376 | 0 |
| G4_goo_armory_dg_groups_op_g | goo,armory_dg | groups_op | groups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.004 | 376 | 0 |
| G4_goo_armory_dg_groups_light_g | goo,armory_dg | groups_light | groups | 3 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | 3/3, 3/3 | 995 | yes / yes | 0.0034 | 376 | 0 |
| G4_goo_armory_dg_groups_rename_g | goo,armory_dg | groups_rename | groups | 3 | 0 | armory_dg 0, goo 0 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0016 | 408 | 0 |
| G5_goo_armory_guard_material | goo,armory_guard | material | nogroups | 3 | 2 | armory_guard 2, goo 2 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0031 | 376 | 0 |
| G5_goo_armory_guard_mesh_material | goo,armory_guard | mesh_material | nogroups | 3 | 2 | armory_guard 2, goo 2 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat NO, Mesh NO | 0/3, 0/3 | 995 | yes / yes | 0.0029 | 376 | 0 |
| G5_goo_armory_guard_groups_op_g | goo,armory_guard | groups_op | groups | 3 | 2 | armory_guard 2, goo 2 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0037 | 392 | 0 |
| G6_goo_armory_dg_observe_mesh_material | goo,armory_dg,observe | mesh_material | nogroups | 3 | 1 | armory_dg 1, goo 1, observe 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes, Mesh yes | 3/3, 1/3 | 995 | yes / yes | 0.0024 | 376 | 0 |

SDK unchanged: yes
