| Case | Mode | Edit | Handler errors: setup / export 1 / edit / export 2 / clean+export 3 | Edited data flagged after the edit | Flags still set when export 2 starts (materials, meshes) | Files export 2 rewrote | Files the edit changes | Stale after export 2 | F3 stale constants (export 2 / export 3) | Incremental equals fresh | Object sizes that differ from the geometry (export 1 / 2 / 3) | Exit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| natural_none | natural | none | 2 / 1 / 0 / 1 / 1 | - | 0/3, 0/3 | 15 | 0 | 0 | - | yes | 0 / 0 / 0 | 0 |
| natural_math_op | natural | math_op | 2 / 1 / 2 / 1 / 1 | Mat NO | 0/3, 0/3 | 15 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| natural_mesh | natural | mesh | 2 / 1 / 0 / 1 / 1 | Mesh yes | 0/3, 0/3 | 15 | 2 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| natural_mesh_material | natural | mesh_material | 2 / 1 / 2 / 1 / 1 | Mat NO, Mesh NO | 0/3, 0/3 | 15 | 3 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| natural_light | natural | light | 2 / 1 / 2 / 1 / 1 | - | 0/3, 0/3 | 15 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_dg_none | armory_dg | none | 0 / 0 / 0 / 0 / 0 | - | 0/3, 3/3 | 12 | 0 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_dg_math_op | armory_dg | math_op | 0 / 0 / 0 / 0 / 0 | Mat yes | 0/3, 2/3 | 13 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_dg_mesh | armory_dg | mesh | 0 / 0 / 0 / 0 / 0 | Mesh yes | 0/3, 2/3 | 13 | 2 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| armory_dg_mesh_material | armory_dg | mesh_material | 0 / 0 / 0 / 0 / 0 | Mat yes, Mesh yes | 0/3, 2/3 | 13 | 3 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| armory_dg_light | armory_dg | light | 0 / 0 / 0 / 0 / 0 | - | 0/3, 3/3 | 12 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_alone_none | armory_alone | none | 0 / 0 / 0 / 0 / 0 | - | 0/3, 3/3 | 12 | 0 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_alone_math_op | armory_alone | math_op | 0 / 0 / 0 / 0 / 0 | Mat yes | 0/3, 2/3 | 13 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| armory_alone_mesh | armory_alone | mesh | 0 / 0 / 0 / 0 / 0 | Mesh yes | 0/3, 2/3 | 13 | 2 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| armory_alone_mesh_material | armory_alone | mesh_material | 0 / 0 / 0 / 0 / 0 | Mat yes, Mesh yes | 0/3, 2/3 | 13 | 3 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| armory_alone_light | armory_alone | light | 0 / 0 / 0 / 0 / 0 | - | 0/3, 3/3 | 12 | 1 | 0 | - | yes | 0 / 0 / 0 | 0 |
| natural_mesh_clean2 | natural | mesh | 2 / 1 / 0 / 1 / 1 | Mesh yes | 0/3, 0/3 | 60 | 2 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |
| armory_alone_mesh_clean2 | armory_alone | mesh | 0 / 0 / 0 / 0 / 0 | Mesh yes | 0/3, 2/3 | 60 | 2 | 1: Scene.arm | - | NO | 0 / 1 / 0 | 0 |

Stale files (decoded; both versions kept under each case's kept/ folder):

- natural_mesh: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- natural_mesh_material: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- armory_dg_mesh: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- armory_dg_mesh_material: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- armory_alone_mesh: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- armory_alone_mesh_material: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- natural_mesh_clean2: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5
- armory_alone_mesh_clean2: `compiled/Assets/Scene.arm` (export 2 -> export 3): /objects[H11_Obj_A]/dimensions[2]: 0.0 -> 0.5

SDK unchanged: yes
Stand-in in place of Goo's handler (--standin-for-goo): a check of the tool, not of Goo
