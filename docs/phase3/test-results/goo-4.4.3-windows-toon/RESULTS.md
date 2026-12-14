# Fuzion regression results - goo-4.4.3-Goo-Engine

- Date (UTC): 2026-12-14T20:07:25+00:00
- Blender build: 4.4.3 Goo Engine (Goo Engine)
- Stock SDK copy: C:\Fuzion\TestResults\stock-sdk
- Test code: Fuzion checkout c310395dda62613ad4fb3592e21f2f6ddf3e3fd9
- Fuzion SDK: C:\Fuzion\FuzionSDK-toon-0015 (built from Fuzion commit c310395dda62613ad4fb3592e21f2f6ddf3e3fd9)
- Phases: gameplay_forward, gameplay_deferred, gameplay_binary, materials, npr_twirl, lit_transfer, lit_states, perf_lights_1, perf_lights_4, perf_lights_16, perf_cull_off, perf_cull_on, perf_cull_stockshadow, identity_sun_forward, identity_sun_deferred, identity_point_forward, identity_point_deferred, identity_spot_forward, identity_spot_deferred, identity_points_forward, identity_points_deferred, identity_atlas_forward, identity_atlas_deferred, identity_many_forward, identity_many_deferred, identity_ortho_forward, identity_ortho_deferred, identity_toon_forward, identity_toon_deferred, lit_s2r_sun_forward, lit_s2r_sun_deferred, lit_s2r_point_forward, lit_s2r_point_deferred, lit_s2r_spot_forward, lit_s2r_spot_deferred, lit_s2r_lights_forward, lit_s2r_lights_deferred, lit_s2r_shadows_forward, lit_s2r_atlas_deferred, lit_s2r_shadowspot_forward, lit_s2r_shadowpoint_deferred, lit_s2r_rig_forward, lit_s2r_mix_forward, lit_s2r_mix_deferred, lit_s2r_principled_forward, lit_s2r_many_forward, lit_s2r_many_deferred, lit_s2r_cull_forward, lit_s2r_cull_deferred, lit_s2r_orthoclip_forward, lit_s2r_orthoclip_deferred, lit_s2r_orthoshift_forward, lit_s2r_orthoshift_deferred, lit_s2r_orthoshiftonly_forward, lit_s2r_orthoshiftonly_deferred, lit_s2r_orthooff_forward, lit_s2r_orthooff_deferred, lit_s2r_orthoshadow_forward, lit_s2r_orthoshadow_deferred, lit_s2r_orthoshadowoff_forward, lit_s2r_orthoshadowoff_deferred, lit_s2r_orthoworld_forward, lit_s2r_orthoworld_deferred, lit_s2r_toon_forward, lit_s2r_toon_deferred; target krom; compile True; run True; headless True; world probes on
- Totals: **2266 passed, 0 failed, 1 skipped, 89 expected failures (known stock defects), 61 informational**
- Failures on the Fuzion SDK: **0**; on the stock reference: 0 (XFAIL = the stock copy shows a documented defect that Fuzion fixes)

