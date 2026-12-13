# Fuzion regression results - goo-4.4.3-Goo-Engine

- Date (UTC): 2026-12-13T15:16:42+00:00
- Blender build: 4.4.3 Goo Engine (Goo Engine)
- Stock SDK copy: C:\Fuzion\TestResults\stock-sdk
- Fuzion SDK: C:\Fuzion\FuzionSDK-c12 (Fuzion commit d448c4621b561e2ff56270506d09a7d4f459b955)
- Phases: gameplay_forward, gameplay_deferred, gameplay_binary, materials, npr_twirl; target krom; compile True; run True; headless True; world probes on
- Totals: **265 passed, 0 failed, 1 skipped, 70 expected failures (known stock defects), 4 informational**
- Failures on the Fuzion SDK: **0**; on the stock reference: 0 (XFAIL = the stock copy shows a documented defect that Fuzion fixes)

| Test | Result | Detail |
|---|---|---|
| `unit.ArmPackReader.test_mixed_arrays_and_errors` | PASS |  |
| `unit.ArmPackReader.test_typed_arrays_and_scalars` | PASS |  |
| `unit.C12Patch.test_patch_restores_the_frame_and_adds_lines_only` | PASS |  |
| `unit.EnvmapMetadata.test_comment_only_difference_is_explained` | PASS |  |
| `unit.EnvmapMetadata.test_image_difference_is_not_explained` | PASS |  |
| `unit.EnvmapMetadata.test_volatile_stamp_fields_only` | PASS |  |
| `unit.ExportCheck.test_binary_references_get_the_arm_extension` | PASS |  |
| `unit.ExportCheck.test_complete_tree` | PASS |  |
| `unit.ExportCheck.test_missing_shader_data_and_world_shader` | PASS |  |
| `unit.ExtensionPackage.test_glsl_snippet_is_pinned` | PASS |  |
| `unit.ExtensionPackage.test_parse_twirl_emits_call_and_function` | PASS |  |
| `unit.ExtensionPackage.test_register_material_nodes` | PASS |  |
| `unit.IronLoaderRules.test_rules` | PASS |  |
| `unit.KromExit.test_normal_and_runner_endings` | PASS |  |
| `unit.KromExit.test_read_json_tolerates_partial_files` | PASS |  |
| `unit.KromExit.test_windows_crash_codes` | PASS |  |
| `unit.KromLogs.test_asset_errors_lf_and_crlf` | PASS |  |
| `unit.KromLogs.test_first_error_line_skips_the_source_excerpt` | PASS |  |
| `unit.KromLogs.test_probe_lines_are_filtered_from_the_probe_log` | PASS |  |
| `unit.KromRunner.test_iron_source_from_khamake_hxml` | PASS |  |
| `unit.KromRunner.test_probe_log_file_is_read` | PASS |  |
| `unit.KromRunner.test_startup_exception_is_collected_and_krom_stopped_early` | PASS |  |
| `unit.KromRunner.test_stdout_traces_on_linux` | PASS |  |
| `unit.NodeScripts.test_headless_models_direct3d11_row_padding` | PASS |  |
| `unit.NodeScripts.test_headless_runner_with_a_fake_game` | PASS |  |
| `unit.NodeScripts.test_headless_stops_at_a_buffer_overrun` | PASS |  |
| `unit.NodeScripts.test_no_syntax_newer_than_node_8` | PASS |  |
| `unit.ParityTools.test_analytic_reference` | PASS |  |
| `unit.ParityTools.test_metrics` | PASS |  |
| `unit.ParityTools.test_png_and_ppm_round_trip` | PASS |  |
| `unit.ParityTools.test_png_decoder_handles_all_filters` | PASS |  |
| `unit.PatchSeries.test_c10_field_table_kinds` | PASS |  |
| `unit.PatchSeries.test_c10_patch_keeps_armpack_and_converts_json` | PASS |  |
| `unit.PatchSeries.test_hook_calls_the_package_entry_point` | PASS |  |
| `unit.PatchSeries.test_patches_touch_only_pinned_files` | PASS |  |
| `unit.ProbeSource.test_no_render_target_read_through_getpixels` | PASS |  |
| `unit.ProbeSource.test_progress_and_final_result_files` | PASS |  |
| `unit.SceneTransformDiff.test_transform_only_and_real_differences` | PASS |  |
| `unit.TwirlMaths.test_amount_zero_is_identity` | PASS |  |
| `unit.TwirlMaths.test_centre_is_fixed_point` | PASS |  |
| `unit.TwirlMaths.test_rotation_form_equals_goo_polar_form` | PASS |  |
| `sdk.fuzion_built_from_these_patches` | PASS | 5 patches match sdk/patches |
| `sdk.fuzion_extension_current` | PASS | armory/blender/fuzion_armory matches engine/fuzion_armory |
| `export.fuzion.gameplay_forward` | PASS |  |
| `export.fuzion.gameplay_forward.references_complete` | PASS | 86 references, all present |
| `export.fuzion.gameplay_deferred` | PASS |  |
| `export.fuzion.gameplay_deferred.references_complete` | PASS | 90 references, all present |
| `export.fuzion.gameplay_binary` | PASS |  |
| `export.fuzion.gameplay_binary.references_complete` | PASS | 86 references, all present |
| `export.fuzion.materials` | PASS |  |
| `export.fuzion.materials.references_complete` | PASS | 690 references, all present |
| `export.fuzion.npr_twirl` | PASS |  |
| `export.fuzion.npr_twirl.references_complete` | PASS | 34 references, all present |
| `export.stock.gameplay_forward` | PASS |  |
| `export.stock.gameplay_forward.references_complete` | PASS | 86 references, all present |
| `export.stock.gameplay_deferred` | PASS |  |
| `export.stock.gameplay_deferred.references_complete` | PASS | 90 references, all present |
| `export.stock.gameplay_binary` | PASS |  |
| `export.stock.gameplay_binary.references_complete` | PASS | 86 references, all present |
| `export.stock.materials` | PASS |  |
| `export.stock.materials.references_complete` | PASS | 690 references, all present |
| `export.stock.npr_twirl` | PASS |  |
| `export.stock.npr_twirl.references_complete` | PASS | 34 references, all present |
| `c1.fixed.gameplay_forward` | PASS | Armory player UI draws in the game-running state |
| `c1.reproduced_on_stock.gameplay_forward` | PASS | UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found; UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found |
| `c1.fixed.gameplay_deferred` | PASS | Armory player UI draws in the game-running state |
| `c1.reproduced_on_stock.gameplay_deferred` | PASS | UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found; UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found |
| `c1.fixed.gameplay_binary` | PASS | Armory player UI draws in the game-running state |
| `c1.reproduced_on_stock.gameplay_binary` | PASS | UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found; UILayout.operator(): error with keyword argument "icon" - enum "SEQUENCE_COLOR_01" not found |
| `c2.fixed.gameplay_forward` | PASS | baked peak angles {'action_AV_Rig_AV_Attack.json': 1.2, 'action_AV_Rig_AV_Idle.json': 0.3, 'action_AV_Rig_AV_Shared_Dodge.json': -0.9, 'action_CrateAction.json': None} |
| `c2.reproduced_on_stock.gameplay_forward` | PASS | AV_Shared_Dodge: expected peak -0.9 rad, got 0.0 (1 distinct frames) |
| `c2.fixed.gameplay_deferred` | PASS | baked peak angles {'action_AV_Rig_AV_Attack.json': 1.2, 'action_AV_Rig_AV_Idle.json': 0.3, 'action_AV_Rig_AV_Shared_Dodge.json': -0.9, 'action_CrateAction.json': None} |
| `c2.reproduced_on_stock.gameplay_deferred` | PASS | AV_Shared_Dodge: expected peak -0.9 rad, got 0.0 (1 distinct frames) |
| `c2.fixed.gameplay_binary` | PASS | baked peak angles {'action_AV_Rig_AV_Attack.arm': 1.2, 'action_AV_Rig_AV_Idle.arm': 0.3, 'action_AV_Rig_AV_Shared_Dodge.arm': -0.9, 'action_CrateAction.arm': None} |
| `c2.reproduced_on_stock.gameplay_binary` | PASS | AV_Shared_Dodge: expected peak -0.9 rad, got 0.0 (1 distinct frames) |
| `c12.fixed.gameplay_forward` | PASS | 5 mesh objects at their scene positions |
| `c12.reproduced_on_stock.gameplay_forward` | PASS | Crate: exported at [2.0, 0.0, 3.72529], scene has [2.0, 0.0, 3.0]; PhysBox: exported at [-2.0, 0.0, 0.94253], scene has [-2.0, 0.0, 4.0] |
| `c12.fixed.gameplay_deferred` | PASS | 5 mesh objects at their scene positions |
| `c12.reproduced_on_stock.gameplay_deferred` | PASS | Crate: exported at [2.0, 0.0, 3.72529], scene has [2.0, 0.0, 3.0]; PhysBox: exported at [-2.0, 0.0, 0.94253], scene has [-2.0, 0.0, 4.0] |
| `c12.fixed.gameplay_binary` | PASS | 5 mesh objects at their scene positions |
| `c12.reproduced_on_stock.gameplay_binary` | PASS | Crate: exported at [2.0, 0.0, 3.72529], scene has [2.0, 0.0, 3.0]; PhysBox: exported at [-2.0, 0.0, 0.94253], scene has [-2.0, 0.0, 4.0] |
| `regression.identical_output.gameplay_forward` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); scene files identical except C12 object transforms (AVTest.json: Crate, PhysBox) |
| `regression.identical_output.gameplay_deferred` | PASS | 95 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); scene files identical except C12 object transforms (AVTest.json: Crate, PhysBox) |
| `regression.identical_output.gameplay_binary` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); scene files identical except C12 object transforms (AVTest.arm: Crate, PhysBox) |
| `regression.identical_output.materials` | PASS | 403 files compared; differences limited to files of newly supported nodes ['ShaderNodeTwirl']: ['build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeTwirl_mesh.frag.glsl']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File) |
| `regression.identical_output.npr_twirl` | PASS | 61 files compared; differences limited to Twirl material and its mesh: ['build_fuzion_baseline/compiled/Assets/meshes/mesh_TwirlPlane.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.vert.glsl']; env maps identical except Blender's JPEG comment … |
| `regression.material_coverage` | PASS | no node lost support; improved: ['ShaderNodeTwirl: unsupported -> accepted']; Fuzion status counts {'cannot_instantiate': 1, 'accepted': 68, 'unsupported': 37, 'no_outputs': 1, 'accepted_with_warnings': 2} |
| `npr.twirl.fuzion_translates` | PASS | node ShaderNodeTwirl (goo_engine_node); shaders ['NPR_Twirl_Mat_mesh.frag.glsl'] |
| `npr.twirl.stock_rejects` | PASS | stock Armory reports the node as not supported |
| `runtime.fuzion.gameplay_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.gameplay_forward.game_started_probe_active` | PASS | 238 frames |
| `headless.fuzion.gameplay_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.gameplay_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.gameplay_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.gameplay_forward.the_render_path_draws_draw_calls_issued` | PASS | 11541 indexed draws in 238 frames |
| `headless.fuzion.gameplay_forward.logic_nodes_on_init` | PASS |  |
| `headless.fuzion.gameplay_forward.mouse_logic_node` | PASS |  |
| `headless.fuzion.gameplay_forward.character_movement` | PASS |  |
| `headless.fuzion.gameplay_forward.traits_keyboard` | PASS |  |
| `headless.fuzion.gameplay_forward.object_animation` | PASS |  |
| `headless.fuzion.gameplay_forward.skeletal_animation` | PASS |  |
| `headless.fuzion.gameplay_forward.logic_keyboard_spawn` | PASS |  |
| `headless.fuzion.gameplay_forward.physics_fall` | PASS |  |
| `headless.fuzion.gameplay_forward.logic_gamepad_impulse` | PASS |  |
| `headless.fuzion.gameplay_forward.scene_transition_to_level2` | PASS |  |
| `headless.fuzion.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.json: 27 coefficients + padding |
| `runtime.fuzion.gameplay_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.gameplay_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.gameplay_forward.logic_nodes_on_init` | PASS |  |
| `runtime.fuzion.gameplay_forward.mouse_logic_node` | PASS |  |
| `runtime.fuzion.gameplay_forward.character_movement` | PASS |  |
| `runtime.fuzion.gameplay_forward.traits_keyboard` | PASS |  |
| `runtime.fuzion.gameplay_forward.object_animation` | PASS |  |
| `runtime.fuzion.gameplay_forward.skeletal_animation` | PASS |  |
| `runtime.fuzion.gameplay_forward.logic_keyboard_spawn` | PASS |  |
| `runtime.fuzion.gameplay_forward.physics_fall` | PASS |  |
| `runtime.fuzion.gameplay_forward.logic_gamepad_impulse` | PASS |  |
| `runtime.fuzion.gameplay_forward.scene_transition_to_level2` | PASS |  |
| `runtime.fuzion.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.json: 27 coefficients + padding |
| `runtime.fuzion.gameplay_forward.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 237, 233, 255] mean [209.14, 211.21, 210.5, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.gameplay_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.gameplay_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.gameplay_deferred.game_started_probe_active` | PASS | 238 frames |
| `headless.fuzion.gameplay_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.gameplay_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.gameplay_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.gameplay_deferred.the_render_path_draws_draw_calls_issued` | PASS | 12517 indexed draws in 238 frames |
| `headless.fuzion.gameplay_deferred.logic_nodes_on_init` | PASS |  |
| `headless.fuzion.gameplay_deferred.mouse_logic_node` | PASS |  |
| `headless.fuzion.gameplay_deferred.character_movement` | PASS |  |
| `headless.fuzion.gameplay_deferred.traits_keyboard` | PASS |  |
| `headless.fuzion.gameplay_deferred.object_animation` | PASS |  |
| `headless.fuzion.gameplay_deferred.skeletal_animation` | PASS |  |
| `headless.fuzion.gameplay_deferred.logic_keyboard_spawn` | PASS |  |
| `headless.fuzion.gameplay_deferred.physics_fall` | PASS |  |
| `headless.fuzion.gameplay_deferred.logic_gamepad_impulse` | PASS |  |
| `headless.fuzion.gameplay_deferred.scene_transition_to_level2` | PASS |  |
| `headless.fuzion.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.json: 27 coefficients + padding |
| `runtime.fuzion.gameplay_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.gameplay_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.gameplay_deferred.logic_nodes_on_init` | PASS |  |
| `runtime.fuzion.gameplay_deferred.mouse_logic_node` | PASS |  |
| `runtime.fuzion.gameplay_deferred.character_movement` | PASS |  |
| `runtime.fuzion.gameplay_deferred.traits_keyboard` | PASS |  |
| `runtime.fuzion.gameplay_deferred.object_animation` | PASS |  |
| `runtime.fuzion.gameplay_deferred.skeletal_animation` | PASS |  |
| `runtime.fuzion.gameplay_deferred.logic_keyboard_spawn` | PASS |  |
| `runtime.fuzion.gameplay_deferred.physics_fall` | PASS |  |
| `runtime.fuzion.gameplay_deferred.logic_gamepad_impulse` | PASS |  |
| `runtime.fuzion.gameplay_deferred.scene_transition_to_level2` | PASS |  |
| `runtime.fuzion.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.json: 27 coefficients + padding |
| `runtime.fuzion.gameplay_deferred.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [76, 108, 108, 255] max [216, 236, 233, 255] mean [209.23, 211.31, 210.6, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.gameplay_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.gameplay_binary.khamake_compile_krom` | PASS |  |
| `headless.fuzion.gameplay_binary.game_started_probe_active` | PASS | 238 frames |
| `headless.fuzion.gameplay_binary.no_script_exceptions` | PASS |  |
| `headless.fuzion.gameplay_binary.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.gameplay_binary.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.gameplay_binary.the_render_path_draws_draw_calls_issued` | PASS | 11541 indexed draws in 238 frames |
| `headless.fuzion.gameplay_binary.logic_nodes_on_init` | PASS |  |
| `headless.fuzion.gameplay_binary.mouse_logic_node` | PASS |  |
| `headless.fuzion.gameplay_binary.character_movement` | PASS |  |
| `headless.fuzion.gameplay_binary.traits_keyboard` | PASS |  |
| `headless.fuzion.gameplay_binary.object_animation` | PASS |  |
| `headless.fuzion.gameplay_binary.skeletal_animation` | PASS |  |
| `headless.fuzion.gameplay_binary.logic_keyboard_spawn` | PASS |  |
| `headless.fuzion.gameplay_binary.physics_fall` | PASS |  |
| `headless.fuzion.gameplay_binary.logic_gamepad_impulse` | PASS |  |
| `headless.fuzion.gameplay_binary.scene_transition_to_level2` | PASS |  |
| `headless.fuzion.gameplay_binary.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.arm: 27 coefficients + padding |
| `runtime.fuzion.gameplay_binary.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.gameplay_binary.no_script_exceptions` | PASS |  |
| `runtime.fuzion.gameplay_binary.logic_nodes_on_init` | PASS |  |
| `runtime.fuzion.gameplay_binary.mouse_logic_node` | PASS |  |
| `runtime.fuzion.gameplay_binary.character_movement` | PASS |  |
| `runtime.fuzion.gameplay_binary.traits_keyboard` | PASS |  |
| `runtime.fuzion.gameplay_binary.object_animation` | PASS |  |
| `runtime.fuzion.gameplay_binary.skeletal_animation` | PASS |  |
| `runtime.fuzion.gameplay_binary.logic_keyboard_spawn` | PASS |  |
| `runtime.fuzion.gameplay_binary.physics_fall` | PASS |  |
| `runtime.fuzion.gameplay_binary.logic_gamepad_impulse` | PASS |  |
| `runtime.fuzion.gameplay_binary.scene_transition_to_level2` | PASS |  |
| `runtime.fuzion.gameplay_binary.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.arm: 27 coefficients + padding |
| `runtime.fuzion.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 236, 233, 255] mean [209.16, 211.21, 210.5, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.gameplay_binary.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.fuzion.npr_twirl.game_started_probe_active` | PASS | 242 frames |
| `headless.fuzion.npr_twirl.no_script_exceptions` | PASS |  |
| `headless.fuzion.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.npr_twirl.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
| `runtime.fuzion.npr_twirl.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.npr_twirl.no_script_exceptions` | PASS |  |
| `runtime.fuzion.npr_twirl.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [127.5, 127.5, 127.5, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.npr_twirl.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.gameplay_forward.khamake_compile_krom` | PASS |  |
| `headless.stock.gameplay_forward.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.gameplay_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.gameplay_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.gameplay_forward.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `headless.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `runtime.stock.gameplay_forward.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseline\debu… |
| `runtime.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom-cwd\stderr.txt / C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom.log) |
| `runtime.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward… |
| `runtime.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\… |
| `runtime.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_… |
| `runtime.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay… |
| `runtime.stock.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_fo… |
| `runtime.stock.gameplay_forward.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseline\debu… |
| `runtime.stock.gameplay_deferred.khamake_compile_krom` | PASS |  |
| `headless.stock.gameplay_deferred.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.gameplay_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.gameplay_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.gameplay_deferred.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `headless.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `runtime.stock.gameplay_deferred.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_baseline\deb… |
| `runtime.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom-cwd\stderr.txt / C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom.log) |
| `runtime.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferre… |
| `runtime.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\… |
| `runtime.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion… |
| `runtime.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay… |
| `runtime.stock.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_de… |
| `runtime.stock.gameplay_deferred.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_baseline\deb… |
| `runtime.stock.gameplay_binary.khamake_compile_krom` | PASS |  |
| `headless.stock.gameplay_binary.game_started_probe_active` | PASS | 238 frames |
| `headless.stock.gameplay_binary.no_script_exceptions` | PASS |  |
| `headless.stock.gameplay_binary.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.gameplay_binary.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.gameplay_binary.the_render_path_draws_draw_calls_issued` | PASS | 11554 indexed draws in 238 frames |
| `headless.stock.gameplay_binary.logic_nodes_on_init` | PASS |  |
| `headless.stock.gameplay_binary.mouse_logic_node` | PASS |  |
| `headless.stock.gameplay_binary.character_movement` | PASS |  |
| `headless.stock.gameplay_binary.traits_keyboard` | PASS |  |
| `headless.stock.gameplay_binary.object_animation` | PASS |  |
| `headless.stock.gameplay_binary.skeletal_animation` | PASS |  |
| `headless.stock.gameplay_binary.logic_keyboard_spawn` | PASS |  |
| `headless.stock.gameplay_binary.physics_fall` | XFAIL | known stock defect C12 (objects exported after an animated armature carry the last baked frame; fixed by sdk/patches/0005): Crate: exported at [2.0, 0.0, 3.72529], scene has [2.0, 0.0, 3.0]; PhysBox: exported at [-2.0, 0.0, 0.94253], scene has [-2.0, 0.0, 4.0]; PhysBox fell from its authored height and rests above Ground |
| `headless.stock.gameplay_binary.logic_gamepad_impulse` | PASS |  |
| `headless.stock.gameplay_binary.scene_transition_to_level2` | PASS |  |
| `headless.stock.gameplay_binary.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.arm: 27 coefficients + padding |
| `runtime.stock.gameplay_binary.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.gameplay_binary.no_script_exceptions` | PASS |  |
| `runtime.stock.gameplay_binary.logic_nodes_on_init` | PASS |  |
| `runtime.stock.gameplay_binary.mouse_logic_node` | PASS |  |
| `runtime.stock.gameplay_binary.character_movement` | PASS |  |
| `runtime.stock.gameplay_binary.traits_keyboard` | PASS |  |
| `runtime.stock.gameplay_binary.object_animation` | PASS |  |
| `runtime.stock.gameplay_binary.skeletal_animation` | PASS |  |
| `runtime.stock.gameplay_binary.logic_keyboard_spawn` | PASS |  |
| `runtime.stock.gameplay_binary.physics_fall` | XFAIL | known stock defect C12 (objects exported after an animated armature carry the last baked frame; fixed by sdk/patches/0005): Crate: exported at [2.0, 0.0, 3.72529], scene has [2.0, 0.0, 3.0]; PhysBox: exported at [-2.0, 0.0, 0.94253], scene has [-2.0, 0.0, 4.0]; PhysBox fell from its authored height and rests above Ground |
| `runtime.stock.gameplay_binary.logic_gamepad_impulse` | PASS |  |
| `runtime.stock.gameplay_binary.scene_transition_to_level2` | PASS |  |
| `runtime.stock.gameplay_binary.world_irradiance_equals_the_exported_sh_coefficients` | PASS | env_World_irradiance.arm: 27 coefficients + padding |
| `runtime.stock.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 236, 233, 255] mean [209.15, 211.26, 210.53, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.gameplay_binary.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.stock.npr_twirl.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.npr_twirl.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `runtime.stock.npr_twirl.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debug\krom … |
| `runtime.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom-cwd\stderr.txt / C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom.log) |
| `runtime.stock.npr_twirl.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_… |
| `runtime.stock.npr_twirl.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-r4\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debug\krom … |
| `perf.gameplay_forward` | INFO | fuzion: 161 frames, mean 16.87 ms, p95 19.68 ms, max 48.36 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_deferred` | INFO | fuzion: 162 frames, mean 16.77 ms, p95 20.44 ms, max 41.46 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_binary` | INFO | fuzion: 161 frames, mean 16.84 ms, p95 20.56 ms, max 52.12 ms (1920x1080); stock: 161 frames, mean 16.87 ms, p95 19.90 ms, max 49.76 ms (1920x1080) - vsync-limited, informational |
| `perf.npr_twirl` | INFO | fuzion: 211 frames, mean 16.66 ms, p95 18.91 ms, max 19.45 ms (512x512) - vsync-limited, informational |
| `sdk.iron_source_compiled.fuzion` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\FuzionSDK-c12\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'npr_twirl'] |
| `c10.krom_js_has_fix.fuzion` | PASS | Data.parseJsonSceneRaw compiled into krom.js of ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'npr_twirl'] |
| `c10.fixed.gameplay_forward` | PASS | JSON scene data loaded; game started |
| `c10.fixed.gameplay_deferred` | PASS | JSON scene data loaded; game started |
| `c10.fixed.npr_twirl` | PASS | JSON scene data loaded; game started |
| `sdk.iron_source_compiled.stock` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\TestResults\stock-sdk\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'npr_twirl'] |
| `c10.krom_js_has_fix.stock` | PASS | stock krom.js has no C10 loader |
| `c10.reproduced_on_stock.gameplay_forward` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.reproduced_on_stock.gameplay_deferred` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.reproduced_on_stock.npr_twirl` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.loader.rules_match_sceneformat` | PASS | patch converts exactly the 29 typed-array fields of SceneFormat.hx (unreferenced: ['TAnimationTransform.values']) |
| `c10.loader.irradiance.sh27_json` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh28_json_padded` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_json_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-r4/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_json_truncated_irradiance.json" has 26 values, expected 27 |
| `c10.loader.irradiance.sh_json_non_number` | PASS | Scene data (JSON): "irradiance" holds a non-numeric value (x) |
| `c10.loader.irradiance.sh_json_missing` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-r4/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh_json_missing_irradiance.json" has 0 values, expected 27 |
| `c10.loader.irradiance.sh27_armpack` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_armpack_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-r4/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_armpack_truncated_irradiance.arm" has 26 values, expected 27 |
| `c10.loader.fuzion.scenes.gameplay_forward` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_deferred` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_binary` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.npr_twirl` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.reproduced_on_stock.loader` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.loader.stock_armpack_irradiance` | PASS | stock Iron reads ArmPack irradiance correctly (the binary path the fix leaves unchanged) |
| `c10.loader.stock.scenes.gameplay_forward` | XFAIL | known stock defect C10: 13/21 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_deferred` | XFAIL | known stock defect C10: 13/21 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_binary` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.npr_twirl` | XFAIL | known stock defect C10: 3/6 files fail, e.g. NPRTwirl.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+5 more); env_World_i |
| `parity.twirl.glsl_fuzion_vs_analytic` | SKIP | {"skipped": "moderngl not installed"} |
| `parity.twirl.krom_vs_analytic` | PASS | Krom runtime capture: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.goo_render_vs_analytic` | PASS | Goo Engine render: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.krom_vs_goo_render` | PASS | identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `sdk.fuzion_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.stock_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.original_unchanged` | PASS | 14180 files: paths, sizes and mtimes unchanged |
