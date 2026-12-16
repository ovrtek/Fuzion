| Case | Mode | Edit | Handler errors: setup / export 1 / edit / export 2 / clean+export 3 | Edited data flagged after the edit | Flags still set when export 2 starts (materials, meshes) | Files export 2 rewrote | Files the edit changes | Stale after export 2 | F3 stale constants (export 2 / export 3) | Incremental equals fresh | Object sizes that differ from the geometry (export 1 / 2 / 3) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| f3_natural_none | natural | none | 2 / 1 / 0 / 1 / 1 | - | 0/23, 0/29 | 79 | 0 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_natural_f3_op | natural | f3_op | 2 / 1 / 2 / 1 / 1 | - | 0/23, 0/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_natural_f3_rename | natural | f3_rename | 2 / 1 / 0 / 1 / 1 | - | 0/23, 0/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_natural_f3_py | natural | f3_py | 2 / 1 / 0 / 1 / 1 | - | 0/23, 0/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_dg_none | armory_dg | none | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 0 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_dg_f3_op | armory_dg | f3_op | 0 / 0 / 0 / 0 / 0 | - | 0/23, 0/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_dg_f3_rename | armory_dg | f3_rename | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_dg_f3_py | armory_dg | f3_py | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_alone_none | armory_alone | none | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 0 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_alone_f3_op | armory_alone | f3_op | 0 / 0 / 0 / 0 / 0 | - | 0/23, 0/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_alone_f3_rename | armory_alone | f3_rename | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |
| f3_armory_alone_f3_py | armory_alone | f3_py | 0 / 0 / 0 / 0 / 0 | - | 0/23, 28/29 | 79 | 19 | 0 | 0/21 / 0/21 | yes | 0 / 0 / 0 | 0 |

SDK unchanged: yes
Stand-in in place of Goo's handler (--standin-for-goo): a check of the tool, not of Goo
