# Fuzion regression results - goo-4.4.3-Goo-Engine

- Date (UTC): 2026-12-13T18:18:04+00:00
- Blender build: 4.4.3 Goo Engine (Goo Engine)
- Stock SDK copy: C:\Fuzion\TestResults\stock-sdk
- Test code: Fuzion checkout f1bcad2363c98e63d23f24577899441cf990a008
- Fuzion SDK: C:\Fuzion\FuzionSDK-m0 (built from Fuzion commit f506d8f49fddd06e48c8f32c9ca68910d5d2f628)
- Phases: gameplay_forward, gameplay_deferred, gameplay_binary, materials, npr_twirl, lit_transfer, lit_states, perf_lights_1, perf_lights_4, perf_lights_16, identity_sun_forward, identity_sun_deferred, identity_point_forward, identity_point_deferred, identity_spot_forward, identity_spot_deferred, identity_points_forward, identity_points_deferred, identity_atlas_forward, identity_atlas_deferred; target krom; compile True; run True; headless True; world probes on
- Totals: **526 passed, 0 failed, 0 skipped, 70 expected failures (known stock defects), 10 informational**
- Failures on the Fuzion SDK: **0**; on the stock reference: 0 (XFAIL = the stock copy shows a documented defect that Fuzion fixes)

