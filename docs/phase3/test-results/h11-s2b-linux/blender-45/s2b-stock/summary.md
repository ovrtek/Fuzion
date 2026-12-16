| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0_armory_alone_material | armory | material | nogroups | 3 | 1 | armory 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 1/3, 1/3 | 995 | yes / yes | 0.0023 | 263 | 0 |
| G0_armory_alone_groups_op_g | armory | groups_op | groups | 3 | 1 | armory 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0026 | 263 | 0 |
| G1_goo_alone_material | standin | material | nogroups | 3 | 1 | standin 1 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0014 | 245 | 0 |
| G1_goo_alone_light | standin | light | nogroups | 3 | 1 | standin 1 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0013 | 245 | 0 |
| G1_goo_alone_groups_op | standin | groups_op | nogroups | 3 | 1 | standin 1 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0019 | 245 | 0 |
| G1_goo_alone_groups_op_g | standin | groups_op | groups | 3 | 1 | standin 1 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0016 | 245 | 0 |
| G1_goo_alone_groups_light_g | standin | groups_light | groups | 3 | 1 | standin 1 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0019 | 245 | 0 |
| G1_goo_alone_groups_rename_g | standin | groups_rename | groups | 3 | 0 | standin 0 | none | 0 (0) | 0 | 0/5 | - | - | 995 | yes / yes | 0.0007 | 244 | 0 |
| G2_goo_armory_material | standin,armory | material | nogroups | 3 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0421 | 264 | 0 |
| G2_goo_armory_light | standin,armory | light | nogroups | 3 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | - | 0/3, 0/3 | 995 | yes / yes | 0.0459 | 264 | 0 |
| G2_goo_armory_evaluate | standin,armory | evaluate | nogroups | 3 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0529 | 264 | 0 |
| G2_goo_armory_mesh | standin,armory | mesh | nogroups | 3 | 1 | armory 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mesh yes | 0/3, 1/3 | 995 | yes / yes | 0.0026 | 263 | 0 |
| G2_goo_armory_mesh_material | standin,armory | mesh_material | nogroups | 3 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO, Mesh NO | 0/3, 0/3 | 995 | yes / yes | 0.0464 | 264 | 0 |
| G2_goo_armory_groups_op | standin,armory | groups_op | nogroups | 3 | 331 | armory 331, standin 331 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0472 | 264 | 0 |
| G2_goo_armory_material_g | standin,armory | material | groups | 3 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0433 | 264 | 0 |
| G2_goo_armory_groups_op_g | standin,armory | groups_op | groups | 3 | 331 | armory 331, standin 331 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.047 | 264 | 0 |
| G2_goo_armory_groups_light_g | standin,armory | groups_light | groups | 3 | 331 | armory 331, standin 331 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/5 | - | 0/3, 0/3 | 995 | yes / yes | 0.0507 | 264 | 0 |
| G2_goo_armory_groups_rename_g | standin,armory | groups_rename | groups | 3 | 0 | armory 0, standin 0 | none | 0 (0) | 0 | 0/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0016 | 263 | 0 |
| G3_armory_then_goo_material | armory,standin | material | nogroups | 3 | 1 | armory 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 1/3, 1/3 | 995 | yes / yes | 0.0033 | 263 | 0 |
| G3_armory_then_goo_groups_op_g | armory,standin | groups_op | groups | 3 | 1 | armory 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0036 | 263 | 0 |
| G4_goo_armory_dg_material | standin,armory_dg | material | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.0031 | 263 | 0 |
| G4_goo_armory_dg_light | standin,armory_dg | light | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | - | 3/3, 0/3 | 995 | yes / yes | 0.003 | 263 | 0 |
| G4_goo_armory_dg_evaluate | standin,armory_dg | evaluate | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.0036 | 263 | 0 |
| G4_goo_armory_dg_mesh | standin,armory_dg | mesh | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mesh yes | 0/3, 1/3 | 995 | yes / yes | 0.0032 | 263 | 0 |
| G4_goo_armory_dg_mesh_material | standin,armory_dg | mesh_material | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes, Mesh yes | 3/3, 1/3 | 995 | yes / yes | 0.0035 | 263 | 0 |
| G4_goo_armory_dg_groups_op | standin,armory_dg | groups_op | nogroups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0042 | 263 | 0 |
| G4_goo_armory_dg_material_g | standin,armory_dg | material | groups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 1/3 | 995 | yes / yes | 0.0031 | 263 | 0 |
| G4_goo_armory_dg_groups_op_g | standin,armory_dg | groups_op | groups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes | 3/3, 3/3 | 995 | yes / yes | 0.0033 | 263 | 0 |
| G4_goo_armory_dg_groups_light_g | standin,armory_dg | groups_light | groups | 3 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/5 | - | 3/3, 3/3 | 995 | yes / yes | 0.0035 | 263 | 0 |
| G4_goo_armory_dg_groups_rename_g | standin,armory_dg | groups_rename | groups | 3 | 0 | armory_dg 0, standin 0 | none | 0 (0) | 0 | 0/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0016 | 263 | 0 |
| G5_goo_armory_guard_material | standin,armory_guard | material | nogroups | 3 | 2 | armory_guard 2, standin 2 | none | 0 (0) | 0 | 0/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0043 | 263 | 0 |
| G5_goo_armory_guard_mesh_material | standin,armory_guard | mesh_material | nogroups | 3 | 2 | armory_guard 2, standin 2 | none | 0 (0) | 0 | 0/5 | Mat NO, Mesh NO | 0/3, 0/3 | 995 | yes / yes | 0.0043 | 263 | 0 |
| G5_goo_armory_guard_groups_op_g | standin,armory_guard | groups_op | groups | 3 | 2 | armory_guard 2, standin 2 | none | 0 (0) | 0 | 0/5 | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0045 | 263 | 0 |
| G6_goo_armory_dg_observe_mesh_material | standin,armory_dg,observe | mesh_material | nogroups | 3 | 1 | armory_dg 1, observe 1, standin 1 | none | 0 (0) | 0 | 0/5 | Mat yes, Mesh yes | 3/3, 1/3 | 995 | yes / yes | 0.0035 | 263 | 0 |

SDK unchanged: yes
Stand-in in place of Goo's handler (--standin-for-goo): a check of the tool, not of Goo
