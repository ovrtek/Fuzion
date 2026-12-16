| Case | Handlers | Trigger | Scene | Owners | Max nesting | Calls per handler | Exceptions seen by wrappers | Handler errors in stderr (no detail) | lost sys.stderr | Stored values wrong | Edited data flagged | Flags reset (materials, meshes) | Headroom at change | Later error printed | Time (s) | Peak memory (MB) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1_goo_alone_groups_op | goo | groups_op | nogroups | 3 | 1 | goo 1 | none | 0 (0) | 0 | 0/5 (after render: 0) | - | - | 995 | yes / yes | 0.0037 | 344 | 0 |
| G2_goo_armory_groups_op_g | goo,armory | groups_op | groups | 3 | 331 | armory 331, goo 331 | armory: MemoryError 1, goo: MemoryError 1 RecursionError 1 | 5 (2) | 2 | 1/5 (after render: 0) | Mat NO | 0/3, 0/3 | 995 | yes / yes | 0.0561 | 377 | 0 |

SDK unchanged: yes
