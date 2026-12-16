| Case | Handlers | Trigger | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | arm_cached reset | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0_armory_alone | armory | material | 1 | armory 1 | none | 0 (0) | 0 | n/a | Mat yes | yes / yes | 0.0001 | 190 | 0 |
| G0_armory_alone_groups | armory | groups | 0 | armory 0 | none | 0 (0) | 0 | n/a | Mat NO | yes / yes | 0.0 | 188 | 0 |
| G1_goo_alone | goo | material | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | yes / yes | 0.0004 | 343 | 0 |
| G1_goo_alone_groups | goo | groups | 0 | goo 0 | none | 0 (0) | 0 | 5/5 (after render: 0) | - | yes / yes | 0.0 | 344 | 0 |
| G2_goo_armory | goo,armory | material | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | yes / yes | 0.0373 | 377 | 0 |
| G2_goo_armory_light | goo,armory | light | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | - | yes / yes | 0.0357 | 377 | 0 |
| G2_goo_armory_groups | goo,armory | groups | 0 | armory 0, goo 0 | none | 0 (0) | 0 | 5/5 (after render: 0) | Mat NO | yes / yes | 0.0 | 377 | 0 |
| G2_goo_armory_evaluate | goo,armory | evaluate | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | yes / yes | 0.0467 | 393 | 0 |
| G2_goo_armory_mesh | goo,armory | mesh | 1 | armory 1, goo 1 | none | 0 (0) | 0 | 5/5 (after render: 0) | Mesh yes | yes / yes | 0.0002 | 408 | 0 |
| G2_goo_armory_mesh_material | goo,armory | mesh_material | 332 | armory 332, goo 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO, Mesh NO | yes / yes | 0.0497 | 393 | 0 |
| G2_goo_armory_raw | goo,armory | material | 0 | raw | none | 2 (0) | 1 | 1/5 (after render: 0) | Mat yes | yes / yes | 0.0684 | 410 | 0 |
| G3_armory_then_goo | armory,goo | material | 1 | armory 1, goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | Mat yes | yes / yes | 0.0004 | 391 | 0 |
| G4_goo_armory_dg | goo,armory_dg | groups | 0 | armory_dg 0, goo 0 | none | 0 (0) | 0 | 5/5 (after render: 0) | Mat NO | yes / yes | 0.0 | 392 | 0 |
| G5_goo_armory_guard | goo,armory_guard | groups | 0 | armory_guard 0, goo 0 | none | 0 (0) | 0 | 5/5 (after render: 0) | Mat NO | yes / yes | 0.0 | 375 | 0 |
| G6_armory_alone_observe | armory,observe | mesh_material | 1 | armory 1, observe 1 | none | 0 (0) | 0 | n/a | Mat yes, Mesh yes | yes / yes | 0.0003 | 191 | 0 |
| G6_goo_armory_observe | goo,armory,observe | mesh_material | 332 | armory 332, goo 332, observe 332 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1, observe: MemoryError 1 | 7 (3) | 3 | 1/5 (after render: 0) | Mat NO, Mesh NO | yes / yes | 0.0442 | 377 | 0 |

SDK unchanged: yes
