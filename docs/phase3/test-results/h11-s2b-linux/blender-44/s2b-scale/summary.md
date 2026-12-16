| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1_goo_alone_material_n5 | standin | material | nogroups | 5 | 1 | standin 1 | none | 0 (0) | 0 | 0/7 | - | - | 995 | yes / yes | 0.0019 | 239 | 0 |
| G1_goo_alone_material_n50 | standin | material | nogroups | 50 | 1 | standin 1 | none | 0 (0) | 0 | 0/52 | - | - | 995 | yes / yes | 0.0032 | 246 | 0 |
| G1_goo_alone_material_n500 | standin | material | nogroups | 500 | 1 | standin 1 | none | 0 (0) | 0 | 0/502 | - | - | 995 | yes / yes | 0.017 | 313 | 0 |
| G2_goo_armory_material_n5 | standin,armory | material | nogroups | 5 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/7 | Mat NO | 0/5, 0/5 | 995 | yes / yes | 0.0702 | 258 | 0 |
| G2_goo_armory_material_n50 | standin,armory | material | nogroups | 50 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/52 | Mat NO | 0/50, 0/50 | 995 | yes / yes | 0.4483 | 265 | 0 |
| G2_goo_armory_material_n500 | standin,armory | material | nogroups | 500 | 332 | armory 332, standin 332 | armory: MemoryError 1, standin: MemoryError 1 RecursionError 1 | 3 (0) | 2 | 1/502 | Mat NO | 0/500, 0/500 | 995 | yes / yes | 5.2455 | 335 | 0 |
| G4_goo_armory_dg_material_n5 | standin,armory_dg | material | nogroups | 5 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/7 | Mat yes | 5/5, 1/5 | 995 | yes / yes | 0.0023 | 257 | 0 |
| G4_goo_armory_dg_material_n50 | standin,armory_dg | material | nogroups | 50 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/52 | Mat yes | 50/50, 1/50 | 995 | yes / yes | 0.0044 | 263 | 0 |
| G4_goo_armory_dg_material_n500 | standin,armory_dg | material | nogroups | 500 | 1 | armory_dg 1, standin 1 | none | 0 (0) | 0 | 0/502 | Mat yes | 500/500, 1/500 | 995 | yes / yes | 0.0369 | 329 | 0 |

SDK unchanged: yes
Stand-in in place of Goo's handler (--standin-for-goo): a check of the tool, not of Goo