| Test | Result | Detail |
|---|---|---|
| `unit.ArmPackReader.test_mixed_arrays_and_errors` | PASS |  |
| `unit.ArmPackReader.test_typed_arrays_and_scalars` | PASS |  |
| `unit.C12Patch.test_patch_restores_the_frame_and_adds_lines_only` | PASS |  |
| `unit.C18Blender.test_against_blender` | PASS |  |
| `unit.C18Hook.test_default_off` | PASS |  |
| `unit.C18Hook.test_goo_free_project_is_stock_and_says_so_once` | PASS |  |
| `unit.C18Hook.test_goo_node_project_is_corrected_and_logged` | PASS |  |
| `unit.C18Maths.test_corrected_values_are_blenders` | PASS |  |
| `unit.C18Maths.test_each_setting_alone` | PASS |  |
| `unit.C18Maths.test_notes_name_the_settings` | PASS |  |
| `unit.C18Maths.test_settings_read_from_the_project_world` | PASS |  |
| `unit.C18Maths.test_stock_values_are_the_documented_defect` | PASS |  |
| `unit.C20SkyDome.test_check_c20_confirms_the_documented_behaviour` | PASS |  |
| `unit.C20SkyDome.test_check_c20_fails_when_the_behaviour_changes` | PASS |  |
| `unit.C20SkyDome.test_coverage_scenes_use_the_clear_background` | PASS |  |
| `unit.C20SkyDome.test_dome_mesh_is_a_unit_sphere` | PASS |  |
| `unit.C20SkyDome.test_export_only_phases_need_no_runtime_records` | PASS |  |
| `unit.C20SkyDome.test_prediction_matches_the_windows_captures` | PASS |  |
| `unit.C9Identity.test_block_only` | PASS |  |
| `unit.C9Identity.test_d13_light_limits_only_in_lit_projects` | PASS |  |
| `unit.C9Identity.test_define_only_where_selected` | PASS |  |
| `unit.CubeShadowScaleGLSL.test_glsl_matches_goo_model` | PASS |  |
| `unit.CullReference.test_bowl_inside_seen_only_with_backface_culling_off` | PASS |  |
| `unit.CullReference.test_d15_override_allowed_only_where_stock_has_none` | PASS |  |
| `unit.CullReference.test_emulator_cull_mode_and_world_unpack` | PASS |  |
| `unit.CullReference.test_exclusion_counts_nowhere_and_hides_nothing_else` | PASS |  |
| `unit.CullReference.test_open_bowl_shadows_from_both_sides` | PASS |  |
| `unit.CullReference.test_perf_cull_cost` | PASS |  |
| `unit.CullReference.test_stock_object_is_excluded_and_casts_shadow` | PASS |  |
| `unit.EnvmapCmftJitter.test_coding_and_size_changes_are_rejected` | PASS |  |
| `unit.EnvmapCmftJitter.test_documented_blind_spot` | PASS |  |
| `unit.EnvmapCmftJitter.test_generator_identity` | PASS |  |
| `unit.EnvmapCmftJitter.test_identity_check_end_to_end` | PASS |  |
| `unit.EnvmapCmftJitter.test_meaningful_changes_are_rejected` | PASS |  |
| `unit.EnvmapCmftJitter.test_preconditions` | PASS |  |
| `unit.EnvmapCmftJitter.test_real_windows_jitter_is_accepted` | PASS |  |
| `unit.EnvmapCmftJitter.test_synthetic_face_jitter_is_accepted` | PASS |  |
| `unit.EnvmapMetadata.test_comment_only_difference_is_explained` | PASS |  |
| `unit.EnvmapMetadata.test_image_difference_is_not_explained` | PASS |  |
| `unit.EnvmapMetadata.test_volatile_stamp_fields_only` | PASS |  |
| `unit.EnvmapRepeat.test_finds_exports_reproduced_by_a_run` | PASS |  |
| `unit.EnvmapRepeat.test_log_and_plan` | PASS |  |
| `unit.EnvmapRepeat.test_reports_where_the_variation_starts` | PASS |  |
| `unit.ExportCheck.test_binary_references_get_the_arm_extension` | PASS |  |
| `unit.ExportCheck.test_complete_tree` | PASS |  |
| `unit.ExportCheck.test_missing_shader_data_and_world_shader` | PASS |  |
| `unit.ExtensionPackage.test_glsl_snippet_is_pinned` | PASS |  |
| `unit.ExtensionPackage.test_parse_twirl_emits_call_and_function` | PASS |  |
| `unit.ExtensionPackage.test_register_conditional_nodes_with_patch_0015` | PASS |  |
| `unit.ExtensionPackage.test_register_hooks` | PASS |  |
| `unit.ExtensionPackage.test_register_material_nodes` | PASS |  |
| `unit.ForwardLighting.test_d15_back_faces_follow_the_sdk` | PASS |  |
| `unit.ForwardLighting.test_flat_skinned_material_uses_deformed_face_normals` | PASS |  |
| `unit.ForwardLighting.test_two_sided_normal_flipped_before_the_graph` | PASS |  |
| `unit.ForwardLighting.test_view_vector_per_fragment` | PASS |  |
| `unit.GlslChecks.test_stock_eye_dir_order_is_found` | PASS |  |
| `unit.GooSettings.test_goo_source_reads_r_mblur` | PASS |  |
| `unit.GooSettings.test_motion_blur_is_pinned_through_its_only_switch` | PASS |  |
| `unit.GooSettings.test_problems` | PASS |  |
| `unit.GooShadowModelCheck.test_zone_covers_the_sun_shadow_only` | PASS |  |
| `unit.GpuInfo.test_hybrid_laptop_renders_on_the_memory_holder` | PASS |  |
| `unit.GpuInfo.test_inconclusive_memory_names_no_adapter` | PASS |  |
| `unit.GpuInfo.test_luid_key_matches_counter_text` | PASS |  |
| `unit.GpuInfo.test_memory` | PASS |  |
| `unit.GpuInfo.test_nvidia_smi` | PASS |  |
| `unit.GpuInfo.test_runtime_gpu_groups` | PASS |  |
| `unit.GpuInfo.test_summary` | PASS |  |
| `unit.GpuInfo.test_typeperf` | PASS |  |
| `unit.IronLoaderRules.test_rules` | PASS |  |
| `unit.JpegBaseline.test_kraffiti_file_header` | PASS |  |
| `unit.JpegBaseline.test_rejects_progressive` | PASS |  |
| `unit.JpegBaseline.test_round_trip_444_and_420` | PASS |  |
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
| `unit.LightLibrary.test_ambient` | PASS |  |
| `unit.LightLibrary.test_clustered_shadow_slots` | PASS |  |
| `unit.LightLibrary.test_goo_bias_single_point_and_spot` | PASS |  |
| `unit.LightLibrary.test_goo_bias_sun` | PASS |  |
| `unit.LightLibrary.test_modes` | PASS |  |
| `unit.LightLibrary.test_no_shadow_code_without_shadows` | PASS |  |
| `unit.LightLibrary.test_shadow_layouts` | PASS |  |
| `unit.LightModel.test_area_lights_are_not_approximated` | PASS |  |
| `unit.LightModel.test_closed_form_limits` | PASS |  |
| `unit.LightModel.test_closed_form_matches_numeric_integration` | PASS |  |
| `unit.LightModel.test_goo_table` | PASS |  |
| `unit.LightModel.test_node_sampling_equals_closed_form_at_nodes` | PASS |  |
| `unit.LightModel.test_point_light_falloff` | PASS |  |
| `unit.LightModel.test_shader_info_quirks` | PASS |  |
| `unit.LightModel.test_units_against_armory` | PASS |  |
| `unit.LightModel.test_visibility_terms` | PASS |  |
| `unit.LightUniformCheck.test_c14_signature_fails` | PASS |  |
| `unit.LightUniformCheck.test_recolour_and_single_light_mode` | PASS |  |
| `unit.LightValues.test_light_cap_and_warnings` | PASS |  |
| `unit.LightValues.test_point` | PASS |  |
| `unit.LightValues.test_shadow_values` | PASS |  |
| `unit.LightValues.test_shadow_warnings` | PASS |  |
| `unit.LightValues.test_sun_spot_factors_and_cutoff` | PASS |  |
| `unit.LitNodeDetection.test_not_lit` | PASS |  |
| `unit.LitNodeDetection.test_shader_to_rgb_reaching_the_output` | PASS |  |
| `unit.LitNodeHooks.test_cull_modes_follow_backface_culling` | PASS |  |
| `unit.LitNodeHooks.test_goo_free_project_unchanged` | PASS |  |
| `unit.LitNodeHooks.test_lit_project_gets_goo_values` | PASS |  |
| `unit.LitNodeHooks.test_max_lights_only_for_lit_projects` | PASS |  |
| `unit.LitSceneIdentity.test_fuzion_fields_explained` | PASS |  |
| `unit.LitSceneIdentity.test_other_differences_are_not` | PASS |  |
| `unit.NodeScripts.test_headless_models_direct3d11_row_padding` | PASS |  |
| `unit.NodeScripts.test_headless_runner_with_a_fake_game` | PASS |  |
| `unit.NodeScripts.test_headless_stops_at_a_buffer_overrun` | PASS |  |
| `unit.NodeScripts.test_no_syntax_newer_than_node_8` | PASS |  |
| `unit.ParityTools.test_analytic_reference` | PASS |  |
| `unit.ParityTools.test_metrics` | PASS |  |
| `unit.ParityTools.test_png_and_ppm_round_trip` | PASS |  |
| `unit.ParityTools.test_png_decoder_handles_all_filters` | PASS |  |
| `unit.Patch0015.test_condition_signature` | PASS |  |
| `unit.Patch0015.test_condition_signature_in_node_groups` | PASS |  |
| `unit.Patch0015.test_declining_condition_is_the_stock_path` | PASS |  |
| `unit.Patch0015.test_holding_condition` | PASS |  |
| `unit.Patch0015.test_patch_files_and_removed_lines` | PASS |  |
| `unit.Patch0015.test_unconditional_registration_is_unchanged` | PASS |  |
| `unit.Patch0015.test_unknown_and_stock_types` | PASS |  |
| `unit.PatchSeries.test_c10_field_table_kinds` | PASS |  |
| `unit.PatchSeries.test_c10_patch_keeps_armpack_and_converts_json` | PASS |  |
| `unit.PatchSeries.test_c14_patch_adds_an_orthographic_branch_only` | PASS |  |
| `unit.PatchSeries.test_hook_calls_the_package_entry_point` | PASS |  |
| `unit.PatchSeries.test_patches_touch_only_pinned_files` | PASS |  |
| `unit.PhaseLists.test_lit_coverage_materials` | PASS |  |
| `unit.PhaseLists.test_lit_node_types_match_the_extension` | PASS |  |
| `unit.PhaseLists.test_s2r_phases_match_the_harness` | PASS |  |
| `unit.ProbeSource.test_no_render_target_read_through_getpixels` | PASS |  |
| `unit.ProbeSource.test_progress_and_final_result_files` | PASS |  |
| `unit.ProbeStatesSource.test_states_and_perf_modes` | PASS |  |
| `unit.SceneTransformDiff.test_transform_only_and_real_differences` | PASS |  |
| `unit.ShaderText.test_context_data_and_missing_files` | PASS |  |
| `unit.ShaderText.test_identity_check_explains_only_shared_names` | PASS |  |
| `unit.ShaderText.test_reused_vertex_shader_is_compared_by_text` | PASS |  |
| `unit.ShaderText.test_shared_shader_names` | PASS |  |
| `unit.ShaderText.test_strip_clamps` | PASS |  |
| `unit.ShaderText.test_toon_twin_matches_after_the_clamp` | PASS |  |
| `unit.ShaderToRGBParser.test_alpha_unlit_contexts_and_no_input` | PASS |  |
| `unit.ShaderToRGBParser.test_lit_colour_and_state_restored` | PASS |  |
| `unit.ShaderToRGBReference.test_mix_is_weighted_diffuse_plus_emission` | PASS |  |
| `unit.ShaderToRGBReference.test_principled_has_no_exact_reference` | PASS |  |
| `unit.ShadowBiasConvention.test_bias_read_from_krom_js` | PASS |  |
| `unit.ShadowBiasConvention.test_compiled_bias_reads_the_build` | PASS |  |
| `unit.ShadowBiasConvention.test_gpu_samples_both_conventions` | PASS |  |
| `unit.ShadowBiasConvention.test_light_matrices_recovered_with_the_compiled_bias` | PASS |  |
| `unit.ShadowBiasConvention.test_results_name_the_bias` | PASS |  |
| `unit.ShadowBiasConvention.test_rows_follow_the_bias` | PASS |  |
| `unit.ShadowBiasConvention.test_windows_m2_matrices_carry_the_direct3d_bias` | PASS |  |
| `unit.ShadowReference.test_band_follows_the_shadow_boundary` | PASS |  |
| `unit.ShadowReference.test_band_pass_marks` | PASS |  |
| `unit.ShadowReference.test_cube_offset_uses_the_lights_axes_and_clip_start` | PASS |  |
| `unit.ShadowReference.test_kinds` | PASS |  |
| `unit.ShadowReference.test_sun_offset_is_the_scaled_bias` | PASS |  |
| `unit.ShadowReference.test_visibility_under_and_beside_the_sphere` | PASS |  |
| `unit.SphereIntegralGLSL.test_glsl_matches_model` | PASS |  |
| `unit.ToonBsdf.test_applies_only_in_goo_node_projects` | PASS |  |
| `unit.ToonBsdf.test_parse_writes_armorys_diffuse_surface` | PASS |  |
| `unit.ToonBsdf.test_toon_is_not_a_goo_node` | PASS |  |
| `unit.TransferReference.test_known_srgb_values` | PASS |  |
| `unit.TransferReference.test_reference_passes_itself_and_gamma_22_fails` | PASS |  |
| `unit.TwirlMaths.test_amount_zero_is_identity` | PASS |  |
| `unit.TwirlMaths.test_centre_is_fixed_point` | PASS |  |
| `unit.TwirlMaths.test_rotation_form_equals_goo_polar_form` | PASS |  |
| `sdk.fuzion_built_from_these_patches` | PASS | 15 patches match sdk/patches |
| `sdk.fuzion_extension_current` | PASS | armory/blender/fuzion_armory matches engine/fuzion_armory |
| `sdk.fuzion_runtime_sources_current` | PASS | armory/Sources/fuzion matches engine/Sources/fuzion |
| `sdk.c18_hook_only_for_scene_ortho_cameras` | PASS | export_camera calls the hook once, after extract_ortho in its orthographic branch; the perspective branch and create_default_camera (the viewport camera) do not |
| `sdk.previous_fuzion_intact_before_run` | PASS | git status clean; toolchain files present |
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
| `export.fuzion.perf_cull_off` | PASS |  |
| `export.fuzion.perf_cull_off.references_complete` | PASS | 90 references, all present |
| `export.fuzion.perf_cull_on` | PASS |  |
| `export.fuzion.perf_cull_on.references_complete` | PASS | 90 references, all present |
| `export.fuzion.perf_cull_stockshadow` | PASS |  |
| `export.fuzion.perf_cull_stockshadow.references_complete` | PASS | 90 references, all present |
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
| `export.fuzion.identity_many_forward` | PASS |  |
| `export.fuzion.identity_many_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_many_deferred` | PASS |  |
| `export.fuzion.identity_many_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_ortho_forward` | PASS |  |
| `export.fuzion.identity_ortho_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_ortho_deferred` | PASS |  |
| `export.fuzion.identity_ortho_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_toon_forward` | PASS |  |
| `export.fuzion.identity_toon_forward.references_complete` | PASS | 58 references, all present |
| `export.fuzion.identity_toon_deferred` | PASS |  |
| `export.fuzion.identity_toon_deferred.references_complete` | PASS | 62 references, all present |
| `export.fuzion.lit_s2r_sun_forward` | PASS |  |
| `export.fuzion.lit_s2r_sun_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_sun_deferred` | PASS |  |
| `export.fuzion.lit_s2r_sun_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_point_forward` | PASS |  |
| `export.fuzion.lit_s2r_point_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_point_deferred` | PASS |  |
| `export.fuzion.lit_s2r_point_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_spot_forward` | PASS |  |
| `export.fuzion.lit_s2r_spot_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_spot_deferred` | PASS |  |
| `export.fuzion.lit_s2r_spot_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_lights_forward` | PASS |  |
| `export.fuzion.lit_s2r_lights_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_lights_deferred` | PASS |  |
| `export.fuzion.lit_s2r_lights_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_shadows_forward` | PASS |  |
| `export.fuzion.lit_s2r_shadows_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_atlas_deferred` | PASS |  |
| `export.fuzion.lit_s2r_atlas_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_shadowspot_forward` | PASS |  |
| `export.fuzion.lit_s2r_shadowspot_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.fuzion.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_rig_forward` | PASS |  |
| `export.fuzion.lit_s2r_rig_forward.references_complete` | PASS | 29 references, all present |
| `export.fuzion.lit_s2r_mix_forward` | PASS |  |
| `export.fuzion.lit_s2r_mix_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_mix_deferred` | PASS |  |
| `export.fuzion.lit_s2r_mix_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_principled_forward` | PASS |  |
| `export.fuzion.lit_s2r_principled_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_many_forward` | PASS |  |
| `export.fuzion.lit_s2r_many_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_many_deferred` | PASS |  |
| `export.fuzion.lit_s2r_many_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_cull_forward` | PASS |  |
| `export.fuzion.lit_s2r_cull_forward.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_cull_deferred` | PASS |  |
| `export.fuzion.lit_s2r_cull_deferred.references_complete` | PASS | 58 references, all present |
| `export.fuzion.lit_s2r_orthoclip_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoclip_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoclip_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshift_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshift_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthooff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthooff_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthooff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthooff_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadow_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoworld_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworld_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworld_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_toon_forward` | PASS |  |
| `export.fuzion.lit_s2r_toon_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_toon_deferred` | PASS |  |
| `export.fuzion.lit_s2r_toon_deferred.references_complete` | PASS | 38 references, all present |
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
| `export.stock.perf_cull_off` | PASS |  |
| `export.stock.perf_cull_off.references_complete` | PASS | 90 references, all present |
| `export.stock.perf_cull_on` | PASS |  |
| `export.stock.perf_cull_on.references_complete` | PASS | 90 references, all present |
| `export.stock.perf_cull_stockshadow` | PASS |  |
| `export.stock.perf_cull_stockshadow.references_complete` | PASS | 90 references, all present |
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
| `export.stock.identity_many_forward` | PASS |  |
| `export.stock.identity_many_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_many_deferred` | PASS |  |
| `export.stock.identity_many_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_ortho_forward` | PASS |  |
| `export.stock.identity_ortho_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_ortho_deferred` | PASS |  |
| `export.stock.identity_ortho_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_toon_forward` | PASS |  |
| `export.stock.identity_toon_forward.references_complete` | PASS | 58 references, all present |
| `export.stock.identity_toon_deferred` | PASS |  |
| `export.stock.identity_toon_deferred.references_complete` | PASS | 62 references, all present |
| `export.stock.lit_s2r_sun_forward` | PASS |  |
| `export.stock.lit_s2r_sun_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_sun_deferred` | PASS |  |
| `export.stock.lit_s2r_sun_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_point_forward` | PASS |  |
| `export.stock.lit_s2r_point_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_point_deferred` | PASS |  |
| `export.stock.lit_s2r_point_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_spot_forward` | PASS |  |
| `export.stock.lit_s2r_spot_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_spot_deferred` | PASS |  |
| `export.stock.lit_s2r_spot_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_lights_forward` | PASS |  |
| `export.stock.lit_s2r_lights_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_lights_deferred` | PASS |  |
| `export.stock.lit_s2r_lights_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_shadows_forward` | PASS |  |
| `export.stock.lit_s2r_shadows_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_atlas_deferred` | PASS |  |
| `export.stock.lit_s2r_atlas_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_shadowspot_forward` | PASS |  |
| `export.stock.lit_s2r_shadowspot_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.stock.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_rig_forward` | PASS |  |
| `export.stock.lit_s2r_rig_forward.references_complete` | PASS | 29 references, all present |
| `export.stock.lit_s2r_mix_forward` | PASS |  |
| `export.stock.lit_s2r_mix_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_mix_deferred` | PASS |  |
| `export.stock.lit_s2r_mix_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_principled_forward` | PASS |  |
| `export.stock.lit_s2r_principled_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_many_forward` | PASS |  |
| `export.stock.lit_s2r_many_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_many_deferred` | PASS |  |
| `export.stock.lit_s2r_many_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_cull_forward` | PASS |  |
| `export.stock.lit_s2r_cull_forward.references_complete` | PASS | 54 references, all present |
| `export.stock.lit_s2r_cull_deferred` | PASS |  |
| `export.stock.lit_s2r_cull_deferred.references_complete` | PASS | 58 references, all present |
| `export.stock.lit_s2r_orthoclip_forward` | PASS |  |
| `export.stock.lit_s2r_orthoclip_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoclip_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshift_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshift_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthooff_forward` | PASS |  |
| `export.stock.lit_s2r_orthooff_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthooff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthooff_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshadow_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoworld_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworld_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworld_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_toon_forward` | PASS |  |
| `export.stock.lit_s2r_toon_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_toon_deferred` | PASS |  |
| `export.stock.lit_s2r_toon_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.npr_twirl` | PASS |  |
| `export.previous.npr_twirl.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_lights_forward` | PASS |  |
| `export.previous.lit_s2r_lights_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_lights_deferred` | PASS |  |
| `export.previous.lit_s2r_lights_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_mix_deferred` | PASS |  |
| `export.previous.lit_s2r_mix_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_principled_forward` | PASS |  |
| `export.previous.lit_s2r_principled_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_shadows_forward` | PASS |  |
| `export.previous.lit_s2r_shadows_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_shadowspot_forward` | PASS |  |
| `export.previous.lit_s2r_shadowspot_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.previous.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_atlas_deferred` | PASS |  |
| `export.previous.lit_s2r_atlas_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_many_forward` | PASS |  |
| `export.previous.lit_s2r_many_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_cull_deferred` | PASS |  |
| `export.previous.lit_s2r_cull_deferred.references_complete` | PASS | 58 references, all present |
| `export.previous.lit_s2r_rig_forward` | PASS |  |
| `export.previous.lit_s2r_rig_forward.references_complete` | PASS | 29 references, all present |
| `export.previous.lit_s2r_orthoshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshift_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_cull_on` | PASS |  |
| `export.previous.perf_cull_on.references_complete` | PASS | 90 references, all present |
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
| `sdk.envmap_generator_identical` | INFO | identical: 3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical |
| `regression.envmap_cmft_jitter.gameplay_forward` | INFO | env_World_radiance_0.jpg: 672 of 131072 pixels differ, at most 1 levels, mean 0.00513 levels - cmft radiance filter run-to-run difference: same generator (3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical), same input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9) |
| `regression.identical_output.gameplay_forward` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except… |
| `regression.identical_output.gameplay_deferred` | PASS | 95 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene fi… |
| `regression.identical_output.gameplay_binary` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except … |
| `regression.identical_output.materials` | PASS | 404 files compared; differences limited to files of newly supported nodes ['ShaderNodeBsdfToon', 'ShaderNodeShaderToRGB', 'ShaderNodeTwirl']; lit-node coverage materials ['cov_ShaderNodeShaderToRGB']: ['build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeBsdfToon_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeShaderToRGB_data.json', 'build_fuzion_baseline/compiled/Shaders… |
| `regression.identical_output.npr_twirl` | PASS | 61 files compared; differences limited to Twirl material and its mesh: ['build_fuzion_baseline/compiled/Assets/meshes/mesh_TwirlPlane.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.vert.glsl']; env maps identical except Blender's JPEG comment … |
| `regression.identical_output.lit_transfer` | PASS | 61 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compiled.inc: only #define _CToneStandard added (stock falls back to Off), compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_states` | PASS | 78 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_1` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_4` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_16` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_cull_off` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.perf_cull_on` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.perf_cull_stockshadow` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.identity_sun_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_sun_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.envmap_cmft_jitter.identity_spot_deferred` | INFO | env_World_radiance_0.jpg: 672 of 131072 pixels differ, at most 1 levels, mean 0.00513 levels - cmft radiance filter run-to-run difference: same generator (3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical), same input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9) |
| `regression.identical_output.identity_spot_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); radiance maps within cmft's run-to-run jitter (env_World_radiance_0.jpg: max 1, mean 0.00513 levels) |
| `regression.envmap_cmft_jitter.identity_points_forward` | INFO | env_World_radiance_0.jpg: 672 of 131072 pixels differ, at most 1 levels, mean 0.00513 levels - cmft radiance filter run-to-run difference: same generator (3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical), same input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9) |
| `regression.identical_output.identity_points_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); radiance maps within cmft's run-to-run jitter (env_World_radiance_0.jpg: max 1, mean 0.00513 levels) |
| `regression.identical_output.identity_points_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.envmap_cmft_jitter.identity_atlas_forward` | INFO | env_World_radiance_0.jpg: 672 of 131072 pixels differ, at most 1 levels, mean 0.00513 levels - cmft radiance filter run-to-run difference: same generator (3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical), same input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9) |
| `regression.identical_output.identity_atlas_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); radiance maps within cmft's run-to-run jitter (env_World_radiance_0.jpg: max 1, mean 0.00513 levels) |
| `regression.identical_output.identity_atlas_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.envmap_cmft_jitter.identity_toon_forward` | INFO | env_World_radiance_0.jpg: 672 of 131072 pixels differ, at most 1 levels, mean 0.00513 levels - cmft radiance filter run-to-run difference: same generator (3 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical), same input map and irradiance, same JPEG coding (docs/phase3/M1_RETEST_ANALYSIS.md section 9) |
| `regression.identical_output.identity_toon_forward` | PASS | 75 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); radiance maps within cmft's run-to-run jitter (env_World_radiance_0.jpg: max 1, mean 0.00513 levels) |
| `regression.identical_output.identity_toon_deferred` | PASS | 77 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_s2r_sun_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_sun_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_point_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_point_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_spot_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_spot_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_lights_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_lights_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_shadows_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_atlas_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_shadowspot_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_shadowpoint_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_rig_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files and the C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'bui… |
| `regression.identical_output.lit_s2r_mix_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_mix_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_principled_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_many_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_many_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_cull_forward` | PASS | 73 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOn_Mat_data.json', 'build_fuzion_baseline/compiled/Shade… |
| `regression.identical_output.lit_s2r_cull_deferred` | PASS | 77 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoclip_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoclip_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshift_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoshift_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshiftonly_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoshiftonly_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthooff_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthooff_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshadow_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthoshadow_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_orthoshadowoff_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthoshadowoff_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_orthoworld_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworld_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_toon_forward` | PASS | 65 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sp… |
| `regression.identical_output.lit_s2r_toon_deferred` | PASS | 69 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Sha… |
| `regression.previous_fuzion_identical.lit_s2r_atlas_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_cull_deferred` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_lights_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_lights_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_many_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_mix_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshift_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_principled_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_rig_forward` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadowpoint_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadows_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadowspot_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.npr_twirl` | PASS | 61 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_cull_on` | PASS | 109 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `toon.identity_toon_forward.left_to_stock` | PASS | BSDF_TOON registered with a condition; no Goo-node materials, so it declines every Toon BSDF (Toon_Diffuse_Mat/Toon BSDF: stock path, Toon_Mix_Mat/Toon BSDF: stock path); Armory warns 'not supported' for ['Toon_Diffuse_Mat', 'Toon_Mix_Mat'], as stock does |
| `toon.identity_toon_forward.stock_warns` | PASS | stock Armory: 'not supported' for ['Toon_Diffuse_Mat', 'Toon_Mix_Mat'] |
| `toon.identity_toon_deferred.left_to_stock` | PASS | BSDF_TOON registered with a condition; no Goo-node materials, so it declines every Toon BSDF (Toon_Diffuse_Mat/Toon BSDF: stock path, Toon_Mix_Mat/Toon BSDF: stock path); Armory warns 'not supported' for ['Toon_Diffuse_Mat', 'Toon_Mix_Mat'], as stock does |
| `toon.identity_toon_deferred.stock_warns` | PASS | stock Armory: 'not supported' for ['Toon_Diffuse_Mat', 'Toon_Mix_Mat'] |
| `toon.identity_toon_forward.cache_follows_eligibility` | PASS | build cache on, Toon_Diffuse_Mat untouched: fresh: stock shader, written; again: stock shader, kept; goo: fuzion shader, written; goo_free: stock shader, written; control: stock shader, kept; restored: fuzion shader, written (control: patch 0015's signature hook disabled, so the stale shader is kept) |
| `toon.lit_s2r_toon_forward.parsed_in_goo_project` | PASS | Goo-node project: every Toon BSDF goes to the extension (S2R_Plane_Mat/Toon BSDF: extension, S2R_Sphere_Mat/Toon BSDF: extension, Toon_Direct_Mat/Toon BSDF: extension), no warning |
| `toon.lit_s2r_toon_forward.armory_path_shaders_equal_diffuse` | PASS | Toon_Direct_Mat draws with its Diffuse BSDF twin's shader data and shaders (mesh/fragment_shader, mesh/vertex_shader) except 1 clamp(s) of the colour to >= 0 |
| `toon.lit_s2r_toon_forward.lit_node_shaders_equal_diffuse` | PASS | S2R_Sphere_Mat: 2 shaders equal lit_s2r_lights_forward's (Diffuse BSDF) except 1 clamp(s); S2R_Plane_Mat: 2 shaders equal lit_s2r_lights_forward's (Diffuse BSDF) except 1 clamp(s) |
| `toon.lit_s2r_toon_forward.stock_warns` | PASS | stock Armory: 'not supported' for ['Toon_Direct_Mat'] |
| `toon.lit_s2r_toon_deferred.parsed_in_goo_project` | PASS | Goo-node project: every Toon BSDF goes to the extension (S2R_Plane_Mat/Toon BSDF: extension, S2R_Sphere_Mat/Toon BSDF: extension, Toon_Direct_Mat/Toon BSDF: extension), no warning |
| `toon.lit_s2r_toon_deferred.armory_path_shaders_equal_diffuse` | PASS | Toon_Direct_Mat draws with its Diffuse BSDF twin's shader data and shaders (mesh/fragment_shader, mesh/vertex_shader) except 1 clamp(s) of the colour to >= 0 |
| `toon.lit_s2r_toon_deferred.lit_node_shaders_equal_diffuse` | PASS | S2R_Sphere_Mat: 2 shaders equal lit_s2r_lights_deferred's (Diffuse BSDF) except 1 clamp(s); S2R_Plane_Mat: 2 shaders equal lit_s2r_lights_deferred's (Diffuse BSDF) except 1 clamp(s) |
| `toon.lit_s2r_toon_deferred.stock_warns` | PASS | stock Armory: 'not supported' for ['Toon_Direct_Mat'] |
| `regression.material_coverage` | PASS | no node lost support; improved: ['ShaderNodeBsdfToon: unsupported -> accepted', 'ShaderNodeShaderToRGB: unsupported -> accepted', 'ShaderNodeTwirl: unsupported -> accepted']; Fuzion status counts {'cannot_instantiate': 1, 'accepted': 70, 'unsupported': 35, 'no_outputs': 1, 'accepted_with_warnings': 2} |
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
| `runtime.fuzion.gameplay_forward.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [76, 116, 116, 255] max [216, 236, 233, 255] mean [209.13, 211.19, 210.48, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_deferred.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [76, 108, 108, 255] max [216, 237, 233, 255] mean [209.22, 211.34, 210.63, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 237, 233, 255] mean [209.13, 211.2, 210.49, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.lit_states.frame_captured` | PASS | 640x360, attempt 1, rgba min [62, 62, 62, 0] max [215, 213, 213, 255] mean [151.11, 155.35, 152.87, 185.35], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_states.state_authored` | PASS | captured |
| `runtime.fuzion.lit_states.state_point_moved` | PASS | Point moved; 65.8% of pixels changed |
| `runtime.fuzion.lit_states.state_point_recoloured` | PASS | Point colour/strength set; 65.3% of pixels changed |
| `runtime.fuzion.lit_states.state_sun_turned` | PASS | Sun moved; 71.6% of pixels changed |
| `runtime.fuzion.lit_states.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9; 7.3% of pixels changed |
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
| `runtime.fuzion.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6344 frames over 8.001 s at 1920x1080: mean 1.261 ms, p50 1.196, p95 1.990, p99 2.413, max 7.400 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 67.59% busy); also working for Krom: Intel(R) Graphics (3D engine 61.86%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 84.7% of one core |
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
| `runtime.fuzion.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2417 frames over 8.001 s at 1920x1080: mean 3.310 ms, p50 3.268, p95 3.627, p99 3.868, max 7.398 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 27.72% busy); also working for Krom: Intel(R) Graphics (3D engine 41.02%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 111.4% of one core |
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
| `runtime.fuzion.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2220 frames over 8.003 s at 1920x1080: mean 3.605 ms, p50 3.566, p95 3.951, p99 4.234, max 7.913 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.44% busy); also working for Krom: Intel(R) Graphics (3D engine 35.55%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 114.9% of one core |
| `runtime.fuzion.perf_lights_16.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_cull_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_off.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_cull_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_cull_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [35, 35, 28, 255] max [234, 236, 239, 255] mean [149.83, 149.19, 146.14, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_cull_off.frame_times_measured_vsync_off` | PASS | 4659 frames over 8.001 s at 1920x1080: mean 1.717 ms, p50 1.637, p95 2.606, p99 3.217, max 8.714 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.2 MB of Krom's GPU memory; 3D engine 75.32% busy); also working for Krom: Intel(R) Graphics (3D engine 48.7%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 104.9% of one core |
| `runtime.fuzion.perf_cull_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_cull_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_on.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_cull_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_cull_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [35, 35, 28, 255] max [234, 236, 239, 255] mean [136.68, 139.54, 141.69, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_cull_on.frame_times_measured_vsync_off` | PASS | 4814 frames over 8.001 s at 1920x1080: mean 1.662 ms, p50 1.613, p95 2.380, p99 2.859, max 7.402 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 75.16% busy); also working for Krom: Intel(R) Graphics (3D engine 51.39%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 107.5% of one core |
| `runtime.fuzion.perf_cull_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_cull_stockshadow.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_stockshadow.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_stockshadow.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_stockshadow.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_cull_stockshadow.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_cull_stockshadow.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [35, 35, 28, 255] max [234, 236, 239, 255] mean [149.44, 152.3, 154.46, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_cull_stockshadow.frame_times_measured_vsync_off` | PASS | 4878 frames over 8.001 s at 1920x1080: mean 1.640 ms, p50 1.515, p95 2.577, p99 3.217, max 8.821 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 71.38% busy); also working for Krom: Intel(R) Graphics (3D engine 58.22%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 133.6% of one core |
| `runtime.fuzion.perf_cull_stockshadow.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_sun_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_sun_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_sun_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_sun_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_sun_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_sun_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_sun_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_sun_forward.state_sun_turned_a` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_sun_forward.state_sun_turned_b` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_sun_forward.state_sun_recoloured` | PASS | Sun colour/strength set |
| `headless.fuzion.lit_s2r_sun_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned_a 0, sun_turned_b 0, sun_recoloured 0 |
| `runtime.fuzion.lit_s2r_sun_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [194, 168, 144, 255] mean [147.2, 140.41, 133.7, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_sun_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_sun_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_sun_forward.state_sun_turned_a` | PASS | Sun moved; 98.9% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_forward.state_sun_turned_b` | PASS | Sun moved; 98.2% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_forward.state_sun_recoloured` | PASS | Sun colour/strength set; 98.0% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_sun_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_sun_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_sun_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_sun_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_sun_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_sun_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_sun_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_sun_deferred.state_sun_turned_a` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_sun_deferred.state_sun_turned_b` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_sun_deferred.state_sun_recoloured` | PASS | Sun colour/strength set |
| `headless.fuzion.lit_s2r_sun_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned_a 0, sun_turned_b 0, sun_recoloured 0 |
| `runtime.fuzion.lit_s2r_sun_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_sun_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [194, 168, 144, 255] mean [147.2, 140.41, 133.7, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_sun_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_sun_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_sun_deferred.state_sun_turned_a` | PASS | Sun moved; 98.9% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_deferred.state_sun_turned_b` | PASS | Sun moved; 98.2% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_deferred.state_sun_recoloured` | PASS | Sun colour/strength set; 98.0% of pixels changed |
| `runtime.fuzion.lit_s2r_sun_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_point_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_point_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_point_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_point_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_point_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_point_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_point_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_point_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_point_forward.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_forward.state_point_moved_b` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_forward.state_point_moved_c` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_b 1, point_moved_c 1 |
| `runtime.fuzion.lit_s2r_point_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_point_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_point_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [227, 201, 169, 255] mean [109.15, 106.97, 105.43, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_point_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_point_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_point_forward.state_point_moved_a` | PASS | Point moved; 99.1% of pixels changed |
| `runtime.fuzion.lit_s2r_point_forward.state_point_moved_b` | PASS | Point moved; 97.4% of pixels changed |
| `runtime.fuzion.lit_s2r_point_forward.state_point_moved_c` | PASS | Point moved; 96.9% of pixels changed |
| `runtime.fuzion.lit_s2r_point_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_point_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_point_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_point_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_point_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_point_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_point_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_point_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_point_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_point_deferred.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_deferred.state_point_moved_b` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_deferred.state_point_moved_c` | PASS | Point moved |
| `headless.fuzion.lit_s2r_point_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_b 1, point_moved_c 1 |
| `runtime.fuzion.lit_s2r_point_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_point_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_point_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [227, 201, 169, 255] mean [109.15, 106.97, 105.43, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_point_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_point_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_point_deferred.state_point_moved_a` | PASS | Point moved; 99.1% of pixels changed |
| `runtime.fuzion.lit_s2r_point_deferred.state_point_moved_b` | PASS | Point moved; 97.4% of pixels changed |
| `runtime.fuzion.lit_s2r_point_deferred.state_point_moved_c` | PASS | Point moved; 96.9% of pixels changed |
| `runtime.fuzion.lit_s2r_point_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_spot_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_spot_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_spot_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_spot_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_spot_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_spot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_spot_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_spot_forward.state_spot_moved_a` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_spot_forward.state_spot_turned` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_spot_forward.state_spot_recoloured` | PASS | Spot colour/strength set |
| `headless.fuzion.lit_s2r_spot_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, spot_moved_a 1, spot_turned 1, spot_recoloured 1 |
| `runtime.fuzion.lit_s2r_spot_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 223, 166, 255] mean [116.07, 104.68, 93.83, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_spot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_spot_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_spot_forward.state_spot_moved_a` | PASS | Spot moved; 79.4% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_forward.state_spot_turned` | PASS | Spot moved; 80.1% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_forward.state_spot_recoloured` | PASS | Spot colour/strength set; 75.3% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_spot_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_spot_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_spot_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_spot_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_spot_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_spot_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_spot_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_spot_deferred.state_spot_moved_a` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_spot_deferred.state_spot_turned` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_spot_deferred.state_spot_recoloured` | PASS | Spot colour/strength set |
| `headless.fuzion.lit_s2r_spot_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, spot_moved_a 1, spot_turned 1, spot_recoloured 1 |
| `runtime.fuzion.lit_s2r_spot_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_spot_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 223, 166, 255] mean [116.07, 104.68, 93.83, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_spot_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_spot_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_spot_deferred.state_spot_moved_a` | PASS | Spot moved; 79.4% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_deferred.state_spot_turned` | PASS | Spot moved; 80.1% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_deferred.state_spot_recoloured` | PASS | Spot colour/strength set; 75.3% of pixels changed |
| `runtime.fuzion.lit_s2r_spot_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_lights_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_lights_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_lights_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_lights_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_lights_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_lights_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_lights_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_lights_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_lights_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_lights_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_lights_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_lights_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 239, 255] mean [206.21, 203.38, 197.24, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_lights_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_lights_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_lights_forward.state_point_moved` | PASS | Point moved; 94.9% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_forward.state_spot_moved` | PASS | Spot moved; 76.0% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.8% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_lights_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_lights_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_lights_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_lights_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_lights_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_lights_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_lights_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_lights_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_lights_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_lights_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_lights_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_lights_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_lights_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 239, 255] mean [206.21, 203.38, 197.24, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_lights_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_lights_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_lights_deferred.state_point_moved` | PASS | Point moved; 94.9% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_deferred.state_spot_moved` | PASS | Spot moved; 76.0% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.8% of pixels changed |
| `runtime.fuzion.lit_s2r_lights_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_shadows_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_shadows_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_shadows_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_shadows_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_shadows_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_shadows_forward.the_render_path_draws_draw_calls_issued` | PASS | 6346 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_shadows_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_shadows_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_shadows_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_shadows_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_shadows_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_shadows_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_shadows_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_shadows_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_shadows_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_shadows_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_shadows_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_shadows_forward.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_shadows_forward.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_shadows_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_shadows_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_atlas_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_atlas_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_atlas_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_atlas_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_atlas_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_atlas_deferred.the_render_path_draws_draw_calls_issued` | PASS | 6513 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_atlas_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_atlas_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_atlas_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_atlas_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_atlas_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_atlas_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_atlas_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_atlas_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_atlas_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_atlas_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_atlas_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_atlas_deferred.state_point_moved` | PASS | Point moved; 89.2% of pixels changed |
| `runtime.fuzion.lit_s2r_atlas_deferred.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_atlas_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.2% of pixels changed |
| `runtime.fuzion.lit_s2r_atlas_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowspot_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_shadowspot_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_shadowspot_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_shadowspot_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_shadowspot_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_shadowspot_forward.the_render_path_draws_draw_calls_issued` | PASS | 1336 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_shadowspot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_shadowspot_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_shadowspot_forward.state_spot_moved_a` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_shadowspot_forward.state_spot_turned` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_shadowspot_forward.state_spot_recoloured` | PASS | Spot colour/strength set |
| `headless.fuzion.lit_s2r_shadowspot_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, spot_moved_a 1, spot_turned 1, spot_recoloured 1 |
| `runtime.fuzion.lit_s2r_shadowspot_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowspot_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowspot_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 200, 255] mean [175.94, 165.07, 151.25, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_shadowspot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_shadowspot_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_shadowspot_forward.state_spot_moved_a` | PASS | Spot moved; 74.6% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowspot_forward.state_spot_turned` | PASS | Spot moved; 70.8% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowspot_forward.state_spot_recoloured` | PASS | Spot colour/strength set; 66.3% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowspot_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.the_render_path_draws_draw_calls_issued` | PASS | 2827 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_b` | PASS | Point moved |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_c` | PASS | Point moved |
| `headless.fuzion.lit_s2r_shadowpoint_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_b 1, point_moved_c 1 |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [227, 201, 169, 255] mean [102.51, 100.72, 99.7, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_a` | PASS | Point moved; 98.2% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_b` | PASS | Point moved; 94.2% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.state_point_moved_c` | PASS | Point moved; 93.0% of pixels changed |
| `runtime.fuzion.lit_s2r_shadowpoint_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_rig_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_rig_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_rig_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_rig_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_rig_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_rig_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_rig_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_rig_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_rig_forward.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_rig_forward.state_pose_held_point_moved` | PASS | Point moved; bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_rig_forward.state_pose_held_sun_turned` | PASS | Sun moved; bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_rig_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, pose_held 1, pose_held_point_moved 1, pose_held_sun_turned 1 |
| `runtime.fuzion.lit_s2r_rig_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_rig_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_rig_forward.frame_captured` | PASS | 640x360, attempt 1, rgba min [56, 63, 75, 0] max [197, 194, 193, 255] mean [139.4, 138.18, 138.48, 206.53], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_rig_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_rig_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_rig_forward.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9; 7.6% of pixels changed |
| `runtime.fuzion.lit_s2r_rig_forward.state_pose_held_point_moved` | PASS | Point moved; bone Arm held at 1.2000 rad = exported frame 9; 70.8% of pixels changed |
| `runtime.fuzion.lit_s2r_rig_forward.state_pose_held_sun_turned` | PASS | Sun moved; bone Arm held at 1.2000 rad = exported frame 9; 81.3% of pixels changed |
| `runtime.fuzion.lit_s2r_rig_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_mix_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_mix_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_mix_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_mix_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_mix_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_mix_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_mix_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_mix_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_mix_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_mix_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_mix_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_mix_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [166, 94, 72, 255] max [255, 255, 247, 255] mean [214.59, 205.21, 201.04, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_mix_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_mix_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_mix_forward.state_point_moved` | PASS | Point moved; 94.7% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_forward.state_spot_moved` | PASS | Spot moved; 75.9% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.4% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_mix_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_mix_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_mix_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_mix_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_mix_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_mix_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_mix_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_mix_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_mix_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_mix_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_mix_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_mix_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_mix_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [166, 94, 72, 255] max [255, 255, 247, 255] mean [214.59, 205.21, 201.04, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_mix_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_mix_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_mix_deferred.state_point_moved` | PASS | Point moved; 94.7% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_deferred.state_spot_moved` | PASS | Spot moved; 75.9% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.4% of pixels changed |
| `runtime.fuzion.lit_s2r_mix_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_principled_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_principled_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_principled_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_principled_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_principled_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_principled_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_principled_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_principled_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_principled_forward.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_principled_forward.state_point_moved_c` | PASS | Point moved |
| `headless.fuzion.lit_s2r_principled_forward.state_sun_turned_a` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_principled_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_c 1, sun_turned_a 1 |
| `runtime.fuzion.lit_s2r_principled_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_principled_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_principled_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 238, 255] mean [174.17, 167.47, 159.83, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_principled_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_principled_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_principled_forward.state_point_moved_a` | PASS | Point moved; 98.9% of pixels changed |
| `runtime.fuzion.lit_s2r_principled_forward.state_point_moved_c` | PASS | Point moved; 96.6% of pixels changed |
| `runtime.fuzion.lit_s2r_principled_forward.state_sun_turned_a` | PASS | Sun moved; 98.9% of pixels changed |
| `runtime.fuzion.lit_s2r_principled_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_many_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_many_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_many_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_many_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_many_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_many_forward.the_render_path_draws_draw_calls_issued` | PASS | 644 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_many_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_many_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_many_forward.state_ring_moved` | PASS | Ring00 moved |
| `headless.fuzion.lit_s2r_many_forward.state_ring_recoloured` | PASS | Ring15 colour/strength set |
| `headless.fuzion.lit_s2r_many_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 16, ring_moved 16, ring_recoloured 16 |
| `runtime.fuzion.lit_s2r_many_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_many_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_many_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 255, 255] mean [197.48, 194.42, 190.3, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_many_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_many_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_many_forward.state_ring_moved` | PASS | Ring00 moved; 84.9% of pixels changed |
| `runtime.fuzion.lit_s2r_many_forward.state_ring_recoloured` | PASS | Ring15 colour/strength set; 79.0% of pixels changed |
| `runtime.fuzion.lit_s2r_many_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_many_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_many_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_many_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_many_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_many_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_many_deferred.the_render_path_draws_draw_calls_issued` | PASS | 805 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_many_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_many_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_many_deferred.state_ring_moved` | PASS | Ring00 moved |
| `headless.fuzion.lit_s2r_many_deferred.state_ring_recoloured` | PASS | Ring15 colour/strength set |
| `headless.fuzion.lit_s2r_many_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 16, ring_moved 16, ring_recoloured 16 |
| `runtime.fuzion.lit_s2r_many_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_many_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_many_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 255, 255] mean [197.48, 194.42, 190.3, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_many_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_many_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_many_deferred.state_ring_moved` | PASS | Ring00 moved; 84.9% of pixels changed |
| `runtime.fuzion.lit_s2r_many_deferred.state_ring_recoloured` | PASS | Ring15 colour/strength set; 79.0% of pixels changed |
| `runtime.fuzion.lit_s2r_many_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_cull_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_cull_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_cull_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_cull_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_cull_forward.the_render_path_draws_draw_calls_issued` | PASS | 9708 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_cull_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_cull_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_cull_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_cull_forward.state_point_moved` | PASS | CullPoint moved |
| `headless.fuzion.lit_s2r_cull_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, sun_turned 1, point_moved 1 |
| `runtime.fuzion.lit_s2r_cull_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [232, 216, 181, 255] mean [146.55, 141.99, 137.85, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_cull_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_cull_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_cull_forward.state_sun_turned` | PASS | Sun moved; 96.3% of pixels changed |
| `runtime.fuzion.lit_s2r_cull_forward.state_point_moved` | PASS | CullPoint moved; 68.3% of pixels changed |
| `runtime.fuzion.lit_s2r_cull_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_cull_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_cull_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_cull_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_cull_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_cull_deferred.the_render_path_draws_draw_calls_issued` | PASS | 9869 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_cull_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_cull_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_cull_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_cull_deferred.state_point_moved` | PASS | CullPoint moved |
| `headless.fuzion.lit_s2r_cull_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, sun_turned 1, point_moved 1 |
| `runtime.fuzion.lit_s2r_cull_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_cull_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [225, 216, 181, 255] mean [146.13, 141.72, 137.62, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_cull_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_cull_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_cull_deferred.state_sun_turned` | PASS | Sun moved; 96.3% of pixels changed |
| `runtime.fuzion.lit_s2r_cull_deferred.state_point_moved` | PASS | CullPoint moved; 66.0% of pixels changed |
| `runtime.fuzion.lit_s2r_cull_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoclip_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_forward.the_render_path_draws_draw_calls_issued` | PASS | 1127 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoclip_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoclip_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoclip_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoclip_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoclip_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoclip_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 61, 73, 255] max [243, 243, 243, 255] mean [133.6, 137.4, 154.29, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoclip_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoclip_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoclip_forward.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoclip_forward.state_camera_forward` | PASS | Camera moved; 83.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoclip_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoclip_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoclip_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1288 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoclip_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoclip_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoclip_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoclip_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoclip_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [129.29, 132.68, 148.58, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.state_camera_forward` | PASS | Camera moved; 83.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoclip_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoshift_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_forward.the_render_path_draws_draw_calls_issued` | PASS | 1127 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoshift_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshift_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoshift_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoshift_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoshift_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 61, 73, 255] max [243, 243, 243, 255] mean [136.84, 139.26, 151.78, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoshift_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshift_forward.state_sun_turned` | PASS | Sun moved; 80.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshift_forward.state_camera_forward` | PASS | Camera moved; 87.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshift_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoshift_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshift_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1288 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoshift_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshift_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoshift_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoshift_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [131.8, 135.15, 151.04, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.state_sun_turned` | PASS | Sun moved; 77.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.state_camera_forward` | PASS | Camera moved; 83.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshift_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.the_render_path_draws_draw_calls_issued` | PASS | 1127 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoshiftonly_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 61, 73, 255] max [231, 218, 144, 255] mean [134.98, 126.52, 121.44, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.state_sun_turned` | PASS | Sun moved; 64.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.state_camera_forward` | PASS | Camera moved; 14.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshiftonly_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1288 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoshiftonly_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [231, 218, 144, 255] mean [112.13, 116.1, 103.79, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.state_sun_turned` | PASS | Sun moved; 63.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.state_camera_forward` | PASS | Camera moved; 14.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshiftonly_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthooff_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_forward.the_render_path_draws_draw_calls_issued` | PASS | 1127 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthooff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthooff_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthooff_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthooff_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthooff_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthooff_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 61, 73, 255] max [231, 218, 144, 255] mean [127.47, 126.24, 115.15, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthooff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthooff_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthooff_forward.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthooff_forward.state_camera_forward` | PASS | Camera moved; 16.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthooff_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthooff_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthooff_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1288 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthooff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthooff_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthooff_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthooff_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthooff_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthooff_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthooff_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [231, 218, 144, 255] mean [113.78, 111.33, 97.31, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthooff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthooff_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthooff_deferred.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthooff_deferred.state_camera_forward` | PASS | Camera moved; 16.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthooff_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoshadow_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_forward.the_render_path_draws_draw_calls_issued` | PASS | 6346 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoshadow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoshadow_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshadow_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthoshadow_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthoshadow_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthoshadow_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.the_render_path_draws_draw_calls_issued` | PASS | 6513 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthoshadow_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadow_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.the_render_path_draws_draw_calls_issued` | PASS | 6346 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthoshadowoff_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.the_render_path_draws_draw_calls_issued` | PASS | 6513 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthoshadowoff_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoshadowoff_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworld_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_forward.the_render_path_draws_draw_calls_issued` | PASS | 1288 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworld_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworld_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworld_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworld_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworld_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworld_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [243, 243, 243, 255] mean [129.25, 132.65, 148.54, 233.97], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworld_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworld_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworld_forward.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworld_forward.state_camera_forward` | PASS | Camera moved; 83.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworld_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworld_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworld_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworld_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworld_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworld_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworld_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworld_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [255, 255, 255, 255] mean [129.54, 132.96, 148.92, 253.86], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.state_camera_forward` | PASS | Camera moved; 83.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworld_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_toon_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_toon_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_toon_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_toon_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_toon_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_toon_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_toon_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_toon_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_toon_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_toon_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_toon_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_toon_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 239, 255] mean [206.21, 203.38, 197.24, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_toon_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_toon_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_toon_forward.state_point_moved` | PASS | Point moved; 94.9% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_forward.state_spot_moved` | PASS | Spot moved; 76.0% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.8% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_toon_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_toon_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_toon_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_toon_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_toon_deferred.the_render_path_draws_draw_calls_issued` | PASS | 835 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_toon_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_toon_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_toon_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_toon_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_toon_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_toon_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_toon_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_toon_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [50, 48, 47, 255] max [255, 255, 239, 255] mean [206.21, 203.38, 197.24, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_toon_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_toon_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_toon_deferred.state_point_moved` | PASS | Point moved; 94.9% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_deferred.state_spot_moved` | PASS | Spot moved; 76.0% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 88.8% of pixels changed |
| `runtime.fuzion.lit_s2r_toon_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.stock.gameplay_forward.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseli… |
| `runtime.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom-cwd\stderr.txt / C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom.lo… |
| `runtime.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_… |
| `runtime.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-too… |
| `runtime.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_… |
| `runtime.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\g… |
| `runtime.stock.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\game… |
| `runtime.stock.gameplay_forward.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project… |
| `runtime.stock.gameplay_forward.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baseli… |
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
| `runtime.stock.gameplay_deferred.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_basel… |
| `runtime.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom-cwd\stderr.txt / C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom.… |
| `runtime.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_… |
| `runtime.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-too… |
| `runtime.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build… |
| `runtime.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\g… |
| `runtime.stock.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\game… |
| `runtime.stock.gameplay_deferred.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\projec… |
| `runtime.stock.gameplay_deferred.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_basel… |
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
| `runtime.stock.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 236, 233, 255] mean [209.17, 211.26, 210.52, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.gameplay_binary.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.stock.npr_twirl.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.npr_twirl.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `runtime.stock.npr_twirl.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debu… |
| `runtime.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom-cwd\stderr.txt / C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom.log) |
| `runtime.stock.npr_twirl.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_… |
| `runtime.stock.npr_twirl.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-toon-0015\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debu… |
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
| `runtime.stock.lit_states.frame_captured` | PASS | 640x360, attempt 1, rgba min [62, 62, 62, 0] max [215, 213, 213, 255] mean [151.09, 155.31, 152.84, 185.31], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.lit_states.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.stock.lit_states.state_authored` | PASS | captured |
| `runtime.stock.lit_states.state_point_moved` | PASS | Point moved; 65.8% of pixels changed |
| `runtime.stock.lit_states.state_point_recoloured` | PASS | Point colour/strength set; 65.2% of pixels changed |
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
| `runtime.stock.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6243 frames over 8 s at 1920x1080: mean 1.281 ms, p50 1.197, p95 2.204, p99 2.869, max 8.175 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 65.68% busy); also working for Krom: Intel(R) Graphics (3D engine 61.72%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 78.1% of one core |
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
| `runtime.stock.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2327 frames over 8.003 s at 1920x1080: mean 3.439 ms, p50 3.393, p95 3.800, p99 4.060, max 8.067 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 26.87% busy); also working for Krom: Intel(R) Graphics (3D engine 39.32%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 114.3% of one core |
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
| `runtime.stock.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2231 frames over 8.002 s at 1920x1080: mean 3.587 ms, p50 3.540, p95 3.963, p99 4.246, max 8.657 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.85% busy); also working for Krom: Intel(R) Graphics (3D engine 37.17%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 109.6% of one core |
| `runtime.stock.perf_lights_16.krom_quit_by_itself_exit_code_0` | PASS |  |
| `perf.gameplay_forward` | INFO | fuzion: 160 frames, mean 16.95 ms, p95 20.19 ms, max 57.44 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_deferred` | INFO | fuzion: 161 frames, mean 16.86 ms, p95 19.78 ms, max 58.86 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_binary` | INFO | fuzion: 161 frames, mean 16.85 ms, p95 20.33 ms, max 46.11 ms (1920x1080); stock: 161 frames, mean 16.87 ms, p95 19.99 ms, max 49.89 ms (1920x1080) - vsync-limited, informational |
| `perf.npr_twirl` | INFO | fuzion: 211 frames, mean 16.65 ms, p95 19.13 ms, max 20.83 ms (512x512) - vsync-limited, informational |
| `perf.lit_transfer` | INFO | fuzion: 211 frames, mean 16.64 ms, p95 19.28 ms, max 22.88 ms (512x512); stock: 211 frames, mean 16.64 ms, p95 19.20 ms, max 23.29 ms (512x512) - vsync-limited, informational |
| `perf.lit_states` | INFO | fuzion: 55 frames, mean 16.58 ms, p95 18.91 ms, max 21.92 ms (640x360); stock: 55 frames, mean 16.61 ms, p95 20.51 ms, max 21.93 ms (640x360) - vsync-limited, informational |
| `perf.lit_s2r_sun_forward` | INFO | fuzion: 50 frames, mean 17.14 ms, p95 31.23 ms, max 32.10 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_sun_deferred` | INFO | fuzion: 50 frames, mean 16.60 ms, p95 20.07 ms, max 20.78 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_point_forward` | INFO | fuzion: 52 frames, mean 16.62 ms, p95 19.47 ms, max 19.87 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_point_deferred` | INFO | fuzion: 50 frames, mean 16.61 ms, p95 19.32 ms, max 19.48 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_spot_forward` | INFO | fuzion: 52 frames, mean 16.62 ms, p95 19.20 ms, max 20.02 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_spot_deferred` | INFO | fuzion: 50 frames, mean 16.60 ms, p95 18.06 ms, max 19.02 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_lights_forward` | INFO | fuzion: 52 frames, mean 16.60 ms, p95 19.10 ms, max 23.65 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_lights_deferred` | INFO | fuzion: 50 frames, mean 16.59 ms, p95 18.80 ms, max 22.96 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadows_forward` | INFO | fuzion: 52 frames, mean 16.61 ms, p95 19.12 ms, max 25.44 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_atlas_deferred` | INFO | fuzion: 50 frames, mean 16.92 ms, p95 22.33 ms, max 23.78 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadowspot_forward` | INFO | fuzion: 52 frames, mean 16.65 ms, p95 19.63 ms, max 20.08 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadowpoint_deferred` | INFO | fuzion: 50 frames, mean 16.63 ms, p95 19.43 ms, max 19.77 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_rig_forward` | INFO | fuzion: 50 frames, mean 16.59 ms, p95 18.92 ms, max 19.01 ms (640x360) - vsync-limited, informational |
| `perf.lit_s2r_mix_forward` | INFO | fuzion: 52 frames, mean 17.02 ms, p95 21.21 ms, max 27.18 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_mix_deferred` | INFO | fuzion: 50 frames, mean 16.60 ms, p95 21.29 ms, max 23.37 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_principled_forward` | INFO | fuzion: 52 frames, mean 16.61 ms, p95 20.14 ms, max 20.65 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_many_forward` | INFO | fuzion: 45 frames, mean 20.32 ms, p95 39.90 ms, max 56.35 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_many_deferred` | INFO | fuzion: 46 frames, mean 19.85 ms, p95 43.49 ms, max 53.04 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_cull_forward` | INFO | fuzion: 47 frames, mean 16.97 ms, p95 19.94 ms, max 29.72 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_cull_deferred` | INFO | fuzion: 46 frames, mean 16.51 ms, p95 19.59 ms, max 23.48 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoclip_forward` | INFO | fuzion: 45 frames, mean 16.96 ms, p95 21.44 ms, max 26.27 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoclip_deferred` | INFO | fuzion: 45 frames, mean 16.55 ms, p95 18.85 ms, max 20.92 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshift_forward` | INFO | fuzion: 45 frames, mean 16.54 ms, p95 20.66 ms, max 21.36 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshift_deferred` | INFO | fuzion: 45 frames, mean 16.63 ms, p95 20.86 ms, max 21.26 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshiftonly_forward` | INFO | fuzion: 46 frames, mean 16.61 ms, p95 19.75 ms, max 20.94 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshiftonly_deferred` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 19.17 ms, max 20.03 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthooff_forward` | INFO | fuzion: 46 frames, mean 16.61 ms, p95 21.71 ms, max 23.35 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthooff_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.95 ms, max 23.20 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadow_forward` | INFO | fuzion: 52 frames, mean 16.90 ms, p95 20.83 ms, max 29.29 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadow_deferred` | INFO | fuzion: 51 frames, mean 16.58 ms, p95 24.83 ms, max 25.68 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadowoff_forward` | INFO | fuzion: 52 frames, mean 16.95 ms, p95 20.37 ms, max 25.28 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadowoff_deferred` | INFO | fuzion: 50 frames, mean 16.67 ms, p95 20.45 ms, max 26.20 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworld_forward` | INFO | fuzion: 45 frames, mean 16.56 ms, p95 19.81 ms, max 21.71 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworld_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.52 ms, max 23.16 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_toon_forward` | INFO | fuzion: 52 frames, mean 16.61 ms, p95 18.80 ms, max 23.21 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_toon_deferred` | INFO | fuzion: 50 frames, mean 16.59 ms, p95 18.87 ms, max 23.56 ms (512x512) - vsync-limited, informational |
| `perf.perf_lights_1` | INFO | fuzion: mean 1.261 ms, p50 1.196, p95 1.990, p99 2.413, max 7.400 ms over 6344 frames (1920x1080); stock: mean 1.281 ms, p50 1.197, p95 2.204, p99 2.869, max 8.175 ms over 6243 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 67.59% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_lights_4` | INFO | fuzion: mean 3.310 ms, p50 3.268, p95 3.627, p99 3.868, max 7.398 ms over 2417 frames (1920x1080); stock: mean 3.439 ms, p50 3.393, p95 3.800, p99 4.060, max 8.067 ms over 2327 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 27.72% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_lights_16` | INFO | fuzion: mean 3.605 ms, p50 3.566, p95 3.951, p99 4.234, max 7.913 ms over 2220 frames (1920x1080); stock: mean 3.587 ms, p50 3.540, p95 3.963, p99 4.246, max 8.657 ms over 2231 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 28.44% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_cull_off` | INFO | fuzion: mean 1.717 ms, p50 1.637, p95 2.606, p99 3.217, max 8.714 ms over 4659 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.2 MB of Krom's GPU memory; 3D engine 75.32% busy); also working for Krom: Intel(R) Graphics (3D engine 48.7%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 104.9% of one core |
| `perf.perf_cull_on` | INFO | fuzion: mean 1.662 ms, p50 1.613, p95 2.380, p99 2.859, max 7.402 ms over 4814 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 75.16% busy); also working for Krom: Intel(R) Graphics (3D engine 51.39%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 107.5% of one core |
| `perf.perf_cull_stockshadow` | INFO | fuzion: mean 1.640 ms, p50 1.515, p95 2.577, p99 3.217, max 8.821 ms over 4878 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 71.38% busy); also working for Krom: Intel(R) Graphics (3D engine 58.22%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 133.6% of one core |
| `perf.d15_cost` | INFO | Backface Culling off vs on (camera draws back faces): +0.056 ms mean, +0.024 ms median; two-sided vs stock-culled shadow maps: +0.022 ms mean, +0.099 ms median (frame means 1.717 / 1.662 / 1.640 ms for off / on / stockshadow; GPU: NVIDIA GeForce RTX 5070 Laptop GPU) |
| `runtime.gpu` | INFO | Krom rendered on NVIDIA GeForce RTX 5070 Laptop GPU in every run where the adapter was identified: NVIDIA GeForce RTX 5070 Laptop GPU: 10 runs (fuzion/lit_s2r_cull_forward, fuzion/perf_cull_off, fuzion/perf_cull_on, fuzion/perf_cull_stockshadow, fuzion/perf_lights_1, fuzion/perf_lights_16 ...); not identified: 3 runs (stock/gameplay_deferred, stock/gameplay_forward, stock/npr_twirl); not sampled … |
| `c15.fuzion.gameplay_forward` | INFO | 3 of 13 vertex shaders read an output before writing it: AV_Frame_Mat_armskin_mesh.vert.glsl (wposition), Bullet_Mat_mesh.vert.glsl (wposition), armdefault_mesh.vert.glsl (wposition) - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.fuzion.gameplay_deferred` | INFO | 0 of 13 vertex shaders read an output before writing it - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.stock.gameplay_forward` | INFO | 3 of 13 vertex shaders read an output before writing it: AV_Frame_Mat_armskin_mesh.vert.glsl (wposition), Bullet_Mat_mesh.vert.glsl (wposition), armdefault_mesh.vert.glsl (wposition) - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.stock.gameplay_deferred` | INFO | 0 of 13 vertex shaders read an output before writing it - stock Armory defect C15, tracked, not changed in stock materials |
| `d13.fuzion.gameplay_forward.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.gameplay_deferred.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.gameplay_binary.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.materials.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_lights_4.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.perf_lights_16.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.identity_points_forward.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.identity_points_deferred.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.identity_many_forward.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.identity_many_deferred.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d13.fuzion.lit_s2r_lights_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_lights_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_shadows_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_mix_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_mix_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_many_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_many_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_orthoshadow_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_orthoshadow_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_orthoshadowoff_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_orthoshadowoff_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_toon_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_toon_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d15.fuzion.perf_cull_off.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_on.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_stockshadow.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.lit_s2r_cull_forward.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `d15.fuzion.lit_s2r_cull_deferred.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `sdk.iron_source_compiled.fuzion` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\FuzionSDK-toon-0015\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_lights_deferred', 'lit_s2r_lights_forward', 'lit_s2r_many_deferred', 'lit_s2r_many_forward', 'lit_s2r_mix_deferred', 'lit_s2r_mix_forward', 'lit_s2r_… |
| `c10.krom_js_has_fix.fuzion` | PASS | Data.parseJsonSceneRaw compiled into krom.js of ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_lights_deferred', 'lit_s2r_lights_forward', 'lit_s2r_many_deferred', 'lit_s2r_many_forward', 'lit_s2r_mix_deferred', 'lit_s2r_mix_forward', 'lit_s2r_orthoclip_deferred', 'lit_s2r_orthoclip_forward', 'lit_s2… |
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
| `c10.loader.irradiance.sh26_json_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-toon-0015/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_json_truncated_irradiance.json" has 26 values, expected 27 |
| `c10.loader.irradiance.sh_json_non_number` | PASS | Scene data (JSON): "irradiance" holds a non-numeric value (x) |
| `c10.loader.irradiance.sh_json_missing` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-toon-0015/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh_json_missing_irradiance.json" has 0 values, expected 27 |
| `c10.loader.irradiance.sh27_armpack` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_armpack_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-toon-0015/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_armpack_truncated_irradiance.arm" has 26 values, expected 27 |
| `c10.loader.fuzion.scenes.gameplay_forward` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_deferred` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_binary` | PASS | 21 exported files through Data.getSceneRaw: 79 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.npr_twirl` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_transfer` | PASS | 6 exported files through Data.getSceneRaw: 13 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_states` | PASS | 13 exported files through Data.getSceneRaw: 53 typed-array fields hold the file's values, 13 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_1` | PASS | 32 exported files through Data.getSceneRaw: 165 typed-array fields hold the file's values, 29 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_4` | PASS | 32 exported files through Data.getSceneRaw: 171 typed-array fields hold the file's values, 32 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_16` | PASS | 32 exported files through Data.getSceneRaw: 195 typed-array fields hold the file's values, 44 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_off` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_on` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_stockshadow` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_sun_forward` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_sun_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_point_forward` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_point_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_spot_forward` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_spot_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_lights_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_lights_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadows_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_atlas_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadowspot_forward` | PASS | 8 exported files through Data.getSceneRaw: 22 typed-array fields hold the file's values, 5 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadowpoint_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_rig_forward` | PASS | 11 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_mix_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_mix_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_principled_forward` | PASS | 8 exported files through Data.getSceneRaw: 22 typed-array fields hold the file's values, 5 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_many_forward` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_many_deferred` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_cull_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_cull_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoclip_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoclip_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshift_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshift_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshiftonly_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshiftonly_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthooff_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthooff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadow_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadow_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadowoff_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadowoff_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworld_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworld_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_forward` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_deferred` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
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
| `c10.loader.stock.scenes.perf_cull_off` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.perf_cull_on` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.perf_cull_stockshadow` | PASS | 44 exported files through Data.getSceneRaw: 231 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_sun_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_sun_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_point_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_point_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_spot_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_spot_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_lights_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_lights_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_shadows_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_atlas_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_shadowspot_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+14 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_shadowpoint_deferred` | PASS | 8 exported files through Data.getSceneRaw: 20 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_rig_forward` | XFAIL | known stock defect C10: 7/11 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+14 more); env_S2R_World |
| `c10.loader.stock.scenes.lit_s2r_mix_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_mix_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_principled_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+14 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_many_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+42 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_many_deferred` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_cull_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_cull_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoclip_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoclip_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshift_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoshift_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshiftonly_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoshiftonly_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthooff_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthooff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshadow_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_orthoshadow_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshadowoff_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_orthoshadowoff_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworld_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoworld_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_toon_forward` | XFAIL | known stock defect C10: 6/12 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_toon_deferred` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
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
| `npr.s2r.lit_s2r_sun_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_sun_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_sun_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_sun_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_sun_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_sun_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_point_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_point_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_point_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_point_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_point_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_point_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_spot_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_spot_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_spot_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_spot_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_spot_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_spot_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_lights_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_lights_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_lights_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_lights_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_lights_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_lights_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadows_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_shadows_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadows_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_atlas_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_atlas_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_atlas_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadowspot_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 2 lights, world ambient True |
| `npr.s2r.lit_s2r_shadowspot_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadowspot_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadowpoint_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_shadowpoint_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadowpoint_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_rig_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_armskin_mesh.frag.glsl']; 2 lights, world ambient True |
| `npr.s2r.lit_s2r_rig_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_rig_forward.skinned_face_normals` | PASS | face normals: {'S2R_Plane_Mat_mesh.frag.glsl': False, 'S2R_Sphere_Mat_armskin_mesh.frag.glsl': True}; two-sided flip handled: {'S2R_Sphere_Mat_armskin_mesh.frag.glsl': True}; body normals domain FACE |
| `npr.s2r.lit_s2r_rig_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_mix_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_mix_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_mix_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_mix_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_mix_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_mix_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_principled_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 2 lights, world ambient True |
| `npr.s2r.lit_s2r_principled_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_principled_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_many_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 16 lights, world ambient True |
| `npr.s2r.lit_s2r_many_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_many_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_many_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 16 lights, world ambient True |
| `npr.s2r.lit_s2r_many_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_many_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_cull_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_BallOff_Mat_mesh.frag.glsl', 'S2R_BallOn_Mat_mesh.frag.glsl', 'S2R_BowlOff_Mat_mesh.frag.glsl', 'S2R_BowlOn_Mat_mesh.frag.glsl', 'S2R_Plane_Mat_mesh.frag.glsl']; 2 lights, world ambient True |
| `npr.s2r.lit_s2r_cull_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_cull_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_cull_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_BallOff_Mat_fz_forward.frag.glsl', 'S2R_BallOn_Mat_fz_forward.frag.glsl', 'S2R_BowlOff_Mat_fz_forward.frag.glsl', 'S2R_BowlOn_Mat_fz_forward.frag.glsl', 'S2R_Plane_Mat_fz_forward.frag.glsl']; 2 lights, world ambient True |
| `npr.s2r.lit_s2r_cull_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_cull_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoclip_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoclip_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoclip_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoclip_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoclip_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoclip_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshift_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshift_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshift_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshift_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshift_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshift_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthooff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthooff_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthooff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthooff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthooff_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthooff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadow_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshadow_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadow_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadow_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshadow_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadow_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworld_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoworld_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworld_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworld_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True |
| `npr.s2r.lit_s2r_orthoworld_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworld_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_toon_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_toon_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_toon_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_toon_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True |
| `npr.s2r.lit_s2r_toon_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_toon_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `parity.s2r.lit_s2r_sun_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 94.3138% of pixels change by more than dE_OK 2 (least: sun_turned_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_sun_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0127, worst over-threshold 0.0126%, lowest identical pixels 95.7901% |
| `parity.s2r.lit_s2r_sun_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.1065, worst over-threshold 0.0126%, lowest identical pixels 20.9316% |
| `parity.s2r.lit_s2r_sun_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_sun_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.1168, worst over-threshold 0.0126%, lowest identical pixels 24.8463% |
| `parity.s2r.lit_s2r_sun_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.1186, worst over-threshold 0.0%, lowest identical pixels 21.7232% |
| `parity.s2r.lit_s2r_sun_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 94.3138% of pixels change by more than dE_OK 2 (least: sun_turned_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_sun_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0127, worst over-threshold 0.0126%, lowest identical pixels 95.7897% |
| `parity.s2r.lit_s2r_sun_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.1065, worst over-threshold 0.0126%, lowest identical pixels 20.9312% |
| `parity.s2r.lit_s2r_sun_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_sun_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.1168, worst over-threshold 0.0126%, lowest identical pixels 24.8463% |
| `parity.s2r.lit_s2r_sun_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.1186, worst over-threshold 0.0%, lowest identical pixels 21.7228% |
| `parity.s2r.lit_s2r_point_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 85.4321% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_point_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0122, worst over-threshold 0.0187%, lowest identical pixels 96.1948% |
| `parity.s2r.lit_s2r_point_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0387, worst over-threshold 0.0187%, lowest identical pixels 83.5064% |
| `parity.s2r.lit_s2r_point_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_point_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0236, worst over-threshold 0.0164%, lowest identical pixels 90.0887% |
| `parity.s2r.lit_s2r_point_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0403, worst over-threshold 0.0%, lowest identical pixels 80.043% |
| `parity.s2r.lit_s2r_point_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 85.4321% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_point_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0122, worst over-threshold 0.0187%, lowest identical pixels 96.1948% |
| `parity.s2r.lit_s2r_point_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0387, worst over-threshold 0.0187%, lowest identical pixels 83.506% |
| `parity.s2r.lit_s2r_point_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_point_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0236, worst over-threshold 0.0164%, lowest identical pixels 90.0887% |
| `parity.s2r.lit_s2r_point_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0403, worst over-threshold 0.0%, lowest identical pixels 80.043% |
| `parity.s2r.lit_s2r_spot_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 4.5532% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_spot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0144, worst over-threshold 0.0145%, lowest identical pixels 95.1996% |
| `parity.s2r.lit_s2r_spot_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.1271, worst over-threshold 0.0145%, lowest identical pixels 32.3456% |
| `parity.s2r.lit_s2r_spot_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_spot_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0208, worst over-threshold 0.0145%, lowest identical pixels 91.6859% |
| `parity.s2r.lit_s2r_spot_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.1271, worst over-threshold 0.0%, lowest identical pixels 32.1556% |
| `parity.s2r.lit_s2r_spot_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 4.5532% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_spot_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0144, worst over-threshold 0.0145%, lowest identical pixels 95.1996% |
| `parity.s2r.lit_s2r_spot_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.1271, worst over-threshold 0.0145%, lowest identical pixels 32.3456% |
| `parity.s2r.lit_s2r_spot_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_spot_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0208, worst over-threshold 0.0145%, lowest identical pixels 91.6859% |
| `parity.s2r.lit_s2r_spot_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.1271, worst over-threshold 0.0%, lowest identical pixels 32.1556% |
| `parity.s2r.lit_s2r_lights_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_lights_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0189, worst over-threshold 0.0214%, lowest identical pixels 93.7664% |
| `parity.s2r.lit_s2r_lights_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0491, worst over-threshold 0.0214%, lowest identical pixels 77.5845% |
| `parity.s2r.lit_s2r_lights_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_lights_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0227, worst over-threshold 0.0206%, lowest identical pixels 91.581% |
| `parity.s2r.lit_s2r_lights_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0402, worst over-threshold 0.0%, lowest identical pixels 78.5728% |
| `parity.s2r.lit_s2r_lights_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_lights_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0189, worst over-threshold 0.0214%, lowest identical pixels 93.7664% |
| `parity.s2r.lit_s2r_lights_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0491, worst over-threshold 0.0214%, lowest identical pixels 77.5833% |
| `parity.s2r.lit_s2r_lights_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_lights_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0227, worst over-threshold 0.0206%, lowest identical pixels 91.581% |
| `parity.s2r.lit_s2r_lights_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0402, worst over-threshold 0.0%, lowest identical pixels 78.5717% |
| `parity.s2r.lit_s2r_shadows_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadows_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_shadows_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0709% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_shadows_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_shadows_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0931% over dE_OK 10.0 (limit 10.0%), worst mean 0.534 |
| `parity.s2r.lit_s2r_shadows_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8268% (outside the 3 px shadow-edge band); band: worst 0.477% over dE_OK 10.0 (limit 10.0%), worst mean 0.4363 |
| `parity.s2r.lit_s2r_atlas_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic` | SKIP | the shadow-map atlas is not modelled by lit_scene_check (this scene is checked in Krom) |
| `parity.s2r.lit_s2r_atlas_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0446, worst over-threshold 0.0286%, lowest identical pixels 79.1516% (outside the 3 px shadow-edge band); band: worst 0.5853% over dE_OK 10.0 (limit 10.0%), worst mean 0.4334 |
| `parity.s2r.lit_s2r_atlas_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_atlas_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0931% over dE_OK 10.0 (limit 10.0%), worst mean 0.534 |
| `parity.s2r.lit_s2r_atlas_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0414, worst over-threshold 0.0197%, lowest identical pixels 78.9123% (outside the 3 px shadow-edge band); band: worst 0.5565% over dE_OK 10.0 (limit 10.0%), worst mean 0.4514 |
| `parity.s2r.lit_s2r_shadowspot_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 4.2385% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadowspot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0126, worst over-threshold 0.0119%, lowest identical pixels 94.8987% (outside the 3 px shadow-edge band); band: worst 0.8534% over dE_OK 10.0 (limit 10.0%), worst mean 0.2822 |
| `parity.s2r.lit_s2r_shadowspot_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0356, worst over-threshold 0.0119%, lowest identical pixels 82.9572% (outside the 3 px shadow-edge band); band: worst 0.8534% over dE_OK 10.0 (limit 10.0%), worst mean 0.313 |
| `parity.s2r.lit_s2r_shadowspot_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_shadowspot_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0152, worst over-threshold 0.0107%, lowest identical pixels 93.3761% (outside the 3 px shadow-edge band); band: worst 2.5568% over dE_OK 10.0 (limit 10.0%), worst mean 0.9622 |
| `parity.s2r.lit_s2r_shadowspot_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0317, worst over-threshold 0.0012%, lowest identical pixels 83.3089% (outside the 3 px shadow-edge band); band: worst 1.8705% over dE_OK 10.0 (limit 10.0%), worst mean 0.791 |
| `parity.s2r.lit_s2r_shadowpoint_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 56.0329% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadowpoint_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 4 states; worst mean dE_OK 0.0101, worst over-threshold 0.0303%, lowest identical pixels 96.2142% (outside the 3 px shadow-edge band); band: worst 3.1781% over dE_OK 10.0 (limit 10.0%), worst mean 1.0702 |
| `parity.s2r.lit_s2r_shadowpoint_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0769, worst over-threshold 0.0295%, lowest identical pixels 61.015% (outside the 3 px shadow-edge band); band: worst 3.1603% over dE_OK 10.0 (limit 10.0%), worst mean 1.1091 |
| `parity.s2r.lit_s2r_shadowpoint_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_shadowpoint_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0178, worst over-threshold 0.0162%, lowest identical pixels 92.0126% (outside the 3 px shadow-edge band); band: worst 3.4274% over dE_OK 10.0 (limit 10.0%), worst mean 1.0486 |
| `parity.s2r.lit_s2r_shadowpoint_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0809, worst over-threshold 0.0208%, lowest identical pixels 58.4143% (outside the 3 px shadow-edge band); band: worst 1.5223% over dE_OK 10.0 (limit 10.0%), worst mean 0.8514 |
| `parity.s2r.lit_s2r_rig_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_rig_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0507, worst over-threshold 0.033%, lowest identical pixels 78.2552% |
| `parity.s2r.lit_s2r_mix_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.3984% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_mix_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0129, worst over-threshold 0.0122%, lowest identical pixels 95.5051% |
| `parity.s2r.lit_s2r_mix_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0438, worst over-threshold 0.0122%, lowest identical pixels 79.237% |
| `parity.s2r.lit_s2r_mix_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_mix_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0168, worst over-threshold 0.0122%, lowest identical pixels 93.1805% |
| `parity.s2r.lit_s2r_mix_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0372, worst over-threshold 0.0%, lowest identical pixels 79.8187% |
| `parity.s2r.lit_s2r_mix_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.3984% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_mix_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0129, worst over-threshold 0.0122%, lowest identical pixels 95.5051% |
| `parity.s2r.lit_s2r_mix_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0438, worst over-threshold 0.0122%, lowest identical pixels 79.237% |
| `parity.s2r.lit_s2r_mix_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_mix_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0168, worst over-threshold 0.0122%, lowest identical pixels 93.1805% |
| `parity.s2r.lit_s2r_mix_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0372, worst over-threshold 0.0%, lowest identical pixels 79.8183% |
| `parity.s2r.lit_s2r_principled_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_principled_forward.krom_vs_goo` | INFO | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.336, worst over-threshold 3.2425%, lowest identical pixels 56.8268% - Principled BSDF: specular approximate (D10), measured only |
| `parity.s2r.lit_s2r_many_forward.every_light_visible` | PASS | 16 lights; without any one of them at least 5.6606% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_many_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0221, worst over-threshold 0.0408%, lowest identical pixels 90.8485% |
| `parity.s2r.lit_s2r_many_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0325, worst over-threshold 0.0412%, lowest identical pixels 84.4349% |
| `parity.s2r.lit_s2r_many_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_many_forward.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0195, worst over-threshold 0.034%, lowest identical pixels 91.0431% |
| `parity.s2r.lit_s2r_many_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0254, worst over-threshold 0.0%, lowest identical pixels 85.5785% |
| `parity.s2r.lit_s2r_many_deferred.every_light_visible` | PASS | 16 lights; without any one of them at least 5.6606% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_many_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0221, worst over-threshold 0.0408%, lowest identical pixels 90.8489% |
| `parity.s2r.lit_s2r_many_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0325, worst over-threshold 0.0412%, lowest identical pixels 84.4349% |
| `parity.s2r.lit_s2r_many_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_many_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0195, worst over-threshold 0.034%, lowest identical pixels 91.0431% |
| `parity.s2r.lit_s2r_many_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0254, worst over-threshold 0.0%, lowest identical pixels 85.5782% |
| `parity.s2r.lit_s2r_cull_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 52.3319% of pixels change by more than dE_OK 2 (least: point_moved/CullPoint; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_cull_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0042, worst over-threshold 0.0096%, lowest identical pixels 98.6036% (outside the 3 px shadow-edge band); band: worst 3.1197% over dE_OK 10.0 (limit 10.0%), worst mean 1.1316; 6318 p… |
| `parity.s2r.lit_s2r_cull_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0414, worst over-threshold 0.0096%, lowest identical pixels 79.437% (outside the 3 px shadow-edge band); band: worst 3.1144% over dE_OK 10.0 (limit 10.0%), worst mean 1.1703; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_cull_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_cull_forward.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.008, worst over-threshold 0.0098%, lowest identical pixels 95.9567% (outside the 3 px shadow-edge band); band: worst 2.0798% over dE_OK 10.0 (limit 10.0%), worst mean 0.7312; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_cull_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0446, worst over-threshold 0.0055%, lowest identical pixels 77.2739% (outside the 3 px shadow-edge band); band: worst 1.2145% over dE_OK 10.0 (limit 10.0%), worst mean 0.8133; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_cull_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 52.3319% of pixels change by more than dE_OK 2 (least: point_moved/CullPoint; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_cull_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0042, worst over-threshold 0.0096%, lowest identical pixels 98.6036% (outside the 3 px shadow-edge band); band: worst 3.1197% over dE_OK 10.0 (limit 10.0%), worst mean 1.1316; 6318 p… |
| `parity.s2r.lit_s2r_cull_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0414, worst over-threshold 0.0096%, lowest identical pixels 79.437% (outside the 3 px shadow-edge band); band: worst 3.1144% over dE_OK 10.0 (limit 10.0%), worst mean 1.1703; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_cull_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_cull_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.008, worst over-threshold 0.0098%, lowest identical pixels 95.9567% (outside the 3 px shadow-edge band); band: worst 2.0798% over dE_OK 10.0 (limit 10.0%), worst mean 0.7312; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_cull_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0446, worst over-threshold 0.0055%, lowest identical pixels 77.2739% (outside the 3 px shadow-edge band); band: worst 1.2145% over dE_OK 10.0 (limit 10.0%), worst mean 0.8133; 6318 pixels of stock-material objects left out |
| `parity.s2r.lit_s2r_orthoshadow_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadow_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0709% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthoshadow_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthoshadow_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthoshadow_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8268% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_orthoshadow_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadow_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0705% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthoshadow_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthoshadow_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthoshadow_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8263% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0709% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8268% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0705% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8263% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_toon_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_toon_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0189, worst over-threshold 0.0214%, lowest identical pixels 93.7664% |
| `parity.s2r.lit_s2r_toon_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0491, worst over-threshold 0.0214%, lowest identical pixels 77.5845% |
| `parity.s2r.lit_s2r_toon_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_toon_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0227, worst over-threshold 0.0206%, lowest identical pixels 91.581% |
| `parity.s2r.lit_s2r_toon_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0402, worst over-threshold 0.0%, lowest identical pixels 78.5728% |
| `parity.s2r.lit_s2r_toon_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_toon_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0189, worst over-threshold 0.0214%, lowest identical pixels 93.7664% |
| `parity.s2r.lit_s2r_toon_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0491, worst over-threshold 0.0214%, lowest identical pixels 77.5833% |
| `parity.s2r.lit_s2r_toon_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_toon_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0227, worst over-threshold 0.0206%, lowest identical pixels 91.581% |
| `parity.s2r.lit_s2r_toon_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0402, worst over-threshold 0.0%, lowest identical pixels 78.5717% |
| `c18.identity_ortho_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.identity_ortho_forward.exported_camera` | PASS | authored clip [2.0, 20.0], lens shift [0.2, -0.1], scale 14.0; settings D16 on, D17 on, no Goo-node materials (stock export expected): exported near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]; expected -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375]; stock Armory -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375] |
| `c18.identity_ortho_forward.stock_export` | PASS | stock Armory exports near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]: C18 as documented |
| `c18.identity_ortho_forward.export_notes` | PASS | the settings are on without Goo-node materials: the declined note: ['Fuzion: Correct Orthographic Clipping (C18) and Correct Orthographic Lens Shift (C18) are on, but this project has no Goo-node materials, so its orthographic cameras are exported as stock Armory exports them (C18 settings apply only to projects with Goo-node materials)'] |
| `c18.identity_ortho_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.identity_ortho_deferred.exported_camera` | PASS | authored clip [2.0, 20.0], lens shift [0.2, -0.1], scale 14.0; settings D16 on, D17 on, no Goo-node materials (stock export expected): exported near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]; expected -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375]; stock Armory -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375] |
| `c18.identity_ortho_deferred.stock_export` | PASS | stock Armory exports near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]: C18 as documented |
| `c18.identity_ortho_deferred.export_notes` | PASS | the settings are on without Goo-node materials: the declined note: ['Fuzion: Correct Orthographic Clipping (C18) and Correct Orthographic Lens Shift (C18) are on, but this project has no Goo-node materials, so its orthographic cameras are exported as stock Armory exports them (C18 settings apply only to projects with Goo-node materials)'] |
| `c18.lit_s2r_orthoclip_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoclip_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoclip_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoclip_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoclip_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoclip_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoclip_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoclip_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoclip_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoclip_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoclip_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoclip_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoclip_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoclip_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoshift_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshift_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, 0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0]; expected 2.0, 6.0, [-3.0, 7.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshift_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshift_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoshift_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-3, 7, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshift_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshift_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshift_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshift_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshift_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, -0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0]; expected 2.0, 6.0, [-7.0, 3.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshift_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshift_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoshift_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-7, 3, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshift_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoshift_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshift_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshiftonly_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0]; expected -4.0, 4.0, [-7.0, 3.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshiftonly_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshiftonly_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoshiftonly_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-7, 3, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshiftonly_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshiftonly_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshiftonly_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0]; expected -4.0, 4.0, [-3.0, 7.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshiftonly_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshiftonly_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoshiftonly_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-3, 7, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshiftonly_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshiftonly_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthooff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthooff_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthooff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthooff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthooff_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthooff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthooff_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthooff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthooff_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthooff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthooff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthooff_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthooff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthooff_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthoshadow_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadow_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadow_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoshadow_forward.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_forward.runtime_camera_krom` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadow_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadow_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoshadow_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_deferred.runtime_camera_krom` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadowoff_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 off, D17 off: exported near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]; expected -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadowoff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthoshadowoff_forward.runtime_camera_headless` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_forward.runtime_camera_krom` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadowoff_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 off, D17 off: exported near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]; expected -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadowoff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthoshadowoff_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_deferred.runtime_camera_krom` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoworld_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworld_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworld_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoworld_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoworld_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworld_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworld_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworld_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworld_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworld_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoworld_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoworld_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworld_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworld_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `parity.c18.lit_s2r_orthoclip_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoclip_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoclip_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_forward.empty_krom` | PASS | authored: empty colour [56, 61, 73] (nearest panel colour: C18_Ground, dE_OK 29.89; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 61, 73… |
| `parity.c18.lit_s2r_orthoclip_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoclip_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.126, worst over-threshold 0.0%, lowest identical pixels 15.6311%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoclip_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.126, worst over-threshold 0.0%, lowest identical pixels 15.6311%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoclip_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoclip_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_deferred.empty_krom` | PASS | authored: empty colour [0, 0, 0] (nearest panel colour: C18_Pit, dE_OK 64.78; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [0, 0, 0] (neares… |
| `parity.c18.lit_s2r_orthoclip_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoclip_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.126, worst over-threshold 0.0%, lowest identical pixels 15.6311%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoclip_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.126, worst over-threshold 0.0%, lowest identical pixels 15.6311%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 28.5213, 'sun_turned': 28.5213, 'camera_forward': 87.252}, 'other box': {'authored': 24.762, 'sun_turned': 24.762, 'camera_forward': 26.9844}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshift_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoshift_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_forward.empty_krom` | PASS | authored: empty colour [56, 61, 73] (nearest panel colour: C18_Ground, dE_OK 29.89; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 61, 73… |
| `parity.c18.lit_s2r_orthoshift_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoshift_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.132, worst over-threshold 0.0%, lowest identical pixels 11.5616%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoshift_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.132, worst over-threshold 0.0%, lowest identical pixels 11.5616%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.8302, 'sun_turned': 29.8302, 'camera_forward': 83.7402}, 'other box': {'authored': 27.9278, 'sun_turned': 27.9278, 'camera_forward': 34.0858}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshift_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoshift_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_deferred.empty_krom` | PASS | authored: empty colour [0, 0, 0] (nearest panel colour: C18_Pit, dE_OK 64.78; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [0, 0, 0] (neares… |
| `parity.c18.lit_s2r_orthoshift_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoshift_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1264, worst over-threshold 0.0%, lowest identical pixels 15.3387%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoshift_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.1264, worst over-threshold 0.0%, lowest identical pixels 15.3387%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 30.0488, 'sun_turned': 30.0488, 'camera_forward': 85.7246}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 51282 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthoshiftonly_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 51282 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.empty_krom` | PASS | authored: empty colour [56, 61, 73] (nearest panel colour: C18_Ground, dE_OK 29.89; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5852 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 61, … |
| `parity.c18.lit_s2r_orthoshiftonly_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoshiftonly_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1299, worst over-threshold 0.0%, lowest identical pixels 13.0222%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 13860 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoshiftonly_forward.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 15.7734, 'sun_turned': 15.7734, 'camera_forward': 4.8828}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 6.2238, worst over-threshold 28.8483%, lowest identical pixels 0.0%; 21777… |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 28.0548, 'sun_turned': 28.0548, 'camera_forward': 85.5156}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 59607 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 59607 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.empty_krom` | PASS | authored: empty colour [0, 0, 0] (nearest panel colour: C18_Ground, dE_OK 65.8; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [0, 0, 0] (ne… |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1289, worst over-threshold 0.0%, lowest identical pixels 13.659%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 21637 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 13.5704, 'sun_turned': 13.5704, 'camera_forward': 8.8085}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 10.6512, worst over-threshold 41.8831%, lowest identical pixels 0.0%; 2070… |
| `parity.c18.lit_s2r_orthooff_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthooff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthooff_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_forward.empty_krom` | PASS | authored: empty colour [56, 61, 73] (nearest panel colour: C18_Ground, dE_OK 29.89; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 61, … |
| `parity.c18.lit_s2r_orthooff_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthooff_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1289, worst over-threshold 0.0%, lowest identical pixels 13.659%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 21637 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthooff_forward.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes and centred box; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 28.1368, 'sun_turned': 28.1368, 'camera_forward': 19.5625}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 21.2418, worst over-threshold 76.5517%, lowest identical … |
| `parity.c18.lit_s2r_orthooff_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthooff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthooff_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_deferred.empty_krom` | PASS | authored: empty colour [0, 0, 0] (nearest panel colour: C18_Ground, dE_OK 65.8; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [0, 0, 0] (ne… |
| `parity.c18.lit_s2r_orthooff_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c18.lit_s2r_orthooff_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1299, worst over-threshold 0.0%, lowest identical pixels 13.0222%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 13860 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c18.lit_s2r_orthooff_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes and centred box; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 22.9279, 'sun_turned': 22.9279, 'camera_forward': 5.8125}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 11.1797, worst over-threshold 43.7581%, lowest identical p… |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_krom` | PASS | D16 on vs off (krom): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_krom` | PASS | D16 on vs off (krom): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthoworld_forward.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view and the forward path never clears colour \| authored: dome 1328 px (158 over panels), world colour 1328 px; sun_turned: dome 1328 px (158 over panels), world colour 1328 px, 20288 of 20288 other empty px hold the previous frame; camera_forward: dome 24655 px (3393 over panels), world colour 24655 p… |
| `c20.lit_s2r_orthoworld_deferred.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view \| authored: dome 1170 px (0 over panels), world colour 1170 px; sun_turned: dome 1170 px (0 over panels), world colour 1170 px; camera_forward: dome 21262 px (0 over panels), world colour 21262 px |
| `parity.goo_settings.lit_s2r_atlas_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_cull_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_cull_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_lights_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_lights_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_many_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_many_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_mix_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_mix_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoclip_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoclip_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthooff_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthooff_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshadow_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshadow_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshadowoff_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshadowoff_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshift_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshift_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshiftonly_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoshiftonly_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_point_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_point_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_principled_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_rig_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_shadowpoint_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_shadows_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_shadowspot_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.shadow_cascade_size, eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, light.shadow_cascade_count, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch tha… |
| `parity.goo_settings.lit_s2r_spot_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_spot_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_sun_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_sun_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_toon_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_toon_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.states` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.transfer` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.twirl` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `sdk.fuzion_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.stock_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.previous_fuzion_unchanged` | PASS | 15403 files: paths, sizes and mtimes unchanged; git status clean |
| `sdk.original_unchanged` | PASS | 14180 files: paths, sizes and mtimes unchanged |
