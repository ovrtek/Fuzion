| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1_goo_alone_material_n5 | goo | material | nogroups | 5 | 1 | goo 1 | none | 0 (0) | 0 | 0/7 (after render: 0) | - | - | 995 | yes / yes | 0.0015 | 344 | 0 |
| G1_goo_alone_material_n50 | goo | material | nogroups | 50 | 1 | goo 1 | none | 0 (0) | 0 | 0/52 (after render: 0) | - | - | 995 | yes / yes | 0.0021 | 361 | 0 |
| G1_goo_alone_material_n500 | goo | material | nogroups | 500 | 1 | goo 1 | none | 0 (0) | 0 | 0/502 (after render: 0) | - | - | 995 | yes / yes | 0.0108 | 507 | 0 |
| G2_goo_armory_material_n5 | goo,armory | material | nogroups | 5 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/7 (after render: 0) | Mat NO | 0/5, 0/5 | 995 | yes / yes | 0.0539 | 377 | 0 |
| G2_goo_armory_material_n50 | goo,armory | material | nogroups | 50 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/52 (after render: 0) | Mat NO | 0/50, 0/50 | 995 | yes / yes | 0.2967 | 393 | 0 |
| G2_goo_armory_material_n500 | goo,armory | material | nogroups | 500 | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/502 (after render: 0) | Mat NO | 0/500, 0/500 | 995 | yes / yes | 3.3455 | 524 | 0 |
| G4_goo_armory_dg_material_n5 | goo,armory_dg | material | nogroups | 5 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/7 (after render: 0) | Mat yes | 5/5, 1/5 | 995 | yes / yes | 0.0029 | 377 | 0 |
| G4_goo_armory_dg_material_n50 | goo,armory_dg | material | nogroups | 50 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/52 (after render: 0) | Mat yes | 50/50, 1/50 | 995 | yes / yes | 0.0032 | 393 | 0 |
| G4_goo_armory_dg_material_n500 | goo,armory_dg | material | nogroups | 500 | 1 | armory_dg 1, goo 1 | none | 0 (0) | 0 | 0/502 (after render: 0) | Mat yes | 500/500, 1/500 | 995 | yes / yes | 0.0212 | 539 | 0 |

SDK unchanged: yes