| Test | Result | Detail |
|---|---|---|
| `unit.ArmPackReader.test_mixed_arrays_and_errors` | PASS |  |
| `unit.ArmPackReader.test_typed_arrays_and_scalars` | PASS |  |
| `unit.C12Patch.test_patch_restores_the_frame_and_adds_lines_only` | PASS |  |
| `unit.C9Identity.test_block_only` | PASS |  |
| `unit.C9Identity.test_define_only_where_selected` | PASS |  |
| `unit.EnvmapMetadata.test_comment_only_difference_is_explained` | PASS |  |
| `unit.EnvmapMetadata.test_image_difference_is_not_explained` | PASS |  |
| `unit.EnvmapMetadata.test_volatile_stamp_fields_only` | PASS |  |
| `unit.ExportCheck.test_binary_references_get_the_arm_extension` | PASS |  |
| `unit.ExportCheck.test_complete_tree` | PASS |  |
| `unit.ExportCheck.test_missing_shader_data_and_world_shader` | PASS |  |
| `unit.ExtensionPackage.test_glsl_snippet_is_pinned` | PASS |  |
| `unit.ExtensionPackage.test_parse_twirl_emits_call_and_function` | PASS |  |
| `unit.ExtensionPackage.test_register_material_nodes` | PASS |  |
| `unit.GooSettings.test_goo_source_reads_r_mblur` | PASS |  |
| `unit.GooSettings.test_motion_blur_is_pinned_through_its_only_switch` | PASS |  |
| `unit.GooSettings.test_problems` | PASS |  |
| `unit.GpuInfo.test_engine_load_alone_is_labelled` | PASS |  |
| `unit.GpuInfo.test_hybrid_laptop_renders_on_the_memory_holder` | PASS |  |
| `unit.GpuInfo.test_luid_key_matches_counter_text` | PASS |  |
| `unit.GpuInfo.test_memory` | PASS |  |
| `unit.GpuInfo.test_nvidia_smi` | PASS |  |
| `unit.GpuInfo.test_summary` | PASS |  |
| `unit.GpuInfo.test_typeperf` | PASS |  |
| `unit.IronLoaderRules.test_rules` | PASS |  |
| `unit.KromExit.test_normal_and_runner_endings` | PASS |  |
| `unit.KromExit.test_read_json_tolerates_partial_files` | PASS |  |
| `unit.KromExit.test_windows_crash_codes` | PASS |  |
| `unit.KromLogs.test_asset_errors_lf_and_crlf` | PASS |  |
| `unit.KromLogs.test_first_error_line_skips_the_source_excerpt` | PASS |  |
| `unit.KromLogs.test_probe_lines_are_filtered_from_the_probe_log` | PASS |  |
| `unit.KromRunner.test_gpu_sample_after_the_game_ended` | PASS |  |
| `unit.KromRunner.test_gpu_sample_waits_for_the_timed_window` | PASS |  |
| `unit.KromRunner.test_iron_source_from_khamake_hxml` | PASS |  |
| `unit.KromRunner.test_probe_log_file_is_read` | PASS |  |
| `unit.KromRunner.test_startup_exception_is_collected_and_krom_stopped_early` | PASS |  |
| `unit.KromRunner.test_stdout_traces_on_linux` | PASS |  |
| `unit.LightModel.test_area_lights_are_not_approximated` | PASS |  |
| `unit.LightModel.test_closed_form_limits` | PASS |  |
| `unit.LightModel.test_closed_form_matches_numeric_integration` | PASS |  |
| `unit.LightModel.test_goo_table` | PASS |  |
| `unit.LightModel.test_node_sampling_equals_closed_form_at_nodes` | PASS |  |
| `unit.LightModel.test_point_light_falloff` | PASS |  |
| `unit.LightModel.test_shader_info_quirks` | PASS |  |
| `unit.LightModel.test_units_against_armory` | PASS |  |
| `unit.LightModel.test_visibility_terms` | PASS |  |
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
| `unit.ProbeStatesSource.test_states_and_perf_modes` | PASS |  |
| `unit.SceneTransformDiff.test_transform_only_and_real_differences` | PASS |  |
| `unit.SphereIntegralGLSL.test_glsl_matches_model` | PASS |  |
| `unit.TransferReference.test_known_srgb_values` | PASS |  |
| `unit.TransferReference.test_reference_passes_itself_and_gamma_22_fails` | PASS |  |
| `unit.TwirlMaths.test_amount_zero_is_identity` | PASS |  |
| `unit.TwirlMaths.test_centre_is_fixed_point` | PASS |  |
| `unit.TwirlMaths.test_rotation_form_equals_goo_polar_form` | PASS |  |
| `sdk.fuzion_built_from_these_patches` | PASS | 6 patches match sdk/patches |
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
| `export.fuzion.lit_transfer` | PASS |  |
| `export.fuzion.lit_transfer.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_states` | PASS |  |
| `export.fuzion.lit_states.references_complete` | PASS | 55 references, all present |
| `export.fuzion.perf_lights_1` | PASS |  |
| `export.fuzion.perf_lights_1.references_complete` | PASS | 74 references, all present |
| `export.fuzion.perf_lights_4` | PASS |  |
| `export.fuzion.perf_lights_4.references_complete` | PASS | 74 references, all present |
| `export.fuzion.perf_lights_16` | PASS |  |
| `export.fuzion.perf_lights_16.references_complete` | PASS | 74 references, all present |
| `export.fuzion.identity_sun_forward` | PASS |  |
| `export.fuzion.identity_sun_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_sun_deferred` | PASS |  |
| `export.fuzion.identity_sun_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_point_forward` | PASS |  |
| `export.fuzion.identity_point_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_point_deferred` | PASS |  |
| `export.fuzion.identity_point_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_spot_forward` | PASS |  |
| `export.fuzion.identity_spot_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_spot_deferred` | PASS |  |
| `export.fuzion.identity_spot_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_points_forward` | PASS |  |
| `export.fuzion.identity_points_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_points_deferred` | PASS |  |
| `export.fuzion.identity_points_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_atlas_forward` | PASS |  |
| `export.fuzion.identity_atlas_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_atlas_deferred` | PASS |  |
| `export.fuzion.identity_atlas_deferred.references_complete` | PASS | 50 references, all present |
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
| `export.stock.lit_transfer` | PASS |  |
| `export.stock.lit_transfer.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_states` | PASS |  |
| `export.stock.lit_states.references_complete` | PASS | 55 references, all present |
| `export.stock.perf_lights_1` | PASS |  |
| `export.stock.perf_lights_1.references_complete` | PASS | 74 references, all present |
| `export.stock.perf_lights_4` | PASS |  |
| `export.stock.perf_lights_4.references_complete` | PASS | 74 references, all present |
| `export.stock.perf_lights_16` | PASS |  |
| `export.stock.perf_lights_16.references_complete` | PASS | 74 references, all present |
| `export.stock.identity_sun_forward` | PASS |  |
| `export.stock.identity_sun_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_sun_deferred` | PASS |  |
| `export.stock.identity_sun_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_point_forward` | PASS |  |
| `export.stock.identity_point_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_point_deferred` | PASS |  |
| `export.stock.identity_point_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_spot_forward` | PASS |  |
| `export.stock.identity_spot_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_spot_deferred` | PASS |  |
| `export.stock.identity_spot_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_points_forward` | PASS |  |
| `export.stock.identity_points_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_points_deferred` | PASS |  |
| `export.stock.identity_points_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_atlas_forward` | PASS |  |
| `export.stock.identity_atlas_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_atlas_deferred` | PASS |  |
| `export.stock.identity_atlas_deferred.references_complete` | PASS | 50 references, all present |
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
| `regression.identical_output.gameplay_forward` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive … |
| `regression.identical_output.gameplay_deferred` | PASS | 95 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except… |
| `regression.identical_output.gameplay_binary` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except … |
| `regression.identical_output.materials` | PASS | 403 files compared; differences limited to files of newly supported nodes ['ShaderNodeTwirl']: ['build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeTwirl_mesh.frag.glsl']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.npr_twirl` | PASS | 61 files compared; differences limited to Twirl material and its mesh: ['build_fuzion_baseline/compiled/Assets/meshes/mesh_TwirlPlane.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.vert.glsl']; env maps identical except Blender's JPEG comment … |
| `regression.identical_output.lit_transfer` | PASS | 61 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compiled.inc: only #define _CToneStandard added (stock falls back to Off), compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_states` | PASS | 78 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_1` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_4` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_16` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_sun_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_sun_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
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
| `runtime.fuzion.gameplay_forward.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 237, 233, 255] mean [209.15, 211.2, 210.49, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_deferred.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [76, 108, 108, 255] max [216, 236, 233, 255] mean [209.25, 211.31, 210.6, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 237, 233, 255] mean [209.15, 211.2, 210.49, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.lit_transfer.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_transfer.game_started_probe_active` | PASS | 242 frames |
| `headless.fuzion.lit_transfer.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_transfer.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_transfer.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_transfer.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
| `runtime.fuzion.lit_transfer.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_transfer.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_transfer.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [107.22, 107.22, 107.22, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_transfer.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_states.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_states.game_started_probe_active` | PASS | 162 frames |
| `headless.fuzion.lit_states.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_states.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_states.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_states.the_render_path_draws_draw_calls_issued` | PASS | 6049 indexed draws in 162 frames |
| `headless.fuzion.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.fuzion.lit_states.state_authored` | PASS | captured |
| `headless.fuzion.lit_states.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_states.state_point_recoloured` | PASS | Point colour/strength set |
| `headless.fuzion.lit_states.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_states.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9 |
| `runtime.fuzion.lit_states.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_states.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_states.frame_captured` | PASS | 640x360, attempt 1, rgba min [62, 62, 62, 0] max [215, 213, 213, 255] mean [151.09, 155.31, 152.84, 185.32], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_states.state_authored` | PASS | captured |
| `runtime.fuzion.lit_states.state_point_moved` | PASS | Point moved; 65.8% of pixels changed |
| `runtime.fuzion.lit_states.state_point_recoloured` | PASS | Point colour/strength set; 65.2% of pixels changed |
| `runtime.fuzion.lit_states.state_sun_turned` | PASS | Sun moved; 71.6% of pixels changed |
| `runtime.fuzion.lit_states.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9; 7.2% of pixels changed |
| `runtime.fuzion.lit_states.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_lights_1.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_1.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_1.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_1.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_1.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_1.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_1.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_lights_1.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_lights_1.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_lights_1.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [116, 116, 116, 255] max [231, 231, 232, 255] mean [174.94, 174.94, 176.23, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6085 frames over 8.001 s at 1920x1080: mean 1.315 ms, p50 1.207, p95 2.294, p99 3.195, max 7.796 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 65.92% busy); nvidia-smi lists Krom; Krom CPU 73.6% of one core |
| `runtime.fuzion.perf_lights_1.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_lights_4.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_4.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_4.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_4.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_4.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_4.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_4.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_lights_4.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_lights_4.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_lights_4.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [132, 132, 132, 255] max [231, 231, 233, 255] mean [182.19, 182.19, 183.53, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2375 frames over 8.001 s at 1920x1080: mean 3.369 ms, p50 3.318, p95 3.703, p99 4.002, max 7.369 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 27.37% busy); nvidia-smi lists Krom; Krom CPU 110.7% of one core |
| `runtime.fuzion.perf_lights_4.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_lights_16.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_16.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_16.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_16.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_16.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_16.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_16.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_lights_16.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_lights_16.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_lights_16.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [119, 119, 119, 255] max [237, 237, 239, 255] mean [179.16, 179.16, 180.42, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2241 frames over 8.002 s at 1920x1080: mean 3.571 ms, p50 3.528, p95 3.912, p99 4.229, max 7.186 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.29% busy); nvidia-smi lists Krom; Krom CPU 110.7% of one core |
| `runtime.fuzion.perf_lights_16.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.stock.gameplay_forward.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseli… |
| `runtime.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom-cwd\stderr.txt / C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom.lo… |
| `runtime.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_… |
| `runtime.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-… |
| `runtime.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\g… |
| `runtime.stock.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\game… |
| `runtime.stock.gameplay_forward.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project… |
| `runtime.stock.gameplay_forward.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseli… |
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
| `runtime.stock.gameplay_deferred.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_basel… |
| `runtime.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom-cwd\stderr.txt / C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom.… |
| `runtime.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_… |
| `runtime.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-… |
| `runtime.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\g… |
| `runtime.stock.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\game… |
| `runtime.stock.gameplay_deferred.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\projec… |
| `runtime.stock.gameplay_deferred.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_basel… |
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
| `runtime.stock.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 116, 116, 255] max [216, 236, 233, 255] mean [209.18, 211.32, 210.59, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.gameplay_binary.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.stock.npr_twirl.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.npr_twirl.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `runtime.stock.npr_twirl.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debu… |
| `runtime.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom-cwd\stderr.txt / C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom.log) |
| `runtime.stock.npr_twirl.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_… |
| `runtime.stock.npr_twirl.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-m0-retest\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debu… |
| `runtime.stock.lit_transfer.khamake_compile_krom` | PASS |  |
| `headless.stock.lit_transfer.game_started_probe_active` | PASS | 242 frames |
| `headless.stock.lit_transfer.no_script_exceptions` | PASS |  |
| `headless.stock.lit_transfer.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.lit_transfer.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.lit_transfer.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
| `runtime.stock.lit_transfer.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.lit_transfer.no_script_exceptions` | PASS |  |
| `runtime.stock.lit_transfer.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [66.88, 66.88, 66.88, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.lit_transfer.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.lit_states.khamake_compile_krom` | PASS |  |
| `headless.stock.lit_states.game_started_probe_active` | PASS | 162 frames |
| `headless.stock.lit_states.no_script_exceptions` | PASS |  |
| `headless.stock.lit_states.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.lit_states.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.lit_states.the_render_path_draws_draw_calls_issued` | PASS | 6049 indexed draws in 162 frames |
| `headless.stock.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.stock.lit_states.state_authored` | PASS | captured |
| `headless.stock.lit_states.state_point_moved` | PASS | Point moved |
| `headless.stock.lit_states.state_point_recoloured` | PASS | Point colour/strength set |
| `headless.stock.lit_states.state_sun_turned` | PASS | Sun moved |
| `headless.stock.lit_states.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9 |
| `runtime.stock.lit_states.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.lit_states.no_script_exceptions` | PASS |  |
| `runtime.stock.lit_states.frame_captured` | PASS | 640x360, attempt 1, rgba min [62, 62, 62, 0] max [215, 213, 213, 255] mean [151.07, 155.27, 152.8, 185.26], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.stock.lit_states.state_authored` | PASS | captured |
| `runtime.stock.lit_states.state_point_moved` | PASS | Point moved; 65.7% of pixels changed |
| `runtime.stock.lit_states.state_point_recoloured` | PASS | Point colour/strength set; 65.3% of pixels changed |
| `runtime.stock.lit_states.state_sun_turned` | PASS | Sun moved; 71.6% of pixels changed |
| `runtime.stock.lit_states.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9; 7.2% of pixels changed |
| `runtime.stock.lit_states.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.perf_lights_1.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_1.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_1.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_1.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_1.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_1.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_1.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.perf_lights_1.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.perf_lights_1.no_script_exceptions` | PASS |  |
| `runtime.stock.perf_lights_1.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [116, 116, 116, 255] max [231, 231, 232, 255] mean [174.94, 174.94, 176.23, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6038 frames over 8.001 s at 1920x1080: mean 1.325 ms, p50 1.208, p95 2.382, p99 3.219, max 7.273 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 65.99% busy); nvidia-smi lists Krom; Krom CPU 72.8% of one core |
| `runtime.stock.perf_lights_1.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.perf_lights_4.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_4.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_4.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_4.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_4.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_4.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_4.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.perf_lights_4.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.perf_lights_4.no_script_exceptions` | PASS |  |
| `runtime.stock.perf_lights_4.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [132, 132, 132, 255] max [231, 231, 233, 255] mean [182.19, 182.19, 183.53, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2355 frames over 8.001 s at 1920x1080: mean 3.397 ms, p50 3.357, p95 3.719, p99 3.937, max 8.161 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 26.99% busy); nvidia-smi lists Krom; Krom CPU 108.7% of one core |
| `runtime.stock.perf_lights_4.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.perf_lights_16.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_16.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_16.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_16.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_16.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_16.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_16.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.perf_lights_16.krom_run_game_started_probe_active` | PASS |  |
| `runtime.stock.perf_lights_16.no_script_exceptions` | PASS |  |
| `runtime.stock.perf_lights_16.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [119, 119, 119, 255] max [237, 237, 239, 255] mean [179.16, 179.16, 180.42, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2237 frames over 8 s at 1920x1080: mean 3.576 ms, p50 3.524, p95 3.941, p99 4.228, max 11.383 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.75% busy); nvidia-smi lists Krom; Krom CPU 111.0% of one core |
| `runtime.stock.perf_lights_16.krom_quit_by_itself_exit_code_0` | PASS |  |
| `perf.gameplay_forward` | INFO | fuzion: 156 frames, mean 17.38 ms, p95 20.47 ms, max 48.26 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_deferred` | INFO | fuzion: 161 frames, mean 16.84 ms, p95 19.96 ms, max 44.82 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_binary` | INFO | fuzion: 161 frames, mean 16.86 ms, p95 19.64 ms, max 48.24 ms (1920x1080); stock: 161 frames, mean 16.86 ms, p95 19.72 ms, max 50.02 ms (1920x1080) - vsync-limited, informational |
| `perf.npr_twirl` | INFO | fuzion: 211 frames, mean 16.65 ms, p95 18.62 ms, max 24.47 ms (512x512) - vsync-limited, informational |
| `perf.lit_transfer` | INFO | fuzion: 211 frames, mean 16.65 ms, p95 18.79 ms, max 22.15 ms (512x512); stock: 211 frames, mean 16.65 ms, p95 18.61 ms, max 20.88 ms (512x512) - vsync-limited, informational |
| `perf.lit_states` | INFO | fuzion: 55 frames, mean 16.59 ms, p95 19.15 ms, max 19.82 ms (640x360); stock: 55 frames, mean 16.63 ms, p95 19.05 ms, max 20.52 ms (640x360) - vsync-limited, informational |
| `perf.perf_lights_1` | INFO | fuzion: mean 1.315 ms, p50 1.207, p95 2.294, p99 3.195, max 7.796 ms over 6085 frames (1920x1080); stock: mean 1.325 ms, p50 1.208, p95 2.382, p99 3.219, max 7.273 ms over 6038 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 65.92% busy); nvidia-smi lists Krom; Krom CPU 73.6% of one cor… |
| `perf.perf_lights_4` | INFO | fuzion: mean 3.369 ms, p50 3.318, p95 3.703, p99 4.002, max 7.369 ms over 2375 frames (1920x1080); stock: mean 3.397 ms, p50 3.357, p95 3.719, p99 3.937, max 8.161 ms over 2355 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 27.37% busy); nvidia-smi lists Krom; Krom CPU 110.7% of one co… |
| `perf.perf_lights_16` | INFO | fuzion: mean 3.571 ms, p50 3.528, p95 3.912, p99 4.229, max 7.186 ms over 2241 frames (1920x1080); stock: mean 3.576 ms, p50 3.524, p95 3.941, p99 4.228, max 11.383 ms over 2237 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.29% busy); nvidia-smi lists Krom; Krom CPU 110.7% of one c… |
| `runtime.gpu` | INFO | Krom did not render on the same adapter in every sampled run: Intel(R) Graphics (by engine load only): 3 runs (stock/gameplay_deferred, stock/gameplay_forward, stock/npr_twirl); NVIDIA GeForce RTX 5070 Laptop GPU: 6 runs (fuzion/perf_lights_1, fuzion/perf_lights_16, fuzion/perf_lights_4, stock/perf_lights_1, stock/perf_lights_16, stock/perf_lights_4); not sampled (Krom ended first): 9 runs (fuzio… |
| `sdk.iron_source_compiled.fuzion` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\FuzionSDK-m0\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_states', 'lit_transfer', 'npr_twirl', 'perf_lights_1', 'perf_lights_16', 'perf_lights_4'] |
| `c10.krom_js_has_fix.fuzion` | PASS | Data.parseJsonSceneRaw compiled into krom.js of ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_states', 'lit_transfer', 'npr_twirl', 'perf_lights_1', 'perf_lights_16', 'perf_lights_4'] |
| `c10.fixed.gameplay_forward` | PASS | JSON scene data loaded; game started |
| `c10.fixed.gameplay_deferred` | PASS | JSON scene data loaded; game started |
| `c10.fixed.npr_twirl` | PASS | JSON scene data loaded; game started |
| `sdk.iron_source_compiled.stock` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\TestResults\stock-sdk\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_states', 'lit_transfer', 'npr_twirl', 'perf_lights_1', 'perf_lights_16', 'perf_lights_4'] |
| `c10.krom_js_has_fix.stock` | PASS | stock krom.js has no C10 loader |
| `c10.reproduced_on_stock.gameplay_forward` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.reproduced_on_stock.gameplay_deferred` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.reproduced_on_stock.npr_twirl` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.loader.rules_match_sceneformat` | PASS | patch converts exactly the 29 typed-array fields of SceneFormat.hx (unreferenced: ['TAnimationTransform.values']) |
| `c10.loader.irradiance.sh27_json` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh28_json_padded` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_json_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-m0-retest/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_json_truncated_irradiance.json" has 26 values, expected 27 |
| `c10.loader.irradiance.sh_json_non_number` | PASS | Scene data (JSON): "irradiance" holds a non-numeric value (x) |
| `c10.loader.irradiance.sh_json_missing` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-m0-retest/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh_json_missing_irradiance.json" has 0 values, expected 27 |
| `c10.loader.irradiance.sh27_armpack` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_armpack_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-m0-retest/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_armpack_truncated_irradiance.arm" has 26 values, expected 27 |
| `c10.loader.fuzion.scenes.gameplay_forward` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_deferred` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_binary` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.npr_twirl` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_transfer` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_states` | PASS | 13 exported files through Data.getSceneRaw: 53 typed-array fields hold the file's values, 13 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_1` | PASS | 32 exported files through Data.getSceneRaw: 165 typed-array fields hold the file's values, 29 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_4` | PASS | 32 exported files through Data.getSceneRaw: 171 typed-array fields hold the file's values, 32 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_16` | PASS | 32 exported files through Data.getSceneRaw: 195 typed-array fields hold the file's values, 44 object transforms load |
| `c10.reproduced_on_stock.loader` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.loader.stock_armpack_irradiance` | PASS | stock Iron reads ArmPack irradiance correctly (the binary path the fix leaves unchanged) |
| `c10.loader.stock.scenes.gameplay_forward` | XFAIL | known stock defect C10: 13/21 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_deferred` | XFAIL | known stock defect C10: 13/21 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_binary` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.npr_twirl` | XFAIL | known stock defect C10: 3/6 files fail, e.g. NPRTwirl.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+5 more); env_World_i |
| `c10.loader.stock.scenes.lit_transfer` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.stock.scenes.lit_states` | PASS | 13 exported files through Data.getSceneRaw: 53 typed-array fields hold the file's values, 13 object transforms load |
| `c10.loader.stock.scenes.perf_lights_1` | PASS | 32 exported files through Data.getSceneRaw: 165 typed-array fields hold the file's values, 29 object transforms load |
| `c10.loader.stock.scenes.perf_lights_4` | PASS | 32 exported files through Data.getSceneRaw: 171 typed-array fields hold the file's values, 32 object transforms load |
| `c10.loader.stock.scenes.perf_lights_16` | PASS | 32 exported files through Data.getSceneRaw: 195 typed-array fields hold the file's values, 44 object transforms load |
| `parity.twirl.glsl_fuzion_vs_analytic` | PASS | Armory-generated vert+frag on Intel(R) Graphics: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.sensitivity_stock_differs` | PASS | differs as expected: identical pixels 50.0%, mean dE_OK 50.0, over-threshold 50.0%, SSIM 0.23019 |
| `parity.twirl.glsl_goo_nodes_vs_fuzion` | PASS | Goo Engine's node_twirl/node_tex_checker vs Fuzion, same GPU: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.glsl_goo_nodes_vs_analytic` | PASS | identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.krom_vs_analytic` | PASS | Krom runtime capture: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.goo_render_vs_analytic` | PASS | Goo Engine render: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.krom_vs_goo_render` | PASS | identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.transfer.fuzion_tonemap_standard` | PASS | lit_transfer exported with tonemap Standard (sRGB) |
| `parity.transfer.krom_vs_standard` | PASS | Krom capture: max error 1.0 steps (tolerance 1) at top column 23 (linear 0.74194); 0 of 64 patches over |
| `parity.transfer.sensitivity_stock_differs` | PASS | differs as expected: stock Krom capture (tonemap Off): max error 73.0 steps (tolerance 1) at top column 6 (linear 0.19355); 61 of 64 patches over |
| `parity.transfer.goo_render_vs_standard` | PASS | Goo Engine render: max error 0.0 steps (tolerance 1) at top column 0 (linear 0.00000); 0 of 64 patches over |
| `parity.transfer.krom_vs_goo_render` | PASS | every patch within 1.0 steps of the Goo Engine render |
| `parity.states.goo_renders` | PASS | 5 states rendered by Goo Engine (authored, point_moved, point_recoloured, sun_turned, pose_held frame 10); references for M1, not compared in M0 |
| `parity.goo_settings.states` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.transfer` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.twirl` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `sdk.fuzion_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.stock_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.original_unchanged` | PASS | 14180 files: paths, sizes and mtimes unchanged |
