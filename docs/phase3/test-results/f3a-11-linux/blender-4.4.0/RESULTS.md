# Fuzion regression results - blender-4.4.0

- Date (UTC): 2026-12-18T07:21:17+00:00
- Blender build: 4.4.0 (no Goo Engine nodes)
- Stock SDK copy: /tmp/claude-0/s/417775232687/scratchpad/f3a11/full3-44/stock-sdk
- Test code: Fuzion checkout b3ab4547a1f997012d766a9ea7ce6dac932e6db6-dirty
- Fuzion SDK: /tmp/claude-0/s/417775232687/scratchpad/fuzion-sdk-f3a (built from Fuzion commit b3ab4547a1f997012d766a9ea7ce6dac932e6db6-dirty)
- Phases: gameplay_forward, gameplay_deferred, gameplay_binary, materials, npr_twirl, lit_transfer, lit_states, perf_lights_1, perf_lights_4, perf_lights_16, perf_cull_off, perf_cull_on, perf_cull_stockshadow, perf_world_ortho_plain_forward_off, perf_world_ortho_plain_forward_on, perf_world_ortho_plain_deferred_off, perf_world_ortho_plain_deferred_on, perf_world_ortho_sky_forward_off, perf_world_ortho_sky_forward_on, perf_world_ortho_sky_deferred_off, perf_world_ortho_sky_deferred_on, perf_world_persp_sky_forward_off, perf_world_persp_sky_forward_on, perf_world_persp_sky_deferred_off, perf_world_persp_sky_deferred_on, identity_sun_forward, identity_sun_deferred, identity_point_forward, identity_point_deferred, identity_spot_forward, identity_spot_deferred, identity_points_forward, identity_points_deferred, identity_atlas_forward, identity_atlas_deferred, identity_many_forward, identity_many_deferred, identity_ortho_forward, identity_ortho_deferred, identity_toon_forward, identity_toon_deferred, identity_transparent_forward, identity_transparent_deferred, identity_groups_forward, identity_groups_deferred, lit_s2r_sun_forward, lit_s2r_sun_deferred, lit_s2r_point_forward, lit_s2r_point_deferred, lit_s2r_spot_forward, lit_s2r_spot_deferred, lit_s2r_lights_forward, lit_s2r_lights_deferred, lit_s2r_shadows_forward, lit_s2r_atlas_deferred, lit_s2r_shadowspot_forward, lit_s2r_shadowpoint_deferred, lit_s2r_rig_forward, lit_s2r_mix_forward, lit_s2r_mix_deferred, lit_s2r_principled_forward, lit_s2r_many_forward, lit_s2r_many_deferred, lit_s2r_cull_forward, lit_s2r_cull_deferred, lit_s2r_orthoclip_forward, lit_s2r_orthoclip_deferred, lit_s2r_orthoshift_forward, lit_s2r_orthoshift_deferred, lit_s2r_orthoshiftonly_forward, lit_s2r_orthoshiftonly_deferred, lit_s2r_orthooff_forward, lit_s2r_orthooff_deferred, lit_s2r_orthoshadow_forward, lit_s2r_orthoshadow_deferred, lit_s2r_orthoshadowoff_forward, lit_s2r_orthoshadowoff_deferred, lit_s2r_orthoworld_forward, lit_s2r_orthoworld_deferred, lit_s2r_orthoworldshift_forward, lit_s2r_orthoworldshift_deferred, lit_s2r_orthoworldshiftonly_forward, lit_s2r_orthoworldshiftonly_deferred, lit_s2r_orthoworldoff_forward, lit_s2r_orthoworldoff_deferred, lit_s2r_toon_forward, lit_s2r_toon_deferred, lit_s2r_orthofill_forward, lit_s2r_orthofill_deferred, lit_s2r_orthofillshift_forward, lit_s2r_orthofillshift_deferred, lit_s2r_orthofillshiftonly_forward, lit_s2r_orthofillshiftonly_deferred, lit_s2r_orthofilloff_forward, lit_s2r_orthofilloff_deferred, lit_s2r_orthofilltransparent_forward, lit_s2r_orthofilltransparent_deferred, lit_s2r_orthosky_forward, lit_s2r_orthosky_deferred, lit_s2r_orthoenv_forward, lit_s2r_orthoenv_deferred, lit_s2r_orthoenvoff_forward, lit_s2r_orthoenvoff_deferred, lit_s2r_orthofillpost_forward, lit_s2r_orthofillpost_deferred, lit_s2r_orthofillshadow_forward, lit_s2r_orthofillshadow_deferred, lit_s2r_info_forward, lit_s2r_info_deferred, lit_s2r_infospot_forward, lit_s2r_infospot_deferred, lit_s2r_infowindow_forward, lit_s2r_infowindow_deferred, lit_s2r_infodim_forward, lit_s2r_infodim_deferred, lit_s2r_infomany_forward, lit_s2r_infomany_deferred, lit_s2r_infogroups_forward, lit_s2r_infogroups_deferred, lit_s2r_inforig_forward, lit_s2r_infoenv_forward, perf_info_1_forward_info, perf_info_1_forward_s2r, perf_info_1_deferred_info, perf_info_1_deferred_s2r, perf_info_4_forward_info, perf_info_4_forward_s2r, perf_info_4_deferred_info, perf_info_4_deferred_s2r, perf_info_16_forward_info, perf_info_16_forward_s2r, perf_info_16_deferred_info, perf_info_16_deferred_s2r, info_fallback_forward, info_fallback_deferred, perf_info_1_forward_groups, perf_info_1_deferred_groups, perf_info_4_forward_groups, perf_info_4_deferred_groups, perf_info_16_forward_groups, perf_info_16_deferred_groups, info_session_b, info_session_c, groups_s2r_forward, groups_s2r_deferred, f3_cache, f3_control, f3_changes_json, f3_changes_binary, f3_live, f3_batch_fresh, f3_batch_cached, f3_batch_control, f3_batch_clean, f3_nested, f3_perf_groups, f3_perf_goofree; target krom; compile True; run False; headless True (stand-in shader/image tools); world probes off; cmft OpenCL off (--cmft-opencl-off, D21 option a)
- Totals: **4384 passed, 0 failed, 152 skipped, 73 expected failures (known stock defects), 111 informational**
- Failures on the Fuzion SDK: **0**; on the stock reference: 0 (XFAIL = the stock copy shows a documented defect that Fuzion fixes)

| Test | Result | Detail |
|---|---|---|
| `unit.ArmPackReader.test_mixed_arrays_and_errors` | PASS |  |
| `unit.ArmPackReader.test_typed_arrays_and_scalars` | PASS |  |
| `unit.C12Patch.test_patch_restores_the_frame_and_adds_lines_only` | PASS |  |
| `unit.C18Blender.test_against_blender` | SKIP | needs Blender: run_tests.py --blender, or Blender as a Python module (bpy) |
| `unit.C18Hook.test_default_off` | PASS |  |
| `unit.C18Hook.test_goo_free_project_is_stock_and_says_so_once` | PASS |  |
| `unit.C18Hook.test_goo_node_project_is_corrected_and_logged` | PASS |  |
| `unit.C18Maths.test_corrected_values_are_blenders` | PASS |  |
| `unit.C18Maths.test_each_setting_alone` | PASS |  |
| `unit.C18Maths.test_notes_name_the_settings` | PASS |  |
| `unit.C18Maths.test_settings_read_from_the_project_world` | PASS |  |
| `unit.C18Maths.test_stock_values_are_the_documented_defect` | PASS |  |
| `unit.C20Fill.test_default_off` | PASS |  |
| `unit.C20Fill.test_goo_free_project_is_stock_and_says_so_once` | PASS |  |
| `unit.C20Fill.test_goo_node_project_with_the_world_background` | PASS |  |
| `unit.C20Fill.test_needs_the_world_background` | PASS |  |
| `unit.C20Fill.test_no_orthographic_camera_no_world_pass` | PASS |  |
| `unit.C20Fill.test_ortho_context` | PASS |  |
| `unit.C20Fill.test_patch_0016` | PASS |  |
| `unit.C20Fill.test_unknown_world_output_keeps_the_dome` | PASS |  |
| `unit.C20Fill.test_vertex_shader` | PASS |  |
| `unit.C20OpenView.test_env_cells` | PASS |  |
| `unit.C20OpenView.test_negative_controls` | PASS |  |
| `unit.C20OpenView.test_the_world_pass_and_the_perspective_dome_pass` | PASS |  |
| `unit.C20Post.test_check_reads_the_reports` | PASS |  |
| `unit.C20Post.test_negative_controls` | PASS |  |
| `unit.C20Post.test_vignette_factor` | PASS |  |
| `unit.C20Post.test_vignetted_capture_passes` | PASS |  |
| `unit.C20SkyDome.test_check_c20_confirms_the_documented_behaviour` | PASS |  |
| `unit.C20SkyDome.test_check_c20_fails_when_the_behaviour_changes` | PASS |  |
| `unit.C20SkyDome.test_coverage_scenes_use_the_clear_background` | PASS |  |
| `unit.C20SkyDome.test_dome_mesh_is_a_unit_sphere` | PASS |  |
| `unit.C20SkyDome.test_export_only_phases_need_no_runtime_records` | PASS |  |
| `unit.C20SkyDome.test_prediction_matches_the_windows_captures` | PASS |  |
| `unit.C20WindowsRound2.test_c23_missing_only` | PASS |  |
| `unit.C20WindowsRound2.test_check_c23` | PASS |  |
| `unit.C20WindowsRound2.test_compiled_inc_crlf` | PASS |  |
| `unit.C20WindowsRound2.test_env_fixture_check` | PASS |  |
| `unit.C20WindowsRound2.test_frame_captured_verdict` | PASS |  |
| `unit.C20WindowsRound2.test_goo_declared_world` | PASS |  |
| `unit.C20WindowsRound2.test_h7_explains_the_windows_colours` | PASS |  |
| `unit.C20WindowsRound2.test_hdr_radiance_mips_are_never_explained` | PASS |  |
| `unit.C20WindowsRound2.test_opencl_off_requires_byte_identity` | PASS |  |
| `unit.C20WindowsRound2.test_rgbe_cells_round_trip_exactly` | PASS |  |
| `unit.C20WindowsRound2.test_rgbe_decode_rule_and_odd_widths` | PASS |  |
| `unit.C20WindowsRound2.test_state_image_verdict` | PASS |  |
| `unit.C27Compare.test_a6_allows_only_recognised_duplicates_in_the_first_cached_export` | PASS |  |
| `unit.C27Compare.test_c27_a_and_b_json_and_armpack` | PASS |  |
| `unit.C27Compare.test_c27_c_orphan_needs_every_condition` | PASS |  |
| `unit.C27Compare.test_identical_exports` | PASS |  |
| `unit.C27Compare.test_negative_cases` | PASS |  |
| `unit.C27Compare.test_negative_controls_on_a_synthetic_pair` | PASS |  |
| `unit.C27Compare.test_previous_stale_steps_are_still_rejected` | PASS |  |
| `unit.C27Compare.test_records_keep_raw_identity_apart` | PASS |  |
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
| `unit.D21CmftMode.test_mode_recorded_in_every_export` | PASS |  |
| `unit.D21CmftMode.test_radiance_maps_reproducible` | PASS |  |
| `unit.EnvmapCmftJitter.test_coding_and_size_changes_are_rejected` | PASS |  |
| `unit.EnvmapCmftJitter.test_documented_blind_spot` | PASS |  |
| `unit.EnvmapCmftJitter.test_generator_identity` | PASS |  |
| `unit.EnvmapCmftJitter.test_identity_check_end_to_end` | PASS |  |
| `unit.EnvmapCmftJitter.test_meaningful_changes_are_rejected` | PASS |  |
| `unit.EnvmapCmftJitter.test_patch_hunks_counts_lines` | PASS |  |
| `unit.EnvmapCmftJitter.test_preconditions` | PASS |  |
| `unit.EnvmapCmftJitter.test_real_windows_jitter_is_accepted` | PASS |  |
| `unit.EnvmapCmftJitter.test_synthetic_face_jitter_is_accepted` | PASS |  |
| `unit.EnvmapMetadata.test_comment_only_difference_is_explained` | PASS |  |
| `unit.EnvmapMetadata.test_image_difference_is_not_explained` | PASS |  |
| `unit.EnvmapMetadata.test_session_exports_allow_only_stamp_fields` | PASS |  |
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
| `unit.F3AcceptanceGaps.test_a4_change_case_without_a_change_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_duplicated_step_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_fixture_not_recorded_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_incomplete_comparison_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_missing_step_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_no_change_case_that_records_changes_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_one_format_missing_fails` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_unexpected_or_reordered_steps_fail` | PASS |  |
| `unit.F3AcceptanceGaps.test_a4_valid_records_pass` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_duplicate_set_differs_in_the_second_export_only` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_duplicate_set_shrinks_on_the_third_export` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_duplicated_step_is_rejected` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_each_cached_export_needs_an_equivalent_comparison` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_first_export_allowance_needs_a_verified_comparison` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_incomplete_comparison_record` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_missing_comparison_in_the_last_repeated_export` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_unexpected_asset_in_the_second_cached_export` | PASS |  |
| `unit.F3AcceptanceGaps.test_a6_valid_records_pass` | PASS |  |
| `unit.F3Key.test_bit_shift_changes_named_but_not_default_only` | PASS |  |
| `unit.F3Key.test_deep_and_repeated_groups_without_shader_info_are_not_walked` | PASS |  |
| `unit.F3Key.test_determinism_across_sessions_and_orders` | PASS |  |
| `unit.F3Key.test_empty_key_cases` | PASS |  |
| `unit.F3Key.test_flips_in_both_directions` | PASS |  |
| `unit.F3Key.test_group_recache` | PASS |  |
| `unit.F3Key.test_group_that_contains_itself` | PASS |  |
| `unit.F3Key.test_hooks_registered` | PASS |  |
| `unit.F3Key.test_key_format_and_set_outputs` | PASS |  |
| `unit.F3Key.test_patch_functions` | PASS |  |
| `unit.F3Key.test_patch_scope` | PASS |  |
| `unit.F3Key.test_stored_group_key` | PASS |  |
| `unit.F3Key.test_structural_paths` | PASS |  |
| `unit.F3Key.test_swapping_two_instances_sets_changes_the_key` | PASS |  |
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
| `unit.LightGroups.test_bit_encoding_of_the_windows_build` | PASS |  |
| `unit.LightGroups.test_canonical_order_is_by_code_point` | PASS |  |
| `unit.LightGroups.test_excluded_lights` | PASS |  |
| `unit.LightGroups.test_exports_identical_across_session_numberings` | PASS |  |
| `unit.LightGroups.test_gpu_fz_in_groups` | PASS |  |
| `unit.LightGroups.test_group_values_as_json_and_armpack` | PASS |  |
| `unit.LightGroups.test_light_and_owner_sets` | PASS |  |
| `unit.LightGroups.test_m3_warning_names_material_lights_and_kind` | PASS |  |
| `unit.LightGroups.test_meet_and_halves` | PASS |  |
| `unit.LightGroups.test_more_than_127_names_follow_goos_rule` | PASS |  |
| `unit.LightGroups.test_stale_bits_need_both_properties` | PASS |  |
| `unit.LightGroups.test_stale_bits_warn_with_the_cause` | PASS |  |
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
| `unit.LitNodeHooks.test_group_fields_only_with_a_shader_info_node` | PASS |  |
| `unit.LitNodeHooks.test_lit_project_gets_goo_values` | PASS |  |
| `unit.LitNodeHooks.test_max_lights_only_for_lit_projects` | PASS |  |
| `unit.LitNodeHooks.test_project_light_group_messages_once` | PASS |  |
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
| `unit.ShaderInfoChecks.test_every_goo_rule_changes_a_fixture_state` | PASS |  |
| `unit.ShaderInfoChecks.test_group_fields_only` | PASS |  |
| `unit.ShaderInfoChecks.test_infogroups_solo_states_and_the_unseen_light` | PASS |  |
| `unit.ShaderInfoChecks.test_material_entries_only` | PASS |  |
| `unit.ShaderInfoChecks.test_perf_info_cost` | PASS |  |
| `unit.ShaderInfoChecks.test_phase_lists` | PASS |  |
| `unit.ShaderInfoChecks.test_reference_is_deterministic_and_bounded` | PASS |  |
| `unit.ShaderInfoChecks.test_self_shadows_twin_comparison_is_narrow` | PASS |  |
| `unit.ShaderInfoChecks.test_toon_check_accepts_the_reference_and_catches_swapped_stops` | PASS |  |
| `unit.ShaderInfoLibrary.test_added_once` | PASS |  |
| `unit.ShaderInfoLibrary.test_every_mode` | PASS |  |
| `unit.ShaderInfoLibrary.test_fz_direct_unchanged` | PASS |  |
| `unit.ShaderInfoLibrary.test_fz_shader_info_unchanged` | PASS |  |
| `unit.ShaderInfoLibrary.test_goo_terms` | PASS |  |
| `unit.ShaderInfoLibrary.test_grouped_added_once_with_fz_in_groups` | PASS |  |
| `unit.ShaderInfoLibrary.test_grouped_variant_every_mode` | PASS |  |
| `unit.ShaderInfoLibrary.test_grouped_variant_nesting` | PASS |  |
| `unit.ShaderInfoLibrary.test_shadow_lookups_match_fz_direct` | PASS |  |
| `unit.ShaderInfoParser.test_a_light_outside_the_light_set_uses_the_grouped_call` | PASS |  |
| `unit.ShaderInfoParser.test_a_light_outside_the_shadow_set_only` | PASS |  |
| `unit.ShaderInfoParser.test_ambient_alone_adds_no_light_loop` | PASS |  |
| `unit.ShaderInfoParser.test_ambient_lighting_ignores_light_groups` | PASS |  |
| `unit.ShaderInfoParser.test_every_light_in_the_node_groups_keeps_gate_2a` | PASS |  |
| `unit.ShaderInfoParser.test_fallback_scene_named_group_light` | PASS |  |
| `unit.ShaderInfoParser.test_ignore_default_group_shadows` | PASS |  |
| `unit.ShaderInfoParser.test_linked_inputs` | PASS |  |
| `unit.ShaderInfoParser.test_one_loop_for_the_three_loop_outputs` | PASS |  |
| `unit.ShaderInfoParser.test_self_shadows_fallback_warns_once` | PASS |  |
| `unit.ShaderInfoParser.test_shadow_id_warns_for_cast_shadows_only` | PASS |  |
| `unit.ShaderInfoParser.test_stand_in_without_goo_properties_is_the_default_group` | PASS |  |
| `unit.ShaderInfoParser.test_stored_bits_are_never_used_for_shading` | PASS |  |
| `unit.ShaderInfoParser.test_two_nodes_two_loops` | PASS |  |
| `unit.ShaderInfoParser.test_unknown_output` | PASS |  |
| `unit.ShaderInfoParser.test_unlit_contexts` | PASS |  |
| `unit.ShaderInfoParser.test_use_own_light_groups_replace_the_material_groups` | PASS |  |
| `unit.ShaderInfoParser.test_warnings_again_in_the_next_export` | PASS |  |
| `unit.ShaderInfoParser.test_windows_run_1_scene_keeps_gate_2a_without_messages` | PASS |  |
| `unit.ShaderText.test_context_data_and_missing_files` | PASS |  |
| `unit.ShaderText.test_identity_check_explains_only_shared_names` | PASS |  |
| `unit.ShaderText.test_previous_sdk_materials_merged_shader_file` | PASS |  |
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
| `sdk.fuzion_built_from_these_patches` | PASS | 17 patches match sdk/patches |
| `sdk.fuzion_extension_current` | PASS | armory/blender/fuzion_armory matches engine/fuzion_armory |
| `sdk.fuzion_runtime_sources_current` | PASS | armory/Sources/fuzion matches engine/Sources/fuzion |
| `sdk.c18_hook_only_for_scene_ortho_cameras` | PASS | export_camera calls the hook once, after extract_ortho in its orthographic branch; the perspective branch and create_default_camera (the viewport camera) do not |
| `sdk.previous_fuzion_intact_before_run` | PASS | git status clean; toolchain files present |
| `export.fuzion.gameplay_forward` | PASS |  |
| `export.fuzion.gameplay_forward.references_complete` | PASS | 62 references, all present |
| `export.fuzion.gameplay_deferred` | PASS |  |
| `export.fuzion.gameplay_deferred.references_complete` | PASS | 66 references, all present |
| `export.fuzion.gameplay_binary` | PASS |  |
| `export.fuzion.gameplay_binary.references_complete` | PASS | 62 references, all present |
| `export.fuzion.materials` | PASS |  |
| `export.fuzion.materials.references_complete` | PASS | 600 references, all present |
| `export.fuzion.npr_twirl` | PASS |  |
| `export.fuzion.npr_twirl.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_transfer` | PASS |  |
| `export.fuzion.lit_transfer.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_states` | PASS |  |
| `export.fuzion.lit_states.references_complete` | PASS | 43 references, all present |
| `export.fuzion.perf_lights_1` | PASS |  |
| `export.fuzion.perf_lights_1.references_complete` | PASS | 62 references, all present |
| `export.fuzion.perf_lights_4` | PASS |  |
| `export.fuzion.perf_lights_4.references_complete` | PASS | 62 references, all present |
| `export.fuzion.perf_lights_16` | PASS |  |
| `export.fuzion.perf_lights_16.references_complete` | PASS | 62 references, all present |
| `export.fuzion.perf_cull_off` | PASS |  |
| `export.fuzion.perf_cull_off.references_complete` | PASS | 78 references, all present |
| `export.fuzion.perf_cull_on` | PASS |  |
| `export.fuzion.perf_cull_on.references_complete` | PASS | 78 references, all present |
| `export.fuzion.perf_cull_stockshadow` | PASS |  |
| `export.fuzion.perf_cull_stockshadow.references_complete` | PASS | 78 references, all present |
| `export.fuzion.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_forward_off.references_complete` | PASS | 38 references, all present |
| `export.fuzion.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_forward_on.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.fuzion.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_forward_on.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_world_persp_sky_forward_off` | PASS |  |
| `export.fuzion.perf_world_persp_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.fuzion.perf_world_persp_sky_forward_on` | PASS |  |
| `export.fuzion.perf_world_persp_sky_forward_on.references_complete` | PASS | 38 references, all present |
| `export.fuzion.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.fuzion.perf_world_persp_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.fuzion.perf_world_persp_sky_deferred_on.references_complete` | PASS | 42 references, all present |
| `export.fuzion.identity_sun_forward` | PASS |  |
| `export.fuzion.identity_sun_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_sun_deferred` | PASS |  |
| `export.fuzion.identity_sun_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_point_forward` | PASS |  |
| `export.fuzion.identity_point_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_point_deferred` | PASS |  |
| `export.fuzion.identity_point_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_spot_forward` | PASS |  |
| `export.fuzion.identity_spot_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_spot_deferred` | PASS |  |
| `export.fuzion.identity_spot_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_points_forward` | PASS |  |
| `export.fuzion.identity_points_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_points_deferred` | PASS |  |
| `export.fuzion.identity_points_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_atlas_forward` | PASS |  |
| `export.fuzion.identity_atlas_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_atlas_deferred` | PASS |  |
| `export.fuzion.identity_atlas_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_many_forward` | PASS |  |
| `export.fuzion.identity_many_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_many_deferred` | PASS |  |
| `export.fuzion.identity_many_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_ortho_forward` | PASS |  |
| `export.fuzion.identity_ortho_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_ortho_deferred` | PASS |  |
| `export.fuzion.identity_ortho_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_toon_forward` | PASS |  |
| `export.fuzion.identity_toon_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.identity_toon_deferred` | PASS |  |
| `export.fuzion.identity_toon_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.identity_transparent_forward` | PASS |  |
| `export.fuzion.identity_transparent_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.identity_transparent_deferred` | PASS |  |
| `export.fuzion.identity_transparent_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.identity_groups_forward` | PASS |  |
| `export.fuzion.identity_groups_forward.references_complete` | PASS | 40 references, all present |
| `export.fuzion.identity_groups_deferred` | PASS |  |
| `export.fuzion.identity_groups_deferred.references_complete` | PASS | 44 references, all present |
| `export.fuzion.lit_s2r_sun_forward` | PASS |  |
| `export.fuzion.lit_s2r_sun_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_sun_deferred` | PASS |  |
| `export.fuzion.lit_s2r_sun_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_point_forward` | PASS |  |
| `export.fuzion.lit_s2r_point_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_point_deferred` | PASS |  |
| `export.fuzion.lit_s2r_point_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_spot_forward` | PASS |  |
| `export.fuzion.lit_s2r_spot_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_spot_deferred` | PASS |  |
| `export.fuzion.lit_s2r_spot_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_lights_forward` | PASS |  |
| `export.fuzion.lit_s2r_lights_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_lights_deferred` | PASS |  |
| `export.fuzion.lit_s2r_lights_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_shadows_forward` | PASS |  |
| `export.fuzion.lit_s2r_shadows_forward.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_atlas_deferred` | PASS |  |
| `export.fuzion.lit_s2r_atlas_deferred.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_shadowspot_forward` | PASS |  |
| `export.fuzion.lit_s2r_shadowspot_forward.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.fuzion.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_rig_forward` | PASS |  |
| `export.fuzion.lit_s2r_rig_forward.references_complete` | PASS | 17 references, all present |
| `export.fuzion.lit_s2r_mix_forward` | PASS |  |
| `export.fuzion.lit_s2r_mix_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_mix_deferred` | PASS |  |
| `export.fuzion.lit_s2r_mix_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_principled_forward` | PASS |  |
| `export.fuzion.lit_s2r_principled_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_many_forward` | PASS |  |
| `export.fuzion.lit_s2r_many_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_many_deferred` | PASS |  |
| `export.fuzion.lit_s2r_many_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_cull_forward` | PASS |  |
| `export.fuzion.lit_s2r_cull_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_cull_deferred` | PASS |  |
| `export.fuzion.lit_s2r_cull_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoclip_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoclip_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoclip_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshift_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshift_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthooff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthooff_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthooff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthooff_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadow_forward.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_orthoworld_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworld_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworld_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_toon_forward` | PASS |  |
| `export.fuzion.lit_s2r_toon_forward.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_toon_deferred` | PASS |  |
| `export.fuzion.lit_s2r_toon_deferred.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_orthofill_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofill_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofill_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofill_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshift_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofilloff_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthosky_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthosky_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthosky_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthosky_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthoenv_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoenv_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoenv_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillpost_forward.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 22 references, all present |
| `export.fuzion.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_info_forward` | PASS |  |
| `export.fuzion.lit_s2r_info_forward.references_complete` | PASS | 60 references, all present |
| `export.fuzion.lit_s2r_info_deferred` | PASS |  |
| `export.fuzion.lit_s2r_info_deferred.references_complete` | PASS | 64 references, all present |
| `export.fuzion.lit_s2r_infospot_forward` | PASS |  |
| `export.fuzion.lit_s2r_infospot_forward.references_complete` | PASS | 60 references, all present |
| `export.fuzion.lit_s2r_infospot_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infospot_deferred.references_complete` | PASS | 64 references, all present |
| `export.fuzion.lit_s2r_infowindow_forward` | PASS |  |
| `export.fuzion.lit_s2r_infowindow_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_infowindow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infowindow_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_infodim_forward` | PASS |  |
| `export.fuzion.lit_s2r_infodim_forward.references_complete` | PASS | 60 references, all present |
| `export.fuzion.lit_s2r_infodim_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infodim_deferred.references_complete` | PASS | 64 references, all present |
| `export.fuzion.lit_s2r_infomany_forward` | PASS |  |
| `export.fuzion.lit_s2r_infomany_forward.references_complete` | PASS | 14 references, all present |
| `export.fuzion.lit_s2r_infomany_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infomany_deferred.references_complete` | PASS | 18 references, all present |
| `export.fuzion.lit_s2r_infogroups_forward` | PASS |  |
| `export.fuzion.lit_s2r_infogroups_forward.references_complete` | PASS | 139 references, all present |
| `export.fuzion.lit_s2r_infogroups_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infogroups_deferred.references_complete` | PASS | 143 references, all present |
| `export.fuzion.lit_s2r_inforig_forward` | PASS |  |
| `export.fuzion.lit_s2r_inforig_forward.references_complete` | PASS | 17 references, all present |
| `export.fuzion.lit_s2r_infoenv_forward` | PASS |  |
| `export.fuzion.lit_s2r_infoenv_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_1_forward_info` | PASS |  |
| `export.fuzion.perf_info_1_forward_info.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_1_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_1_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_1_deferred_info` | PASS |  |
| `export.fuzion.perf_info_1_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_1_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_1_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_4_forward_info` | PASS |  |
| `export.fuzion.perf_info_4_forward_info.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_4_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_4_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_4_deferred_info` | PASS |  |
| `export.fuzion.perf_info_4_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_4_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_4_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_16_forward_info` | PASS |  |
| `export.fuzion.perf_info_16_forward_info.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_16_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_16_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_16_deferred_info` | PASS |  |
| `export.fuzion.perf_info_16_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_16_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_16_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.fuzion.info_fallback_forward` | PASS |  |
| `export.fuzion.info_fallback_forward.references_complete` | PASS | 54 references, all present |
| `export.fuzion.info_fallback_deferred` | PASS |  |
| `export.fuzion.info_fallback_deferred.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_1_forward_groups` | PASS |  |
| `export.fuzion.perf_info_1_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_1_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_1_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_4_forward_groups` | PASS |  |
| `export.fuzion.perf_info_4_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_4_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_4_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.fuzion.perf_info_16_forward_groups` | PASS |  |
| `export.fuzion.perf_info_16_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.fuzion.perf_info_16_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_16_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.fuzion.info_session_b` | PASS |  |
| `export.fuzion.info_session_b.references_complete` | PASS | 139 references, all present |
| `export.fuzion.info_session_c` | PASS |  |
| `export.fuzion.info_session_c.references_complete` | PASS | 139 references, all present |
| `export.fuzion.groups_s2r_forward` | PASS |  |
| `export.fuzion.groups_s2r_forward.references_complete` | PASS | 24 references, all present |
| `export.fuzion.groups_s2r_deferred` | PASS |  |
| `export.fuzion.groups_s2r_deferred.references_complete` | PASS | 28 references, all present |
| `export.fuzion.f3_cache` | PASS |  |
| `export.fuzion.f3_cache.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_control` | PASS |  |
| `export.fuzion.f3_control.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_changes_json` | PASS |  |
| `export.fuzion.f3_changes_json.references_complete` | PASS | 163 references, all present |
| `export.fuzion.f3_changes_binary` | PASS |  |
| `export.fuzion.f3_changes_binary.references_complete` | PASS | 163 references, all present |
| `export.fuzion.f3_live` | PASS |  |
| `export.fuzion.f3_live.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_batch_fresh` | PASS |  |
| `export.fuzion.f3_batch_fresh.references_complete` | PASS | 34 references, all present |
| `export.fuzion.f3_batch_cached` | PASS |  |
| `export.fuzion.f3_batch_cached.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_batch_control` | PASS |  |
| `export.fuzion.f3_batch_control.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_batch_clean` | PASS |  |
| `export.fuzion.f3_batch_clean.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_nested` | PASS |  |
| `export.fuzion.f3_nested.references_complete` | PASS | 40 references, all present |
| `export.fuzion.f3_perf_groups` | PASS |  |
| `export.fuzion.f3_perf_groups.references_complete` | PASS | 139 references, all present |
| `export.fuzion.f3_perf_goofree` | PASS |  |
| `export.fuzion.f3_perf_goofree.references_complete` | PASS | 34 references, all present |
| `export.stock.gameplay_forward` | PASS |  |
| `export.stock.gameplay_forward.references_complete` | PASS | 62 references, all present |
| `export.stock.gameplay_deferred` | PASS |  |
| `export.stock.gameplay_deferred.references_complete` | PASS | 66 references, all present |
| `export.stock.gameplay_binary` | PASS |  |
| `export.stock.gameplay_binary.references_complete` | PASS | 62 references, all present |
| `export.stock.materials` | PASS |  |
| `export.stock.materials.references_complete` | PASS | 600 references, all present |
| `export.stock.npr_twirl` | PASS |  |
| `export.stock.npr_twirl.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_transfer` | PASS |  |
| `export.stock.lit_transfer.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_states` | PASS |  |
| `export.stock.lit_states.references_complete` | PASS | 43 references, all present |
| `export.stock.perf_lights_1` | PASS |  |
| `export.stock.perf_lights_1.references_complete` | PASS | 62 references, all present |
| `export.stock.perf_lights_4` | PASS |  |
| `export.stock.perf_lights_4.references_complete` | PASS | 62 references, all present |
| `export.stock.perf_lights_16` | PASS |  |
| `export.stock.perf_lights_16.references_complete` | PASS | 62 references, all present |
| `export.stock.perf_cull_off` | PASS |  |
| `export.stock.perf_cull_off.references_complete` | PASS | 78 references, all present |
| `export.stock.perf_cull_on` | PASS |  |
| `export.stock.perf_cull_on.references_complete` | PASS | 78 references, all present |
| `export.stock.perf_cull_stockshadow` | PASS |  |
| `export.stock.perf_cull_stockshadow.references_complete` | PASS | 78 references, all present |
| `export.stock.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.stock.perf_world_ortho_plain_forward_off.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.stock.perf_world_ortho_plain_forward_on.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.stock.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.stock.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.stock.perf_world_ortho_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.stock.perf_world_ortho_sky_forward_on.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.stock.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.stock.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_world_persp_sky_forward_off` | PASS |  |
| `export.stock.perf_world_persp_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_persp_sky_forward_on` | PASS |  |
| `export.stock.perf_world_persp_sky_forward_on.references_complete` | PASS | 38 references, all present |
| `export.stock.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.stock.perf_world_persp_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.stock.perf_world_persp_sky_deferred_on.references_complete` | PASS | 42 references, all present |
| `export.stock.identity_sun_forward` | PASS |  |
| `export.stock.identity_sun_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_sun_deferred` | PASS |  |
| `export.stock.identity_sun_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_point_forward` | PASS |  |
| `export.stock.identity_point_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_point_deferred` | PASS |  |
| `export.stock.identity_point_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_spot_forward` | PASS |  |
| `export.stock.identity_spot_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_spot_deferred` | PASS |  |
| `export.stock.identity_spot_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_points_forward` | PASS |  |
| `export.stock.identity_points_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_points_deferred` | PASS |  |
| `export.stock.identity_points_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_atlas_forward` | PASS |  |
| `export.stock.identity_atlas_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_atlas_deferred` | PASS |  |
| `export.stock.identity_atlas_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_many_forward` | PASS |  |
| `export.stock.identity_many_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_many_deferred` | PASS |  |
| `export.stock.identity_many_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_ortho_forward` | PASS |  |
| `export.stock.identity_ortho_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_ortho_deferred` | PASS |  |
| `export.stock.identity_ortho_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_toon_forward` | PASS |  |
| `export.stock.identity_toon_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.identity_toon_deferred` | PASS |  |
| `export.stock.identity_toon_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.identity_transparent_forward` | PASS |  |
| `export.stock.identity_transparent_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.identity_transparent_deferred` | PASS |  |
| `export.stock.identity_transparent_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.identity_groups_forward` | PASS |  |
| `export.stock.identity_groups_forward.references_complete` | PASS | 40 references, all present |
| `export.stock.identity_groups_deferred` | PASS |  |
| `export.stock.identity_groups_deferred.references_complete` | PASS | 44 references, all present |
| `export.stock.lit_s2r_sun_forward` | PASS |  |
| `export.stock.lit_s2r_sun_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_sun_deferred` | PASS |  |
| `export.stock.lit_s2r_sun_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_point_forward` | PASS |  |
| `export.stock.lit_s2r_point_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_point_deferred` | PASS |  |
| `export.stock.lit_s2r_point_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_spot_forward` | PASS |  |
| `export.stock.lit_s2r_spot_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_spot_deferred` | PASS |  |
| `export.stock.lit_s2r_spot_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_lights_forward` | PASS |  |
| `export.stock.lit_s2r_lights_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_lights_deferred` | PASS |  |
| `export.stock.lit_s2r_lights_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_shadows_forward` | PASS |  |
| `export.stock.lit_s2r_shadows_forward.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_atlas_deferred` | PASS |  |
| `export.stock.lit_s2r_atlas_deferred.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_shadowspot_forward` | PASS |  |
| `export.stock.lit_s2r_shadowspot_forward.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.stock.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_rig_forward` | PASS |  |
| `export.stock.lit_s2r_rig_forward.references_complete` | PASS | 17 references, all present |
| `export.stock.lit_s2r_mix_forward` | PASS |  |
| `export.stock.lit_s2r_mix_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_mix_deferred` | PASS |  |
| `export.stock.lit_s2r_mix_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_principled_forward` | PASS |  |
| `export.stock.lit_s2r_principled_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_many_forward` | PASS |  |
| `export.stock.lit_s2r_many_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_many_deferred` | PASS |  |
| `export.stock.lit_s2r_many_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_cull_forward` | PASS |  |
| `export.stock.lit_s2r_cull_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_cull_deferred` | PASS |  |
| `export.stock.lit_s2r_cull_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoclip_forward` | PASS |  |
| `export.stock.lit_s2r_orthoclip_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoclip_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshift_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshift_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthooff_forward` | PASS |  |
| `export.stock.lit_s2r_orthooff_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthooff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthooff_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshadow_forward.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_orthoworld_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworld_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworld_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_toon_forward` | PASS |  |
| `export.stock.lit_s2r_toon_forward.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_toon_deferred` | PASS |  |
| `export.stock.lit_s2r_toon_deferred.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_orthofill_forward` | PASS |  |
| `export.stock.lit_s2r_orthofill_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofill_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofill_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshift_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.stock.lit_s2r_orthofilloff_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.stock.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthosky_forward` | PASS |  |
| `export.stock.lit_s2r_orthosky_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthosky_deferred` | PASS |  |
| `export.stock.lit_s2r_orthosky_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoenv_forward` | PASS |  |
| `export.stock.lit_s2r_orthoenv_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoenv_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillpost_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 22 references, all present |
| `export.stock.lit_s2r_info_forward` | PASS |  |
| `export.stock.lit_s2r_info_forward.references_complete` | PASS | 60 references, all present |
| `export.stock.lit_s2r_info_deferred` | PASS |  |
| `export.stock.lit_s2r_info_deferred.references_complete` | PASS | 64 references, all present |
| `export.stock.lit_s2r_infospot_forward` | PASS |  |
| `export.stock.lit_s2r_infospot_forward.references_complete` | PASS | 60 references, all present |
| `export.stock.lit_s2r_infospot_deferred` | PASS |  |
| `export.stock.lit_s2r_infospot_deferred.references_complete` | PASS | 64 references, all present |
| `export.stock.lit_s2r_infowindow_forward` | PASS |  |
| `export.stock.lit_s2r_infowindow_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_infowindow_deferred` | PASS |  |
| `export.stock.lit_s2r_infowindow_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_infodim_forward` | PASS |  |
| `export.stock.lit_s2r_infodim_forward.references_complete` | PASS | 60 references, all present |
| `export.stock.lit_s2r_infodim_deferred` | PASS |  |
| `export.stock.lit_s2r_infodim_deferred.references_complete` | PASS | 64 references, all present |
| `export.stock.lit_s2r_infomany_forward` | PASS |  |
| `export.stock.lit_s2r_infomany_forward.references_complete` | PASS | 14 references, all present |
| `export.stock.lit_s2r_infomany_deferred` | PASS |  |
| `export.stock.lit_s2r_infomany_deferred.references_complete` | PASS | 18 references, all present |
| `export.stock.lit_s2r_infogroups_forward` | PASS |  |
| `export.stock.lit_s2r_infogroups_forward.references_complete` | PASS | 139 references, all present |
| `export.stock.lit_s2r_infogroups_deferred` | PASS |  |
| `export.stock.lit_s2r_infogroups_deferred.references_complete` | PASS | 143 references, all present |
| `export.stock.lit_s2r_inforig_forward` | PASS |  |
| `export.stock.lit_s2r_inforig_forward.references_complete` | PASS | 17 references, all present |
| `export.stock.lit_s2r_infoenv_forward` | PASS |  |
| `export.stock.lit_s2r_infoenv_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_1_forward_info` | PASS |  |
| `export.stock.perf_info_1_forward_info.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_1_forward_s2r` | PASS |  |
| `export.stock.perf_info_1_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_1_deferred_info` | PASS |  |
| `export.stock.perf_info_1_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_1_deferred_s2r` | PASS |  |
| `export.stock.perf_info_1_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_4_forward_info` | PASS |  |
| `export.stock.perf_info_4_forward_info.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_4_forward_s2r` | PASS |  |
| `export.stock.perf_info_4_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_4_deferred_info` | PASS |  |
| `export.stock.perf_info_4_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_4_deferred_s2r` | PASS |  |
| `export.stock.perf_info_4_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_16_forward_info` | PASS |  |
| `export.stock.perf_info_16_forward_info.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_16_forward_s2r` | PASS |  |
| `export.stock.perf_info_16_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_16_deferred_info` | PASS |  |
| `export.stock.perf_info_16_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_16_deferred_s2r` | PASS |  |
| `export.stock.perf_info_16_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.stock.info_fallback_forward` | PASS |  |
| `export.stock.info_fallback_forward.references_complete` | PASS | 54 references, all present |
| `export.stock.info_fallback_deferred` | PASS |  |
| `export.stock.info_fallback_deferred.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_1_forward_groups` | PASS |  |
| `export.stock.perf_info_1_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_1_deferred_groups` | PASS |  |
| `export.stock.perf_info_1_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_4_forward_groups` | PASS |  |
| `export.stock.perf_info_4_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_4_deferred_groups` | PASS |  |
| `export.stock.perf_info_4_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.stock.perf_info_16_forward_groups` | PASS |  |
| `export.stock.perf_info_16_forward_groups.references_complete` | PASS | 42 references, all present |
| `export.stock.perf_info_16_deferred_groups` | PASS |  |
| `export.stock.perf_info_16_deferred_groups.references_complete` | PASS | 46 references, all present |
| `export.stock.info_session_b` | PASS |  |
| `export.stock.info_session_b.references_complete` | PASS | 139 references, all present |
| `export.stock.info_session_c` | PASS |  |
| `export.stock.info_session_c.references_complete` | PASS | 139 references, all present |
| `export.stock.groups_s2r_forward` | PASS |  |
| `export.stock.groups_s2r_forward.references_complete` | PASS | 24 references, all present |
| `export.stock.groups_s2r_deferred` | PASS |  |
| `export.stock.groups_s2r_deferred.references_complete` | PASS | 28 references, all present |
| `export.stock.f3_nested` | PASS |  |
| `export.stock.f3_nested.references_complete` | PASS | 40 references, all present |
| `export.previous.gameplay_forward` | PASS |  |
| `export.previous.gameplay_forward.references_complete` | PASS | 62 references, all present |
| `export.previous.gameplay_deferred` | PASS |  |
| `export.previous.gameplay_deferred.references_complete` | PASS | 66 references, all present |
| `export.previous.gameplay_binary` | PASS |  |
| `export.previous.gameplay_binary.references_complete` | PASS | 62 references, all present |
| `export.previous.materials` | PASS |  |
| `export.previous.materials.references_complete` | PASS | 600 references, all present |
| `export.previous.npr_twirl` | PASS |  |
| `export.previous.npr_twirl.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_transfer` | PASS |  |
| `export.previous.lit_transfer.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_states` | PASS |  |
| `export.previous.lit_states.references_complete` | PASS | 43 references, all present |
| `export.previous.perf_lights_1` | PASS |  |
| `export.previous.perf_lights_1.references_complete` | PASS | 62 references, all present |
| `export.previous.perf_lights_4` | PASS |  |
| `export.previous.perf_lights_4.references_complete` | PASS | 62 references, all present |
| `export.previous.perf_lights_16` | PASS |  |
| `export.previous.perf_lights_16.references_complete` | PASS | 62 references, all present |
| `export.previous.perf_cull_off` | PASS |  |
| `export.previous.perf_cull_off.references_complete` | PASS | 78 references, all present |
| `export.previous.perf_cull_on` | PASS |  |
| `export.previous.perf_cull_on.references_complete` | PASS | 78 references, all present |
| `export.previous.perf_cull_stockshadow` | PASS |  |
| `export.previous.perf_cull_stockshadow.references_complete` | PASS | 78 references, all present |
| `export.previous.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.previous.perf_world_ortho_plain_forward_off.references_complete` | PASS | 38 references, all present |
| `export.previous.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.previous.perf_world_ortho_plain_forward_on.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.previous.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.previous.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.previous.perf_world_ortho_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.previous.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.previous.perf_world_ortho_sky_forward_on.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.previous.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.previous.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_world_persp_sky_forward_off` | PASS |  |
| `export.previous.perf_world_persp_sky_forward_off.references_complete` | PASS | 38 references, all present |
| `export.previous.perf_world_persp_sky_forward_on` | PASS |  |
| `export.previous.perf_world_persp_sky_forward_on.references_complete` | PASS | 38 references, all present |
| `export.previous.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.previous.perf_world_persp_sky_deferred_off.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.previous.perf_world_persp_sky_deferred_on.references_complete` | PASS | 42 references, all present |
| `export.previous.identity_sun_forward` | PASS |  |
| `export.previous.identity_sun_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_sun_deferred` | PASS |  |
| `export.previous.identity_sun_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_point_forward` | PASS |  |
| `export.previous.identity_point_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_point_deferred` | PASS |  |
| `export.previous.identity_point_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_spot_forward` | PASS |  |
| `export.previous.identity_spot_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_spot_deferred` | PASS |  |
| `export.previous.identity_spot_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_points_forward` | PASS |  |
| `export.previous.identity_points_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_points_deferred` | PASS |  |
| `export.previous.identity_points_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_atlas_forward` | PASS |  |
| `export.previous.identity_atlas_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_atlas_deferred` | PASS |  |
| `export.previous.identity_atlas_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_many_forward` | PASS |  |
| `export.previous.identity_many_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_many_deferred` | PASS |  |
| `export.previous.identity_many_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_ortho_forward` | PASS |  |
| `export.previous.identity_ortho_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_ortho_deferred` | PASS |  |
| `export.previous.identity_ortho_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_toon_forward` | PASS |  |
| `export.previous.identity_toon_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_toon_deferred` | PASS |  |
| `export.previous.identity_toon_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_transparent_forward` | PASS |  |
| `export.previous.identity_transparent_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.identity_transparent_deferred` | PASS |  |
| `export.previous.identity_transparent_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.identity_groups_forward` | PASS |  |
| `export.previous.identity_groups_forward.references_complete` | PASS | 40 references, all present |
| `export.previous.identity_groups_deferred` | PASS |  |
| `export.previous.identity_groups_deferred.references_complete` | PASS | 44 references, all present |
| `export.previous.lit_s2r_sun_forward` | PASS |  |
| `export.previous.lit_s2r_sun_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_sun_deferred` | PASS |  |
| `export.previous.lit_s2r_sun_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_point_forward` | PASS |  |
| `export.previous.lit_s2r_point_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_point_deferred` | PASS |  |
| `export.previous.lit_s2r_point_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_spot_forward` | PASS |  |
| `export.previous.lit_s2r_spot_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_spot_deferred` | PASS |  |
| `export.previous.lit_s2r_spot_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_lights_forward` | PASS |  |
| `export.previous.lit_s2r_lights_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_lights_deferred` | PASS |  |
| `export.previous.lit_s2r_lights_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_shadows_forward` | PASS |  |
| `export.previous.lit_s2r_shadows_forward.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_atlas_deferred` | PASS |  |
| `export.previous.lit_s2r_atlas_deferred.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_shadowspot_forward` | PASS |  |
| `export.previous.lit_s2r_shadowspot_forward.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.previous.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_rig_forward` | PASS |  |
| `export.previous.lit_s2r_rig_forward.references_complete` | PASS | 17 references, all present |
| `export.previous.lit_s2r_mix_forward` | PASS |  |
| `export.previous.lit_s2r_mix_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_mix_deferred` | PASS |  |
| `export.previous.lit_s2r_mix_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_principled_forward` | PASS |  |
| `export.previous.lit_s2r_principled_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_many_forward` | PASS |  |
| `export.previous.lit_s2r_many_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_many_deferred` | PASS |  |
| `export.previous.lit_s2r_many_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_cull_forward` | PASS |  |
| `export.previous.lit_s2r_cull_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_cull_deferred` | PASS |  |
| `export.previous.lit_s2r_cull_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoclip_forward` | PASS |  |
| `export.previous.lit_s2r_orthoclip_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoclip_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshift_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshift_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthooff_forward` | PASS |  |
| `export.previous.lit_s2r_orthooff_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthooff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthooff_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshadow_forward.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_orthoworld_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworld_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworld_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_toon_forward` | PASS |  |
| `export.previous.lit_s2r_toon_forward.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_toon_deferred` | PASS |  |
| `export.previous.lit_s2r_toon_deferred.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_orthofill_forward` | PASS |  |
| `export.previous.lit_s2r_orthofill_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofill_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofill_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshift_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.previous.lit_s2r_orthofilloff_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.previous.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthosky_forward` | PASS |  |
| `export.previous.lit_s2r_orthosky_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthosky_deferred` | PASS |  |
| `export.previous.lit_s2r_orthosky_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthoenv_forward` | PASS |  |
| `export.previous.lit_s2r_orthoenv_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoenv_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillpost_forward.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 22 references, all present |
| `export.previous.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_info_forward` | PASS |  |
| `export.previous.lit_s2r_info_forward.references_complete` | PASS | 60 references, all present |
| `export.previous.lit_s2r_info_deferred` | PASS |  |
| `export.previous.lit_s2r_info_deferred.references_complete` | PASS | 64 references, all present |
| `export.previous.lit_s2r_infospot_forward` | PASS |  |
| `export.previous.lit_s2r_infospot_forward.references_complete` | PASS | 60 references, all present |
| `export.previous.lit_s2r_infospot_deferred` | PASS |  |
| `export.previous.lit_s2r_infospot_deferred.references_complete` | PASS | 64 references, all present |
| `export.previous.lit_s2r_infowindow_forward` | PASS |  |
| `export.previous.lit_s2r_infowindow_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_infowindow_deferred` | PASS |  |
| `export.previous.lit_s2r_infowindow_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_infodim_forward` | PASS |  |
| `export.previous.lit_s2r_infodim_forward.references_complete` | PASS | 60 references, all present |
| `export.previous.lit_s2r_infodim_deferred` | PASS |  |
| `export.previous.lit_s2r_infodim_deferred.references_complete` | PASS | 64 references, all present |
| `export.previous.lit_s2r_infomany_forward` | PASS |  |
| `export.previous.lit_s2r_infomany_forward.references_complete` | PASS | 14 references, all present |
| `export.previous.lit_s2r_infomany_deferred` | PASS |  |
| `export.previous.lit_s2r_infomany_deferred.references_complete` | PASS | 18 references, all present |
| `export.previous.lit_s2r_inforig_forward` | PASS |  |
| `export.previous.lit_s2r_inforig_forward.references_complete` | PASS | 17 references, all present |
| `export.previous.lit_s2r_infoenv_forward` | PASS |  |
| `export.previous.lit_s2r_infoenv_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_1_forward_info` | PASS |  |
| `export.previous.perf_info_1_forward_info.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_1_forward_s2r` | PASS |  |
| `export.previous.perf_info_1_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_1_deferred_info` | PASS |  |
| `export.previous.perf_info_1_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_info_1_deferred_s2r` | PASS |  |
| `export.previous.perf_info_1_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_info_4_forward_info` | PASS |  |
| `export.previous.perf_info_4_forward_info.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_4_forward_s2r` | PASS |  |
| `export.previous.perf_info_4_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_4_deferred_info` | PASS |  |
| `export.previous.perf_info_4_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_info_4_deferred_s2r` | PASS |  |
| `export.previous.perf_info_4_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_info_16_forward_info` | PASS |  |
| `export.previous.perf_info_16_forward_info.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_16_forward_s2r` | PASS |  |
| `export.previous.perf_info_16_forward_s2r.references_complete` | PASS | 42 references, all present |
| `export.previous.perf_info_16_deferred_info` | PASS |  |
| `export.previous.perf_info_16_deferred_info.references_complete` | PASS | 46 references, all present |
| `export.previous.perf_info_16_deferred_s2r` | PASS |  |
| `export.previous.perf_info_16_deferred_s2r.references_complete` | PASS | 46 references, all present |
| `export.previous.info_fallback_forward` | PASS |  |
| `export.previous.info_fallback_forward.references_complete` | PASS | 54 references, all present |
| `export.previous.info_fallback_deferred` | PASS |  |
| `export.previous.info_fallback_deferred.references_complete` | PASS | 58 references, all present |
| `export.previous.groups_s2r_forward` | PASS |  |
| `export.previous.groups_s2r_forward.references_complete` | PASS | 24 references, all present |
| `export.previous.groups_s2r_deferred` | PASS |  |
| `export.previous.groups_s2r_deferred.references_complete` | PASS | 28 references, all present |
| `export.previous.f3_cache` | PASS |  |
| `export.previous.f3_cache.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_control` | PASS |  |
| `export.previous.f3_control.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_changes_json` | PASS |  |
| `export.previous.f3_changes_json.references_complete` | PASS | 163 references, all present |
| `export.previous.f3_changes_binary` | PASS |  |
| `export.previous.f3_changes_binary.references_complete` | PASS | 163 references, all present |
| `export.previous.f3_live` | PASS |  |
| `export.previous.f3_live.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_batch_fresh` | PASS |  |
| `export.previous.f3_batch_fresh.references_complete` | PASS | 34 references, all present |
| `export.previous.f3_batch_cached` | PASS |  |
| `export.previous.f3_batch_cached.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_batch_control` | PASS |  |
| `export.previous.f3_batch_control.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_batch_clean` | PASS |  |
| `export.previous.f3_batch_clean.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_nested` | PASS |  |
| `export.previous.f3_nested.references_complete` | PASS | 40 references, all present |
| `export.previous.f3_perf_groups` | PASS |  |
| `export.previous.f3_perf_groups.references_complete` | PASS | 139 references, all present |
| `export.previous.f3_perf_goofree` | PASS |  |
| `export.previous.f3_perf_goofree.references_complete` | PASS | 34 references, all present |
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
| `sdk.envmap_generator_identical` | INFO | NOT identical, so radiance maps must match byte for byte: found 4 cmft files and 0 kraffiti binaries; need both |
| `regression.identical_output.gameplay_forward` | PASS | 80 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except C12 object transforms (AVTest.json: Crate, PhysBox) |
| `regression.identical_output.gameplay_deferred` | PASS | 82 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except C12 object transforms (AVTest.json: Crate, PhysBox) |
| `regression.identical_output.gameplay_binary` | PASS | 80 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except C12 object transforms (AVTest.arm: Crate, PhysBox) |
| `regression.identical_output.materials` | PASS | 352 files compared; differences limited to files of newly supported nodes ['ShaderNodeBsdfToon']; lit-node coverage materials ['cov_ShaderNodeShaderToRGB']: ['build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeBsdfToon_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeShaderToRGB_data.json', 'build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeShaderToRGB_mesh.frag.glsl', … |
| `regression.identical_output.npr_twirl` | PASS | 48 files compared; differences limited to Twirl material and its mesh: ['build_fuzion_baseline/compiled/Assets/meshes/mesh_TwirlPlane.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.vert.glsl']; identical except the C9 Standard output transform… |
| `regression.identical_output.lit_transfer` | PASS | 48 files compared; differences limited to none: none; identical except the C9 Standard output transform (compiled.inc: only #define _CToneStandard added (stock falls back to Off), compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_states` | PASS | 65 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_1` | PASS | 83 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_4` | PASS | 83 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_16` | PASS | 83 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_cull_off` | PASS | 96 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_cull_on` | PASS | 96 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_cull_stockshadow` | PASS | 96 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_plain_forward_off` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_plain_forward_on` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_plain_deferred_off` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_plain_deferred_on` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_sky_forward_off` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_sky_forward_on` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_sky_deferred_off` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_sky_deferred_on` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_persp_sky_forward_off` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_persp_sky_forward_on` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_persp_sky_deferred_off` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_persp_sky_deferred_on` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.identity_sun_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_sun_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_toon_forward` | PASS | 62 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_toon_deferred` | PASS | 64 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_transparent_forward` | PASS | 56 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_transparent_deferred` | PASS | 58 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_groups_forward` | PASS | 59 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_groups_deferred` | PASS | 61 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_s2r_sun_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_sun_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_point_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_point_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_spot_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_spot_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_lights_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_lights_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_shadows_forward` | PASS | 47 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_atlas_deferred` | PASS | 51 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_shadowspot_forward` | PASS | 47 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_shadowpoint_deferred` | PASS | 51 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_rig_forward` | PASS | 49 files compared; differences limited to the lit-node materials' shader files and the C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'bui… |
| `regression.identical_output.lit_s2r_mix_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_mix_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_principled_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_many_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_many_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_cull_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOn_Mat_data.json', 'build_fuzion_baseline/compiled/Shade… |
| `regression.identical_output.lit_s2r_cull_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_BallOff_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoclip_forward` | PASS | 59 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoclip_deferred` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshift_forward` | PASS | 59 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoshift_deferred` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshiftonly_forward` | PASS | 59 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoshiftonly_deferred` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthooff_forward` | PASS | 59 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthooff_deferred` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoshadow_forward` | PASS | 47 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthoshadow_deferred` | PASS | 51 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_orthoshadowoff_forward` | PASS | 47 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthoshadowoff_deferred` | PASS | 51 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_orthoworld_forward` | PASS | 59 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworld_deferred` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoworldshift_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldshift_deferred` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoworldshiftonly_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldshiftonly_deferred` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoworldoff_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldoff_deferred` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_toon_forward` | PASS | 52 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sp… |
| `regression.identical_output.lit_s2r_toon_deferred` | PASS | 56 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Sha… |
| `regression.identical_output.lit_s2r_orthofill_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofill_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshift_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillshift_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshiftonly_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillshiftonly_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofilloff_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofilloff_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofilltransparent_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofilltransparent_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthosky_forward` | PASS | 60 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthosky_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoenv_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoenv_deferred` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoenvoff_forward` | PASS | 61 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoenvoff_deferred` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillpost_forward` | PASS | 63 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillpost_deferred` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshadow_forward` | PASS | 48 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthofillshadow_deferred` | PASS | 52 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_info_forward` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_info_deferred` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infospot_forward` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infospot_deferred` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infowindow_forward` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infowindow_deferred` | PASS | 70 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infodim_forward` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infodim_deferred` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infomany_forward` | PASS | 45 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoHalfLambert_Mat_data.json', 'build_fuzion_basel… |
| `regression.identical_output.lit_s2r_infomany_deferred` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.frag.glsl', 'build_f… |
| `regression.identical_output.lit_s2r_infogroups_forward` | PASS | 111 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.lit_s2r_infogroups_deferred` | PASS | 115 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.fra… |
| `regression.identical_output.lit_s2r_inforig_forward` | PASS | 49 files compared; differences limited to the lit-node materials' shader files and the C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat_armskin_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat_armskin_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat… |
| `regression.identical_output.lit_s2r_infoenv_forward` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.perf_info_1_forward_info` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_forward_s2r` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_deferred_info` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_1_deferred_s2r` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_forward_info` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_forward_s2r` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_deferred_info` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_deferred_s2r` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_forward_info` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_forward_s2r` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_deferred_info` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_deferred_s2r` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.info_fallback_forward` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroups_Mat_data.json', … |
| `regression.identical_output.info_fallback_deferred` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_M… |
| `regression.identical_output.perf_info_1_forward_groups` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_deferred_groups` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_forward_groups` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_deferred_groups` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_forward_groups` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_deferred_groups` | PASS | 67 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.info_session_b` | PASS | 110 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.info_session_c` | PASS | 110 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.groups_s2r_forward` | PASS | 49 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsLamp_Mat_data.json', 'build_fuzion_baseline/com… |
| `regression.identical_output.groups_s2r_deferred` | PASS | 53 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.frag.glsl', 'build_f… |
| `regression.identical_output.f3_nested` | PASS | 59 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.previous_fuzion_identical.f3_batch_cached` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_batch_clean` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_batch_control` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_batch_fresh` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_cache` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_changes_binary` | PASS | 123 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_changes_json` | PASS | 123 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_control` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_live` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_nested` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_perf_goofree` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.f3_perf_groups` | PASS | 110 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.gameplay_binary` | PASS | 80 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.gameplay_deferred` | PASS | 82 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.gameplay_forward` | PASS | 80 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.groups_s2r_deferred` | PASS | 53 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.groups_s2r_forward` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_atlas_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_atlas_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_groups_deferred` | PASS | 61 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_groups_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_many_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_many_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_ortho_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_ortho_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_point_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_point_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_points_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_points_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_spot_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_spot_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_sun_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_sun_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_toon_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_toon_forward` | PASS | 62 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_transparent_deferred` | PASS | 58 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_transparent_forward` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.info_fallback_deferred` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.info_fallback_forward` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_atlas_deferred` | PASS | 51 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_cull_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_cull_forward` | PASS | 60 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_info_deferred` | PASS | 72 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_info_forward` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infodim_deferred` | PASS | 72 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infodim_forward` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infoenv_forward` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infomany_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infomany_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_inforig_forward` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infospot_deferred` | PASS | 72 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infospot_forward` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infowindow_deferred` | PASS | 70 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infowindow_forward` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_lights_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_lights_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_many_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_many_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_mix_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_mix_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoclip_deferred` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoclip_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenv_deferred` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenv_forward` | PASS | 62 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenvoff_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenvoff_forward` | PASS | 61 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofill_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofill_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofilloff_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofilloff_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillpost_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillpost_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshadow_deferred` | PASS | 52 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshadow_forward` | PASS | 48 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshift_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshift_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshiftonly_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshiftonly_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofilltransparent_deferred` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofilltransparent_forward` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthooff_deferred` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthooff_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadow_deferred` | PASS | 51 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadow_forward` | PASS | 47 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadowoff_deferred` | PASS | 51 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadowoff_forward` | PASS | 47 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshift_deferred` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshift_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshiftonly_deferred` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoshiftonly_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthosky_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthosky_forward` | PASS | 60 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworld_deferred` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworld_forward` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldoff_deferred` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldoff_forward` | PASS | 62 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshift_deferred` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshift_forward` | PASS | 62 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshiftonly_deferred` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshiftonly_forward` | PASS | 62 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_point_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_point_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_principled_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_rig_forward` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_shadowpoint_deferred` | PASS | 51 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_shadows_forward` | PASS | 47 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_shadowspot_forward` | PASS | 47 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_spot_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_spot_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_sun_deferred` | PASS | 49 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_sun_forward` | PASS | 45 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_toon_deferred` | PASS | 56 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_toon_forward` | PASS | 52 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_states` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_transfer` | PASS | 48 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.materials` | PASS | 352 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.npr_twirl` | PASS | 48 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_cull_off` | PASS | 96 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_cull_on` | PASS | 96 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_cull_stockshadow` | PASS | 96 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_16_deferred_info` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_16_deferred_s2r` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_16_forward_info` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_16_forward_s2r` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_1_deferred_info` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_1_deferred_s2r` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_1_forward_info` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_1_forward_s2r` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_4_deferred_info` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_4_deferred_s2r` | PASS | 67 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_4_forward_info` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_info_4_forward_s2r` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_lights_1` | PASS | 83 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_lights_16` | PASS | 83 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_lights_4` | PASS | 83 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_deferred_off` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_deferred_on` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_forward_off` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_forward_on` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_deferred_off` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_deferred_on` | PASS | 66 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_forward_off` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_forward_on` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_persp_sky_deferred_off` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_persp_sky_deferred_on` | PASS | 65 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_persp_sky_forward_off` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.perf_world_persp_sky_forward_on` | PASS | 63 files identical to the previous Fuzion SDK's export |
| `sdk.cmft_mode` | PASS | cmft without OpenCL (--cmft-opencl-off, D21): Armory's preference 'CMFT: Use OpenCL' recorded off in all 450 exports |
| `regression.radiance_maps_reproducible` | SKIP | no export wrote radiance maps (world probes off) |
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
| `c23.fuzion.identity_transparent_forward.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.fuzion.identity_transparent_deferred.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.stock.identity_transparent_forward.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.stock.identity_transparent_deferred.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.previous.identity_transparent_forward.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.previous.identity_transparent_deferred.as_documented` | SKIP | Radiance is off (world probes off): Armory names no radiance map |
| `c23.fuzion.lit_s2r_orthofilltransparent_forward.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.stock.lit_s2r_orthofilltransparent_forward.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.fuzion.lit_s2r_orthofilltransparent_deferred.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.stock.lit_s2r_orthofilltransparent_deferred.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `regression.material_coverage` | PASS | no node lost support; improved: ['ShaderNodeBsdfToon: unsupported -> accepted']; Fuzion status counts {'cannot_instantiate': 1, 'accepted': 67, 'unsupported': 25, 'no_outputs': 1, 'accepted_with_warnings': 2} |
| `npr.twirl.fuzion_translates` | PASS | node FuzionTestTwirl (python_stand_in); shaders ['NPR_Twirl_Mat_mesh.frag.glsl'] |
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
| `runtime.fuzion.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.fuzion.npr_twirl.game_started_probe_active` | PASS | 242 frames |
| `headless.fuzion.npr_twirl.no_script_exceptions` | PASS |  |
| `headless.fuzion.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.npr_twirl.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
| `runtime.fuzion.lit_transfer.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_transfer.game_started_probe_active` | PASS | 242 frames |
| `headless.fuzion.lit_transfer.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_transfer.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_transfer.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_transfer.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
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
| `runtime.fuzion.perf_lights_1.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_1.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_1.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_1.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_1.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_1.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_1.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_lights_4.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_4.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_4.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_4.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_4.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_4.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_4.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_lights_16.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_lights_16.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_lights_16.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_lights_16.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_lights_16.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_lights_16.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.fuzion.perf_lights_16.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_off.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_on.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_cull_stockshadow.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_cull_stockshadow.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_cull_stockshadow.the_render_path_draws_draw_calls_issued` | PASS | 195622 indexed draws in 617 frames |
| `headless.fuzion.perf_cull_stockshadow.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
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
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldshift_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldshift_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldshiftonly_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldoff_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoworldoff_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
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
| `runtime.fuzion.lit_s2r_orthofill_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_forward.game_started_probe_active` | PASS | 162 frames |
| `headless.fuzion.lit_s2r_orthofill_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_forward.the_render_path_draws_draw_calls_issued` | PASS | 1557 indexed draws in 162 frames |
| `headless.fuzion.lit_s2r_orthofill_forward.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.fuzion.lit_s2r_orthofill_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofill_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofill_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_forward.state_camera_pan` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_forward.state_camera_yaw` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0, camera_pan 0, camera_yaw 0 |
| `runtime.fuzion.lit_s2r_orthofill_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_deferred.game_started_probe_active` | PASS | 162 frames |
| `headless.fuzion.lit_s2r_orthofill_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofill_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1730 indexed draws in 162 frames |
| `headless.fuzion.lit_s2r_orthofill_deferred.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.fuzion.lit_s2r_orthofill_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofill_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofill_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_deferred.state_camera_pan` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_deferred.state_camera_yaw` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofill_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0, camera_pan 0, camera_yaw 0 |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillshift_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillshift_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshift_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillshift_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillshift_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillshift_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillshiftonly_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillshiftonly_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofilloff_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofilloff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofilloff_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofilloff_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofilloff_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofilloff_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofilloff_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofilltransparent_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofilltransparent_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthosky_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthosky_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_forward.the_render_path_draws_draw_calls_issued` | PASS | 334 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthosky_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthosky_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthosky_forward.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_forward.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_forward.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthosky_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthosky_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthosky_deferred.the_render_path_draws_draw_calls_issued` | PASS | 501 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthosky_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthosky_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthosky_deferred.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_deferred.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_deferred.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthosky_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthoenv_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoenv_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_forward.the_render_path_draws_draw_calls_issued` | PASS | 334 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoenv_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoenv_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoenv_forward.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_forward.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_forward.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoenv_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenv_deferred.the_render_path_draws_draw_calls_issued` | PASS | 501 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoenv_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoenv_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoenv_deferred.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_deferred.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_deferred.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenv_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.the_render_path_draws_draw_calls_issued` | PASS | 334 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.the_render_path_draws_draw_calls_issued` | PASS | 501 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_moved` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_turned` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_perspective` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthoenvoff_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, camera_moved 0, camera_turned 0, camera_perspective 0 |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillpost_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_forward.the_render_path_draws_draw_calls_issued` | PASS | 1449 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillpost_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillpost_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillpost_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillpost_forward.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillpost_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.the_render_path_draws_draw_calls_issued` | PASS | 1610 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.state_camera_forward` | PASS | Camera moved |
| `headless.fuzion.lit_s2r_orthofillpost_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 0, sun_turned 0, camera_forward 0 |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.the_render_path_draws_draw_calls_issued` | PASS | 6346 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthofillshadow_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.the_render_path_draws_draw_calls_issued` | PASS | 6513 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_orthofillshadow_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3 |
| `runtime.fuzion.lit_s2r_info_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_info_forward.game_started_probe_active` | PASS | 162 frames |
| `headless.fuzion.lit_s2r_info_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_info_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_info_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_info_forward.the_render_path_draws_draw_calls_issued` | PASS | 23355 indexed draws in 162 frames |
| `headless.fuzion.lit_s2r_info_forward.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.fuzion.lit_s2r_info_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_info_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_info_forward.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_info_forward.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_info_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_info_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3, sun_turned 3 |
| `runtime.fuzion.lit_s2r_info_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_info_deferred.game_started_probe_active` | PASS | 162 frames |
| `headless.fuzion.lit_s2r_info_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_info_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_info_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_info_deferred.the_render_path_draws_draw_calls_issued` | PASS | 23528 indexed draws in 162 frames |
| `headless.fuzion.lit_s2r_info_deferred.probe_states_recorded` | PASS | 5 of 5 states |
| `headless.fuzion.lit_s2r_info_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_info_deferred.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_info_deferred.state_spot_moved` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_info_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set |
| `headless.fuzion.lit_s2r_info_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_info_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 3, point_moved 3, spot_moved 3, point2_recoloured 3, sun_turned 3 |
| `runtime.fuzion.lit_s2r_infospot_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_infospot_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_forward.the_render_path_draws_draw_calls_issued` | PASS | 4813 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_infospot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_infospot_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infospot_forward.state_spot_moved_a` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_infospot_forward.state_spot_turned` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_infospot_forward.state_spot_recoloured` | PASS | Spot colour/strength set |
| `headless.fuzion.lit_s2r_infospot_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, spot_moved_a 1, spot_turned 1, spot_recoloured 1 |
| `runtime.fuzion.lit_s2r_infospot_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_infospot_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infospot_deferred.the_render_path_draws_draw_calls_issued` | PASS | 4980 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_infospot_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_infospot_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infospot_deferred.state_spot_moved_a` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_infospot_deferred.state_spot_turned` | PASS | Spot moved |
| `headless.fuzion.lit_s2r_infospot_deferred.state_spot_recoloured` | PASS | Spot colour/strength set |
| `headless.fuzion.lit_s2r_infospot_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, spot_moved_a 1, spot_turned 1, spot_recoloured 1 |
| `runtime.fuzion.lit_s2r_infowindow_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_infowindow_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_forward.the_render_path_draws_draw_calls_issued` | PASS | 1837 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_infowindow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_infowindow_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infowindow_forward.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_infowindow_forward.state_point_moved_b` | PASS | Point moved |
| `headless.fuzion.lit_s2r_infowindow_forward.state_point_recoloured` | PASS | Point colour/strength set |
| `headless.fuzion.lit_s2r_infowindow_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_b 1, point_recoloured 1 |
| `runtime.fuzion.lit_s2r_infowindow_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_deferred.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_infowindow_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infowindow_deferred.the_render_path_draws_draw_calls_issued` | PASS | 2004 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_infowindow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_infowindow_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infowindow_deferred.state_point_moved_a` | PASS | Point moved |
| `headless.fuzion.lit_s2r_infowindow_deferred.state_point_moved_b` | PASS | Point moved |
| `headless.fuzion.lit_s2r_infowindow_deferred.state_point_recoloured` | PASS | Point colour/strength set |
| `headless.fuzion.lit_s2r_infowindow_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved_a 1, point_moved_b 1, point_recoloured 1 |
| `runtime.fuzion.lit_s2r_infodim_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_infodim_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_forward.the_render_path_draws_draw_calls_issued` | PASS | 14013 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_infodim_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_infodim_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infodim_forward.state_dim_moved` | PASS | DimA moved |
| `headless.fuzion.lit_s2r_infodim_forward.state_dim_recoloured` | PASS | DimB colour/strength set |
| `headless.fuzion.lit_s2r_infodim_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 2, dim_moved 2, dim_recoloured 2 |
| `runtime.fuzion.lit_s2r_infodim_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_infodim_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infodim_deferred.the_render_path_draws_draw_calls_issued` | PASS | 14174 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_infodim_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_infodim_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infodim_deferred.state_dim_moved` | PASS | DimA moved |
| `headless.fuzion.lit_s2r_infodim_deferred.state_dim_recoloured` | PASS | DimB colour/strength set |
| `headless.fuzion.lit_s2r_infodim_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 2, dim_moved 2, dim_recoloured 2 |
| `runtime.fuzion.lit_s2r_infomany_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_forward.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_infomany_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_forward.the_render_path_draws_draw_calls_issued` | PASS | 644 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_infomany_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_infomany_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infomany_forward.state_ring_moved` | PASS | Ring00 moved |
| `headless.fuzion.lit_s2r_infomany_forward.state_ring_recoloured` | PASS | Ring15 colour/strength set |
| `headless.fuzion.lit_s2r_infomany_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 16, ring_moved 16, ring_recoloured 16 |
| `runtime.fuzion.lit_s2r_infomany_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_deferred.game_started_probe_active` | PASS | 152 frames |
| `headless.fuzion.lit_s2r_infomany_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infomany_deferred.the_render_path_draws_draw_calls_issued` | PASS | 805 indexed draws in 152 frames |
| `headless.fuzion.lit_s2r_infomany_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `headless.fuzion.lit_s2r_infomany_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infomany_deferred.state_ring_moved` | PASS | Ring00 moved |
| `headless.fuzion.lit_s2r_infomany_deferred.state_ring_recoloured` | PASS | Ring15 colour/strength set |
| `headless.fuzion.lit_s2r_infomany_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 16, ring_moved 16, ring_recoloured 16 |
| `runtime.fuzion.lit_s2r_infogroups_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_forward.game_started_probe_active` | PASS | 177 frames |
| `headless.fuzion.lit_s2r_infogroups_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_forward.the_render_path_draws_draw_calls_issued` | PASS | 81396 indexed draws in 177 frames |
| `headless.fuzion.lit_s2r_infogroups_forward.probe_states_recorded` | PASS | 8 of 8 states |
| `headless.fuzion.lit_s2r_infogroups_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infogroups_forward.state_point_moved` | PASS | GrpPoint moved |
| `headless.fuzion.lit_s2r_infogroups_forward.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_infogroups_forward.state_solo_sun` | PASS | Sun colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_forward.state_solo_grppoint` | PASS | GrpPoint colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_forward.state_solo_grppoint2` | PASS | GrpPoint2 colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_forward.state_solo_grpspot` | PASS | GrpSpot colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_forward.state_solo_grplost` | PASS | GrpLost colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 4, point_moved 4, sun_turned 4, solo_sun 4, solo_grppoint 4, solo_grppoint2 4, solo_grpspot 4, solo_grplost 4 |
| `runtime.fuzion.lit_s2r_infogroups_deferred.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_deferred.game_started_probe_active` | PASS | 177 frames |
| `headless.fuzion.lit_s2r_infogroups_deferred.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infogroups_deferred.the_render_path_draws_draw_calls_issued` | PASS | 81587 indexed draws in 177 frames |
| `headless.fuzion.lit_s2r_infogroups_deferred.probe_states_recorded` | PASS | 8 of 8 states |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_point_moved` | PASS | GrpPoint moved |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_sun_turned` | PASS | Sun moved |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_solo_sun` | PASS | Sun colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_solo_grppoint` | PASS | GrpPoint colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_solo_grppoint2` | PASS | GrpPoint2 colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_solo_grpspot` | PASS | GrpSpot colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_deferred.state_solo_grplost` | PASS | GrpLost colour/strength set |
| `headless.fuzion.lit_s2r_infogroups_deferred.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 4, point_moved 4, sun_turned 4, solo_sun 4, solo_grppoint 4, solo_grppoint2 4, solo_grpspot 4, solo_grplost 4 |
| `runtime.fuzion.lit_s2r_inforig_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_inforig_forward.game_started_probe_active` | PASS | 157 frames |
| `headless.fuzion.lit_s2r_inforig_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_inforig_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_inforig_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_inforig_forward.the_render_path_draws_draw_calls_issued` | PASS | 668 indexed draws in 157 frames |
| `headless.fuzion.lit_s2r_inforig_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `headless.fuzion.lit_s2r_inforig_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_inforig_forward.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_inforig_forward.state_pose_held_point_moved` | PASS | Point moved; bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_inforig_forward.state_pose_held_sun_turned` | PASS | Sun moved; bone Arm held at 1.2000 rad = exported frame 9 |
| `headless.fuzion.lit_s2r_inforig_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, pose_held 1, pose_held_point_moved 1, pose_held_sun_turned 1 |
| `runtime.fuzion.lit_s2r_infoenv_forward.khamake_compile_krom` | PASS |  |
| `headless.fuzion.lit_s2r_infoenv_forward.game_started_probe_active` | PASS | 147 frames |
| `headless.fuzion.lit_s2r_infoenv_forward.no_script_exceptions` | PASS |  |
| `headless.fuzion.lit_s2r_infoenv_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.lit_s2r_infoenv_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.lit_s2r_infoenv_forward.the_render_path_draws_draw_calls_issued` | PASS | 1705 indexed draws in 147 frames |
| `headless.fuzion.lit_s2r_infoenv_forward.probe_states_recorded` | PASS | 2 of 2 states |
| `headless.fuzion.lit_s2r_infoenv_forward.state_authored` | PASS | captured |
| `headless.fuzion.lit_s2r_infoenv_forward.state_point_moved` | PASS | Point moved |
| `headless.fuzion.lit_s2r_infoenv_forward.uploaded_light_uniforms_match_every_state_c14` | PASS | point/spot lights uploaded per state: authored 1, point_moved 1 |
| `runtime.fuzion.perf_info_1_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.gameplay_forward.khamake_compile_krom` | PASS |  |
| `headless.stock.gameplay_forward.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: a.getFloat32 is not a function |
| `headless.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; TypeError: a.getFloat32 is not a function |
| `headless.stock.gameplay_forward.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.gameplay_forward.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.gameplay_forward.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `headless.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no Level2 report (probe.json.level2.json); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `runtime.stock.gameplay_deferred.khamake_compile_krom` | PASS |  |
| `headless.stock.gameplay_deferred.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: a.getFloat32 is not a function |
| `headless.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; TypeError: a.getFloat32 is not a function |
| `headless.stock.gameplay_deferred.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.gameplay_deferred.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.gameplay_deferred.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `headless.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; not reached: the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
| `headless.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: a.getFloat32 is not a function; no Level2 report (probe.json.level2.json); the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report |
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
| `runtime.stock.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.stock.npr_twirl.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: this.data.raw.ortho.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: this.data.raw.ortho.getFloat32 is not a function |
| `headless.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: this.data.raw.ortho.getFloat32 is not a function; TypeError: this.data.raw.ortho.getFloat32 is not a function |
| `headless.stock.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.npr_twirl.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: this.data.raw.ortho.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `runtime.stock.lit_transfer.khamake_compile_krom` | PASS |  |
| `headless.stock.lit_transfer.game_started_probe_active` | PASS | 242 frames |
| `headless.stock.lit_transfer.no_script_exceptions` | PASS |  |
| `headless.stock.lit_transfer.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.lit_transfer.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.lit_transfer.the_render_path_draws_draw_calls_issued` | PASS | 744 indexed draws in 242 frames |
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
| `runtime.stock.perf_lights_1.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_1.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_1.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_1.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_1.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_1.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_1.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.perf_lights_4.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_4.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_4.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_4.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_4.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_4.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_4.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.stock.perf_lights_16.khamake_compile_krom` | PASS |  |
| `headless.stock.perf_lights_16.game_started_probe_active` | PASS | 617 frames |
| `headless.stock.perf_lights_16.no_script_exceptions` | PASS |  |
| `headless.stock.perf_lights_16.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.perf_lights_16.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.perf_lights_16.the_render_path_draws_draw_calls_issued` | PASS | 86597 indexed draws in 617 frames |
| `headless.stock.perf_lights_16.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `c20.perf_world_ortho_plain_forward_off.camera_flag` | PASS | orthographic camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_ortho_plain_forward_on.camera_flag` | PASS | orthographic camera, setting on: camera flags {'Camera.001': True}, World pass contexts ['World_S2R_World_fz_ortho'] |
| `c20.perf_world_ortho_plain_deferred_off.camera_flag` | PASS | orthographic camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_ortho_plain_deferred_on.camera_flag` | PASS | orthographic camera, setting on: camera flags {'Camera.001': True}, World pass contexts ['World_S2R_World_fz_ortho'] |
| `c20.perf_world_ortho_sky_forward_off.camera_flag` | PASS | orthographic camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_ortho_sky_forward_on.camera_flag` | PASS | orthographic camera, setting on: camera flags {'Camera.001': True}, World pass contexts ['World_C20_Sky_World_fz_ortho'] |
| `c20.perf_world_ortho_sky_deferred_off.camera_flag` | PASS | orthographic camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_ortho_sky_deferred_on.camera_flag` | PASS | orthographic camera, setting on: camera flags {'Camera.001': True}, World pass contexts ['World_C20_Sky_World_fz_ortho'] |
| `c20.perf_world_persp_sky_forward_off.camera_flag` | PASS | perspective camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_persp_sky_forward_on.camera_flag` | PASS | perspective camera, setting on: camera flags none, World pass contexts none |
| `c20.perf_world_persp_sky_deferred_off.camera_flag` | PASS | perspective camera, setting off: camera flags none, World pass contexts none |
| `c20.perf_world_persp_sky_deferred_on.camera_flag` | PASS | perspective camera, setting on: camera flags none, World pass contexts none |
| `c15.fuzion.gameplay_forward` | INFO | 3 of 13 vertex shaders read an output before writing it: AV_Frame_Mat_armskin_mesh.vert.glsl (wposition), Bullet_Mat_mesh.vert.glsl (wposition), armdefault_mesh.vert.glsl (wposition) - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.fuzion.gameplay_deferred` | INFO | 0 of 13 vertex shaders read an output before writing it - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.stock.gameplay_forward` | INFO | 3 of 13 vertex shaders read an output before writing it: AV_Frame_Mat_armskin_mesh.vert.glsl (wposition), Bullet_Mat_mesh.vert.glsl (wposition), armdefault_mesh.vert.glsl (wposition) - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.stock.gameplay_deferred` | INFO | 0 of 13 vertex shaders read an output before writing it - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.previous.gameplay_forward` | INFO | 3 of 13 vertex shaders read an output before writing it: AV_Frame_Mat_armskin_mesh.vert.glsl (wposition), Bullet_Mat_mesh.vert.glsl (wposition), armdefault_mesh.vert.glsl (wposition) - stock Armory defect C15, tracked, not changed in stock materials |
| `c15.previous.gameplay_deferred` | INFO | 0 of 13 vertex shaders read an output before writing it - stock Armory defect C15, tracked, not changed in stock materials |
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
| `d13.fuzion.lit_s2r_orthofillshadow_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_orthofillshadow_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_info_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_info_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infodim_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infodim_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infomany_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infomany_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infogroups_forward.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.lit_s2r_infogroups_deferred.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_forward_info.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_forward_s2r.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_deferred_info.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_deferred_s2r.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_forward_info.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_forward_s2r.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_deferred_info.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_deferred_s2r.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_forward_groups.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_4_deferred_groups.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_forward_groups.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.perf_info_16_deferred_groups.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.info_session_b.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.info_session_c.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_cache.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_control.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_changes_json.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_changes_binary.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_live.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_batch_fresh.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_batch_cached.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_batch_control.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_batch_clean.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_perf_groups.max_lights` | PASS | maxLights 16, per cluster 16, Iron define 16 - lit-node project: Max Lights without the atlas (D13) |
| `d13.fuzion.f3_perf_goofree.max_lights` | PASS | maxLights 4, per cluster 4, Iron define None - Goo-free project: Armory's limit without the atlas, as stock |
| `d15.fuzion.perf_cull_off.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_on.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_stockshadow.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.lit_s2r_cull_forward.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `d15.fuzion.lit_s2r_cull_deferred.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `sdk.iron_source_compiled.fuzion` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from /tmp/claude-0/s/417775232687/scratchpad/fuzion-sdk-f3a/armory/Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_info_deferred', 'lit_s2r_info_forward', 'lit_s2r_infodim_deferred', 'lit_s2r_infodim_forward', 'lit_s2r_infoenv_forward', 'l… |
| `c10.krom_js_has_fix.fuzion` | PASS | Data.parseJsonSceneRaw compiled into krom.js of ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_info_deferred', 'lit_s2r_info_forward', 'lit_s2r_infodim_deferred', 'lit_s2r_infodim_forward', 'lit_s2r_infoenv_forward', 'lit_s2r_infogroups_deferred', 'lit_s2r_infogroups_forward', 'lit_s2r_infomany_defer… |
| `sdk.iron_source_compiled.stock` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from /tmp/claude-0/s/417775232687/scratchpad/f3a11/full3-44/stock-sdk/armory/Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_states', 'lit_transfer', 'npr_twirl', 'perf_lights_1', 'perf_lights_16', 'perf_lights_4'] |
| `c10.krom_js_has_fix.stock` | PASS | stock krom.js has no C10 loader |
| `c10.loader.rules_match_sceneformat` | PASS | patch converts exactly the 29 typed-array fields of SceneFormat.hx (unreferenced: ['TAnimationTransform.values']) |
| `c10.loader.irradiance.sh27_json` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh28_json_padded` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_json_truncated` | PASS | Probe "World": irradiance data "/tmp/claude-0/s/417775232687/scratchpad/f3a11/full3-44/blender-4.4.0/iron_loader/fuzion/fixtures/sh26_json_truncated_irradiance.json" has 26 values, expected 27 |
| `c10.loader.irradiance.sh_json_non_number` | PASS | Scene data (JSON): "irradiance" holds a non-numeric value (x) |
| `c10.loader.irradiance.sh_json_missing` | PASS | Probe "World": irradiance data "/tmp/claude-0/s/417775232687/scratchpad/f3a11/full3-44/blender-4.4.0/iron_loader/fuzion/fixtures/sh_json_missing_irradiance.json" has 0 values, expected 27 |
| `c10.loader.irradiance.sh27_armpack` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_armpack_truncated` | PASS | Probe "World": irradiance data "/tmp/claude-0/s/417775232687/scratchpad/f3a11/full3-44/blender-4.4.0/iron_loader/fuzion/fixtures/sh26_armpack_truncated_irradiance.arm" has 26 values, expected 27 |
| `c10.loader.fuzion.scenes.gameplay_forward` | PASS | 20 exported files through Data.getSceneRaw: 78 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_deferred` | PASS | 20 exported files through Data.getSceneRaw: 78 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.gameplay_binary` | PASS | 20 exported files through Data.getSceneRaw: 78 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.npr_twirl` | PASS | 5 exported files through Data.getSceneRaw: 12 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_transfer` | PASS | 5 exported files through Data.getSceneRaw: 12 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.fuzion.scenes.lit_states` | PASS | 12 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 13 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_1` | PASS | 31 exported files through Data.getSceneRaw: 164 typed-array fields hold the file's values, 29 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_4` | PASS | 31 exported files through Data.getSceneRaw: 170 typed-array fields hold the file's values, 32 object transforms load |
| `c10.loader.fuzion.scenes.perf_lights_16` | PASS | 31 exported files through Data.getSceneRaw: 194 typed-array fields hold the file's values, 44 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_off` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_on` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.perf_cull_stockshadow` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_sun_forward` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_sun_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_point_forward` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_point_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_spot_forward` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_spot_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_lights_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_lights_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadows_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_atlas_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadowspot_forward` | PASS | 7 exported files through Data.getSceneRaw: 21 typed-array fields hold the file's values, 5 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_shadowpoint_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_rig_forward` | PASS | 10 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_mix_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_mix_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_principled_forward` | PASS | 7 exported files through Data.getSceneRaw: 21 typed-array fields hold the file's values, 5 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_many_forward` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_many_deferred` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_cull_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_cull_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoclip_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoclip_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshift_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshift_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshiftonly_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshiftonly_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthooff_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthooff_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadow_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadow_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadowoff_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoshadowoff_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworld_forward` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworld_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshift_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshift_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshiftonly_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshiftonly_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldoff_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldoff_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_forward` | PASS | 11 exported files through Data.getSceneRaw: 37 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_deferred` | PASS | 11 exported files through Data.getSceneRaw: 37 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofill_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofill_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshift_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshift_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshiftonly_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshiftonly_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilloff_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilloff_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilltransparent_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilltransparent_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthosky_forward` | PASS | 15 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthosky_deferred` | PASS | 15 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenv_forward` | PASS | 17 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenv_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenvoff_forward` | PASS | 17 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenvoff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillpost_forward` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillpost_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshadow_forward` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshadow_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_info_forward` | PASS | 21 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_info_deferred` | PASS | 21 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infospot_forward` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infospot_deferred` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infowindow_forward` | PASS | 21 exported files through Data.getSceneRaw: 61 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infowindow_deferred` | PASS | 21 exported files through Data.getSceneRaw: 61 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infodim_forward` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infodim_deferred` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infomany_forward` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infomany_deferred` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infogroups_forward` | PASS | 52 exported files through Data.getSceneRaw: 183 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infogroups_deferred` | PASS | 52 exported files through Data.getSceneRaw: 183 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_inforig_forward` | PASS | 10 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infoenv_forward` | PASS | 23 exported files through Data.getSceneRaw: 65 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.reproduced_on_stock.loader` | PASS | TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `c10.loader.stock_armpack_irradiance` | PASS | stock Iron reads ArmPack irradiance correctly (the binary path the fix leaves unchanged) |
| `c10.loader.stock.scenes.gameplay_forward` | XFAIL | known stock defect C10: 12/20 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_deferred` | XFAIL | known stock defect C10: 12/20 files fail, e.g. AVTest.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+23 more); Level2.json: |
| `c10.loader.stock.scenes.gameplay_binary` | PASS | 20 exported files through Data.getSceneRaw: 78 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.npr_twirl` | XFAIL | known stock defect C10: 2/5 files fail, e.g. NPRTwirl.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+5 more); mesh_TwirlP |
| `c10.loader.stock.scenes.lit_transfer` | PASS | 5 exported files through Data.getSceneRaw: 12 typed-array fields hold the file's values, 2 object transforms load |
| `c10.loader.stock.scenes.lit_states` | PASS | 12 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 13 object transforms load |
| `c10.loader.stock.scenes.perf_lights_1` | PASS | 31 exported files through Data.getSceneRaw: 164 typed-array fields hold the file's values, 29 object transforms load |
| `c10.loader.stock.scenes.perf_lights_4` | PASS | 31 exported files through Data.getSceneRaw: 170 typed-array fields hold the file's values, 32 object transforms load |
| `c10.loader.stock.scenes.perf_lights_16` | PASS | 31 exported files through Data.getSceneRaw: 194 typed-array fields hold the file's values, 44 object transforms load |
| `c10.loader.stock.scenes.perf_cull_off` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.perf_cull_on` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.perf_cull_stockshadow` | PASS | 43 exported files through Data.getSceneRaw: 230 typed-array fields hold the file's values, 40 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_forward_off` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_forward_on` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_deferred_off` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_deferred_on` | PASS | 15 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_sun_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_sun_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_point_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_point_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_spot_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+11 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_spot_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_lights_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_lights_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_shadows_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_atlas_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_shadowspot_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+14 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_shadowpoint_deferred` | PASS | 7 exported files through Data.getSceneRaw: 19 typed-array fields hold the file's values, 4 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_rig_forward` | XFAIL | known stock defect C10: 6/10 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+14 more); action_AV_Rig |
| `c10.loader.stock.scenes.lit_s2r_mix_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_mix_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_principled_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+14 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_many_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+42 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_many_deferred` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_cull_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+22 more); mesh_Cull_Ba |
| `c10.loader.stock.scenes.lit_s2r_cull_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoclip_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoclip_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshift_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoshift_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshiftonly_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoshiftonly_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthooff_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthooff_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshadow_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_orthoshadow_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoshadowoff_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_orthoshadowoff_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworld_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoworld_deferred` | PASS | 15 exported files through Data.getSceneRaw: 45 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshift_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshift_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshiftonly_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshiftonly_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworldoff_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthoworldoff_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_toon_forward` | XFAIL | known stock defect C10: 5/11 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+22 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_toon_deferred` | PASS | 11 exported files through Data.getSceneRaw: 37 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofill_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofill_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshift_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofillshift_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshiftonly_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofillshiftonly_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofilloff_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofilloff_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofilltransparent_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofilltransparent_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthosky_forward` | XFAIL | known stock defect C10: 7/15 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthosky_deferred` | PASS | 15 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoenv_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); c20_env_ir |
| `c10.loader.stock.scenes.lit_s2r_orthoenv_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoenvoff_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); c20_env_ir |
| `c10.loader.stock.scenes.lit_s2r_orthoenvoff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillpost_forward` | XFAIL | known stock defect C10: 8/17 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); mesh_C18_F |
| `c10.loader.stock.scenes.lit_s2r_orthofillpost_deferred` | PASS | 17 exported files through Data.getSceneRaw: 51 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshadow_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); mesh_S2R_Pla |
| `c10.loader.stock.scenes.lit_s2r_orthofillshadow_deferred` | PASS | 7 exported files through Data.getSceneRaw: 25 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_info_forward` | XFAIL | known stock defect C10: 10/21 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+32 more); mesh_Info_Am |
| `c10.loader.stock.scenes.lit_s2r_info_deferred` | PASS | 21 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infospot_forward` | XFAIL | known stock defect C10: 10/21 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); mesh_Info_Am |
| `c10.loader.stock.scenes.lit_s2r_infospot_deferred` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infowindow_forward` | XFAIL | known stock defect C10: 10/21 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+26 more); mesh_Info_Am |
| `c10.loader.stock.scenes.lit_s2r_infowindow_deferred` | PASS | 21 exported files through Data.getSceneRaw: 61 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infodim_forward` | XFAIL | known stock defect C10: 10/21 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); mesh_Info_Am |
| `c10.loader.stock.scenes.lit_s2r_infodim_deferred` | PASS | 21 exported files through Data.getSceneRaw: 63 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infomany_forward` | XFAIL | known stock defect C10: 3/7 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+42 more); mesh_Info_Gr |
| `c10.loader.stock.scenes.lit_s2r_infomany_deferred` | PASS | 7 exported files through Data.getSceneRaw: 49 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infogroups_forward` | XFAIL | known stock defect C10: 29/52 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+72 more); mesh_Grp_Def |
| `c10.loader.stock.scenes.lit_s2r_infogroups_deferred` | PASS | 52 exported files through Data.getSceneRaw: 183 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_inforig_forward` | XFAIL | known stock defect C10: 6/10 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+14 more); action_AV_Rig |
| `c10.loader.stock.scenes.lit_s2r_infoenv_forward` | XFAIL | known stock defect C10: 11/23 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); c20_env_irra |
| `c10.loader.stock.scenes.perf_info_1_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_info` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_s2r` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_info` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_s2r` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 66 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 72 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_groups` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_groups` | PASS | 15 exported files through Data.getSceneRaw: 96 typed-array fields hold the file's values, 27 object transforms load |
| `parity.twirl.glsl_fuzion_vs_analytic` | PASS | Armory-generated vert+frag on llvmpipe (LLVM 20.1.2, 256 bits): identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.sensitivity_stock_differs` | PASS | differs as expected: identical pixels 50.0%, mean dE_OK 50.0, over-threshold 50.0%, SSIM 0.23019 |
| `parity.twirl.glsl_goo_nodes_vs_fuzion` | PASS | Goo Engine's node_twirl/node_tex_checker vs Fuzion, same GPU: identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.glsl_goo_nodes_vs_analytic` | PASS | identical pixels 100.0%, mean dE_OK 0.0, over-threshold 0.0%, SSIM 1.0 |
| `parity.twirl.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.twirl.goo_render_vs_analytic` | SKIP | no --goo-render requested |
| `parity.transfer.fuzion_tonemap_standard` | PASS | lit_transfer exported with tonemap Standard (sRGB) |
| `parity.transfer.krom_vs_standard` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.transfer.goo_render_vs_standard` | SKIP | no --goo-render requested |
| `npr.s2r.lit_s2r_sun_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_sun_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_sun_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_sun_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_sun_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_sun_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_point_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_point_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_point_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_point_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_point_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_point_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_spot_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_spot_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_spot_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_spot_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_spot_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_spot_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_lights_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_lights_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_lights_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_lights_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_lights_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_lights_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadows_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_shadows_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadows_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_atlas_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_atlas_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_atlas_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadowspot_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_shadowspot_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadowspot_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_shadowpoint_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_shadowpoint_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_shadowpoint_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_rig_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_armskin_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_rig_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_rig_forward.skinned_face_normals` | PASS | face normals: {'S2R_Plane_Mat_mesh.frag.glsl': False, 'S2R_Sphere_Mat_armskin_mesh.frag.glsl': True}; two-sided flip handled: {'S2R_Sphere_Mat_armskin_mesh.frag.glsl': True}; body normals domain FACE |
| `npr.s2r.lit_s2r_rig_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_mix_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_mix_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_mix_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_mix_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_mix_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_mix_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_principled_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_principled_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_principled_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_many_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 16 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_many_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_many_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_many_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 16 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_many_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_many_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_cull_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_BallOff_Mat_mesh.frag.glsl', 'S2R_BallOn_Mat_mesh.frag.glsl', 'S2R_BowlOff_Mat_mesh.frag.glsl', 'S2R_BowlOn_Mat_mesh.frag.glsl', 'S2R_Plane_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_cull_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_cull_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_cull_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_BallOff_Mat_fz_forward.frag.glsl', 'S2R_BallOn_Mat_fz_forward.frag.glsl', 'S2R_BowlOff_Mat_fz_forward.frag.glsl', 'S2R_BowlOn_Mat_fz_forward.frag.glsl', 'S2R_Plane_Mat_fz_forward.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_cull_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_cull_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoclip_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoclip_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoclip_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoclip_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoclip_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoclip_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshift_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshift_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshift_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshift_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshift_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshift_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshiftonly_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshiftonly_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthooff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthooff_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthooff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthooff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthooff_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthooff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadow_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshadow_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadow_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadow_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshadow_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadow_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadowoff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthoshadowoff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworld_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworld_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworld_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworld_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworld_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworld_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldshift_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldshift_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldshift_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldshift_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldshift_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldshift_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldshiftonly_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldshiftonly_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldshiftonly_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldshiftonly_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldshiftonly_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldshiftonly_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldoff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldoff_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldoff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoworldoff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthoworldoff_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoworldoff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_toon_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_toon_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_toon_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_toon_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_toon_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_toon_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofill_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofill_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofill_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofill_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofill_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofill_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshift_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshift_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshift_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshift_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshift_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshift_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshiftonly_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshiftonly_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshiftonly_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshiftonly_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshiftonly_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshiftonly_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofilloff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofilloff_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofilloff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofilloff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofilloff_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofilloff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofilltransparent_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofilltransparent_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofilltransparent_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofilltransparent_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofilltransparent_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofilltransparent_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthosky_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient False (sky world) |
| `npr.s2r.lit_s2r_orthosky_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthosky_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthosky_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient False (sky world) |
| `npr.s2r.lit_s2r_orthosky_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthosky_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoenv_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient False (env world) |
| `npr.s2r.lit_s2r_orthoenv_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoenv_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoenv_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient False (env world) |
| `npr.s2r.lit_s2r_orthoenv_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoenv_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoenvoff_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient False (env world) |
| `npr.s2r.lit_s2r_orthoenvoff_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoenvoff_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthoenvoff_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient False (env world) |
| `npr.s2r.lit_s2r_orthoenvoff_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthoenvoff_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillpost_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_mesh.frag.glsl', 'S2R_C18_Ground_Mat_mesh.frag.glsl', 'S2R_C18_Lamp_Mat_mesh.frag.glsl', 'S2R_C18_Pit_Mat_mesh.frag.glsl', 'S2R_C18_Roof_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillpost_forward.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillpost_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillpost_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_C18_Far_Mat_fz_forward.frag.glsl', 'S2R_C18_Ground_Mat_fz_forward.frag.glsl', 'S2R_C18_Lamp_Mat_fz_forward.frag.glsl', 'S2R_C18_Pit_Mat_fz_forward.frag.glsl', 'S2R_C18_Roof_Mat_fz_forward.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillpost_deferred.view_vector` | PASS | 5 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillpost_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshadow_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_mesh.frag.glsl', 'S2R_Sphere_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshadow_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshadow_forward.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_orthofillshadow_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_Plane_Mat_fz_forward.frag.glsl', 'S2R_Sphere_Mat_fz_forward.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_orthofillshadow_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_orthofillshadow_deferred.stock_rejects` | PASS | stock Armory reports Shader to RGB as not supported |
| `npr.s2r.lit_s2r_info_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_mesh.frag.glsl', 'S2R_InfoCast_Mat_mesh.frag.glsl', 'S2R_InfoDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl', 'S2R_InfoMix_Mat_mesh.frag.glsl', 'S2R_InfoPlain_Mat_mesh.frag.glsl', 'S2R_InfoToonDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoToonHL_Mat_mesh.frag.glsl']; 4 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_info_forward.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_info_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'S2R_InfoCast_Mat_fz_forward.frag.glsl', 'S2R_InfoDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoGround_Mat_fz_forward.frag.glsl', 'S2R_InfoHalfLambert_Mat_fz_forward.frag.glsl', 'S2R_InfoMix_Mat_fz_forward.frag.glsl', 'S2R_InfoPlain_Mat_fz_forward.frag.glsl', 'S2R_InfoToonDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoToonHL_Mat_fz_forward.… |
| `npr.s2r.lit_s2r_info_deferred.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infospot_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_mesh.frag.glsl', 'S2R_InfoCast_Mat_mesh.frag.glsl', 'S2R_InfoDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl', 'S2R_InfoMix_Mat_mesh.frag.glsl', 'S2R_InfoPlain_Mat_mesh.frag.glsl', 'S2R_InfoToonDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoToonHL_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_infospot_forward.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infospot_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'S2R_InfoCast_Mat_fz_forward.frag.glsl', 'S2R_InfoDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoGround_Mat_fz_forward.frag.glsl', 'S2R_InfoHalfLambert_Mat_fz_forward.frag.glsl', 'S2R_InfoMix_Mat_fz_forward.frag.glsl', 'S2R_InfoPlain_Mat_fz_forward.frag.glsl', 'S2R_InfoToonDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoToonHL_Mat_fz_forward.… |
| `npr.s2r.lit_s2r_infospot_deferred.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infowindow_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_mesh.frag.glsl', 'S2R_InfoCast_Mat_mesh.frag.glsl', 'S2R_InfoDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl', 'S2R_InfoMix_Mat_mesh.frag.glsl', 'S2R_InfoPlain_Mat_mesh.frag.glsl', 'S2R_InfoToonDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoToonHL_Mat_mesh.frag.glsl']; 1 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_infowindow_forward.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infowindow_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'S2R_InfoCast_Mat_fz_forward.frag.glsl', 'S2R_InfoDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoGround_Mat_fz_forward.frag.glsl', 'S2R_InfoHalfLambert_Mat_fz_forward.frag.glsl', 'S2R_InfoMix_Mat_fz_forward.frag.glsl', 'S2R_InfoPlain_Mat_fz_forward.frag.glsl', 'S2R_InfoToonDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoToonHL_Mat_fz_forward.… |
| `npr.s2r.lit_s2r_infowindow_deferred.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infodim_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_mesh.frag.glsl', 'S2R_InfoCast_Mat_mesh.frag.glsl', 'S2R_InfoDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl', 'S2R_InfoMix_Mat_mesh.frag.glsl', 'S2R_InfoPlain_Mat_mesh.frag.glsl', 'S2R_InfoToonDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoToonHL_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_infodim_forward.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infodim_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'S2R_InfoCast_Mat_fz_forward.frag.glsl', 'S2R_InfoDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoGround_Mat_fz_forward.frag.glsl', 'S2R_InfoHalfLambert_Mat_fz_forward.frag.glsl', 'S2R_InfoMix_Mat_fz_forward.frag.glsl', 'S2R_InfoPlain_Mat_fz_forward.frag.glsl', 'S2R_InfoToonDiffuse_Mat_fz_forward.frag.glsl', 'S2R_InfoToonHL_Mat_fz_forward.… |
| `npr.s2r.lit_s2r_infodim_deferred.view_vector` | PASS | 9 lit-node shaders |
| `npr.s2r.lit_s2r_infomany_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl']; 16 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_infomany_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_infomany_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoGround_Mat_fz_forward.frag.glsl', 'S2R_InfoHalfLambert_Mat_fz_forward.frag.glsl']; 16 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_infomany_deferred.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_infogroups_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'S2R_GrpDefaultDiffuse_Mat_mesh.frag.glsl', 'S2R_GrpDefaultHL_Mat_mesh.frag.glsl', 'S2R_GrpIgnoreDefaultShadowCast_Mat_mesh.frag.glsl', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat_mesh.frag.glsl', 'S2R_GrpIgnoreDefaultShadowHL_Mat_mesh.frag.glsl', 'S2R_GrpIgnoreShadowCast_Mat_mesh.frag.glsl', 'S2R_GrpIgnoreShadowDiffuse_Mat_mesh.frag.glsl', 'S… |
| `npr.s2r.lit_s2r_infogroups_forward.view_vector` | PASS | 21 lit-node shaders |
| `npr.s2r.lit_s2r_infogroups_deferred.fuzion_translates` | PASS | lit-node shaders ['S2R_GrpDefaultCast_Mat_fz_forward.frag.glsl', 'S2R_GrpDefaultDiffuse_Mat_fz_forward.frag.glsl', 'S2R_GrpDefaultHL_Mat_fz_forward.frag.glsl', 'S2R_GrpIgnoreDefaultShadowCast_Mat_fz_forward.frag.glsl', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat_fz_forward.frag.glsl', 'S2R_GrpIgnoreDefaultShadowHL_Mat_fz_forward.frag.glsl', 'S2R_GrpIgnoreShadowCast_Mat_fz_forward.frag.glsl', 'S2R_GrpI… |
| `npr.s2r.lit_s2r_infogroups_deferred.view_vector` | PASS | 21 lit-node shaders |
| `npr.s2r.lit_s2r_inforig_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoRig_Mat_armskin_mesh.frag.glsl', 'S2R_Plane_Mat_mesh.frag.glsl']; 2 lights, world ambient True (plain world) |
| `npr.s2r.lit_s2r_inforig_forward.view_vector` | PASS | 2 lit-node shaders |
| `npr.s2r.lit_s2r_inforig_forward.skinned_face_normals` | PASS | face normals: {'S2R_InfoRig_Mat_armskin_mesh.frag.glsl': True, 'S2R_Plane_Mat_mesh.frag.glsl': False}; two-sided flip handled: {'S2R_InfoRig_Mat_armskin_mesh.frag.glsl': True}; body normals domain FACE |
| `npr.s2r.lit_s2r_infoenv_forward.fuzion_translates` | PASS | lit-node shaders ['S2R_InfoAmbient_Mat_mesh.frag.glsl', 'S2R_InfoCast_Mat_mesh.frag.glsl', 'S2R_InfoDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoGround_Mat_mesh.frag.glsl', 'S2R_InfoHalfLambert_Mat_mesh.frag.glsl', 'S2R_InfoMix_Mat_mesh.frag.glsl', 'S2R_InfoPlain_Mat_mesh.frag.glsl', 'S2R_InfoToonDiffuse_Mat_mesh.frag.glsl', 'S2R_InfoToonHL_Mat_mesh.frag.glsl']; 2 lights, world ambient False (env world) |
| `npr.s2r.lit_s2r_infoenv_forward.view_vector` | PASS | 9 lit-node shaders |
| `parity.s2r.lit_s2r_sun_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 94.3138% of pixels change by more than dE_OK 2 (least: sun_turned_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_sun_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0128, worst over-threshold 0.013%, lowest identical pixels 95.7794% |
| `parity.s2r.lit_s2r_sun_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_sun_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_sun_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 94.3138% of pixels change by more than dE_OK 2 (least: sun_turned_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_sun_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0128, worst over-threshold 0.013%, lowest identical pixels 95.7794% |
| `parity.s2r.lit_s2r_sun_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_sun_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_point_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 85.4321% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_point_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0124, worst over-threshold 0.0187%, lowest identical pixels 96.1338% |
| `parity.s2r.lit_s2r_point_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_point_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_point_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 85.4321% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_point_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0124, worst over-threshold 0.0187%, lowest identical pixels 96.1338% |
| `parity.s2r.lit_s2r_point_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_point_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_spot_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 4.5532% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_spot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0145, worst over-threshold 0.0145%, lowest identical pixels 95.1775% |
| `parity.s2r.lit_s2r_spot_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_spot_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_spot_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 4.5532% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_spot_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0145, worst over-threshold 0.0145%, lowest identical pixels 95.1775% |
| `parity.s2r.lit_s2r_spot_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_spot_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_lights_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_lights_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.021%, lowest identical pixels 93.7393% |
| `parity.s2r.lit_s2r_lights_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_lights_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_lights_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_lights_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.021%, lowest identical pixels 93.7393% |
| `parity.s2r.lit_s2r_lights_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_lights_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_shadows_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadows_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_shadows_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_shadows_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_atlas_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_atlas_deferred.glsl_vs_analytic` | SKIP | the shadow-map atlas is not modelled by lit_scene_check (this scene is checked in Krom) |
| `parity.s2r.lit_s2r_atlas_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_atlas_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_shadowspot_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 4.2385% of pixels change by more than dE_OK 2 (least: spot_turned/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadowspot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0127, worst over-threshold 0.0119%, lowest identical pixels 94.8815% (outside the 3 px shadow-edge band); band: worst 0.8534% over dE_OK 10.0 (limit 10.0%), worst mean 0.2818 |
| `parity.s2r.lit_s2r_shadowspot_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_shadowspot_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_shadowpoint_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 56.0329% of pixels change by more than dE_OK 2 (least: point_moved_b/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_shadowpoint_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 4 states; worst mean dE_OK 0.0102, worst over-threshold 0.0303%, lowest identical pixels 96.1879% (outside the 3 px shadow-edge band); band: worst 3.1603% over dE_OK 10.0 (limit 10.0%), worst mean 1.0707 |
| `parity.s2r.lit_s2r_shadowpoint_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_shadowpoint_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_rig_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_mix_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.3984% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_mix_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.013, worst over-threshold 0.0122%, lowest identical pixels 95.4861% |
| `parity.s2r.lit_s2r_mix_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_mix_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_mix_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.3984% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_mix_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.013, worst over-threshold 0.0122%, lowest identical pixels 95.4861% |
| `parity.s2r.lit_s2r_mix_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_mix_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_principled_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_many_forward.every_light_visible` | PASS | 16 lights; without any one of them at least 5.6606% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_many_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0219, worst over-threshold 0.0397%, lowest identical pixels 90.8928% |
| `parity.s2r.lit_s2r_many_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_many_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_many_deferred.every_light_visible` | PASS | 16 lights; without any one of them at least 5.6606% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_many_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0219, worst over-threshold 0.0397%, lowest identical pixels 90.8936% |
| `parity.s2r.lit_s2r_many_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_many_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_cull_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 52.3319% of pixels change by more than dE_OK 2 (least: point_moved/CullPoint; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_cull_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0043, worst over-threshold 0.0096%, lowest identical pixels 98.5724% (outside the 3 px shadow-edge band); band: worst 3.1197% over dE_OK 10.0 (limit 10.0%), worst mean 1.1317; 6318 pix… |
| `parity.s2r.lit_s2r_cull_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_cull_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_cull_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 52.3319% of pixels change by more than dE_OK 2 (least: point_moved/CullPoint; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_cull_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0043, worst over-threshold 0.0096%, lowest identical pixels 98.5724% (outside the 3 px shadow-edge band); band: worst 3.1197% over dE_OK 10.0 (limit 10.0%), worst mean 1.1317; 6318 pix… |
| `parity.s2r.lit_s2r_cull_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_cull_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthoshadow_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadow_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthoshadow_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthoshadow_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadow_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthoshadow_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthoshadowoff_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthoshadowoff_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_toon_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_toon_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.021%, lowest identical pixels 93.7393% |
| `parity.s2r.lit_s2r_toon_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_toon_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_toon_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4655% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_toon_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.021%, lowest identical pixels 93.7393% |
| `parity.s2r.lit_s2r_toon_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_toon_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthofillshadow_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthofillshadow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthofillshadow_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthofillshadow_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.03%, lowest identical pixels 94.7806% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_info_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 10.009% of pixels change by more than dE_OK 2 (least: spot_moved/Point2; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_info_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[2]; 5 states; worst mean dE_OK 0.0064, worst over-threshold 0.0602%, lowest identical pixels 99.3943% (outside the 3 px shadow-edge band); band: worst 2.5557% over dE_OK 10.0 (limit 10… |
| `parity.s2r.lit_s2r_info_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_info_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_info_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 10.009% of pixels change by more than dE_OK 2 (least: spot_moved/Point2; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_info_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[2]; 5 states; worst mean dE_OK 0.0064, worst over-threshold 0.0602%, lowest identical pixels 99.3943% (outside the 3 px shadow-edge band); band: worst 2.5557% over dE_OK 10.0 (limit 10… |
| `parity.s2r.lit_s2r_info_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_info_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infospot_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 44.5087% of pixels change by more than dE_OK 2 (least: spot_moved_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infospot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0042, worst over-threshold 0.0091%, lowest identical pixels 99.4861% (outside the 3 px shadow-edge band); band: worst 1.1529% over dE_OK 10.0 (limit 10.0%), worst mean 0.4529 |
| `parity.s2r.lit_s2r_infospot_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infospot_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infospot_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 44.5087% of pixels change by more than dE_OK 2 (least: spot_moved_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infospot_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0042, worst over-threshold 0.0091%, lowest identical pixels 99.4861% (outside the 3 px shadow-edge band); band: worst 1.1529% over dE_OK 10.0 (limit 10.0%), worst mean 0.4529 |
| `parity.s2r.lit_s2r_infospot_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infospot_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infowindow_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 88.0035% of pixels change by more than dE_OK 2 (least: point_moved_a/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infowindow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0054, worst over-threshold 0.0145%, lowest identical pixels 99.3988% |
| `parity.s2r.lit_s2r_infowindow_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infowindow_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infowindow_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 88.0035% of pixels change by more than dE_OK 2 (least: point_moved_a/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infowindow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0054, worst over-threshold 0.0145%, lowest identical pixels 99.3988% |
| `parity.s2r.lit_s2r_infowindow_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infowindow_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infodim_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 89.7888% of pixels change by more than dE_OK 2 (least: dim_recoloured/DimA; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infodim_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0048, worst over-threshold 0.0116%, lowest identical pixels 99.576% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.054 |
| `parity.s2r.lit_s2r_infodim_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infodim_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infodim_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 89.7888% of pixels change by more than dE_OK 2 (least: dim_recoloured/DimA; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infodim_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0048, worst over-threshold 0.0116%, lowest identical pixels 99.576% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.054 |
| `parity.s2r.lit_s2r_infodim_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infodim_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infomany_forward.every_light_visible` | PASS | 16 lights; without any one of them at least 13.6108% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infomany_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0035, worst over-threshold 0.0122%, lowest identical pixels 99.3134% |
| `parity.s2r.lit_s2r_infomany_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infomany_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infomany_deferred.every_light_visible` | PASS | 16 lights; without any one of them at least 13.6108% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infomany_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0035, worst over-threshold 0.0122%, lowest identical pixels 99.3134% |
| `parity.s2r.lit_s2r_infomany_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infomany_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infogroups_forward.every_light_visible` | PASS | 5 lights; without any one of them at least 6.8535% of pixels change by more than dE_OK 2 (least: solo_sun/GrpLost (if lit anyway); must exceed 2.0%), so a light the game leaves out fails the comparisons; lights the light groups exclude from every node, compared lit anyway: a game that lights with them fails the comparisons |
| `parity.s2r.lit_s2r_infogroups_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[3]; 8 states; worst mean dE_OK 0.6686, worst over-threshold 0.8365%, lowest identical pixels 98.7958% (outside the 3 px shadow-edge band); band: worst 7.1017% over dE_OK 10.0 (limit 10… |
| `parity.s2r.lit_s2r_infogroups_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infogroups_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infogroups_deferred.every_light_visible` | PASS | 5 lights; without any one of them at least 6.8535% of pixels change by more than dE_OK 2 (least: solo_sun/GrpLost (if lit anyway); must exceed 2.0%), so a light the game leaves out fails the comparisons; lights the light groups exclude from every node, compared lit anyway: a game that lights with them fails the comparisons |
| `parity.s2r.lit_s2r_infogroups_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the opengl bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[3]; 8 states; worst mean dE_OK 0.6686, worst over-threshold 0.8365%, lowest identical pixels 98.7958% (outside the 3 px shadow-edge band); band: worst 7.1017% over dE_OK 10.0 (limit 10… |
| `parity.s2r.lit_s2r_infogroups_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.s2r.lit_s2r_infogroups_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_inforig_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.s2r.lit_s2r_infoenv_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `shaderinfo.lit_s2r_info_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_info_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_info_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_info_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_info_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_info_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infospot_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infospot_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infospot_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infospot_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infospot_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infospot_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infowindow_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infowindow_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infowindow_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infowindow_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infowindow_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infowindow_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infodim_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infodim_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infodim_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infodim_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infodim_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infodim_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infomany_forward.fuzion_translates` | PASS | 2 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infomany_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infomany_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infomany_deferred.fuzion_translates` | PASS | 2 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infomany_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infomany_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infogroups_forward.fuzion_translates` | PASS | 21 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infogroups_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infogroups_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infogroups_deferred.fuzion_translates` | PASS | 21 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infogroups_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infogroups_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_inforig_forward.fuzion_translates` | PASS | 1 shaders with one fz_shader_info or fz_shader_info_g call each; 1 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_inforig_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_inforig_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infoenv_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infoenv_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (CUSTOM) as not supported |
| `shaderinfo.lit_s2r_infoenv_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.info_fallback_forward.d25_fallbacks` | PASS | S2R_InfoSelfShadows_Mat: warned as expected; 1 shaders equal to S2R_InfoSelfShadowsTwin_Mat's; S2R_InfoMatGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoMatGroupsTwin_Mat's; S2R_InfoOwnGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoOwnGroupsTwin_Mat's; S2R_InfoShadowID_Mat: warned as expect… |
| `shaderinfo.info_fallback_deferred.d25_fallbacks` | PASS | S2R_InfoSelfShadows_Mat: warned as expected; 1 shaders equal to S2R_InfoSelfShadowsTwin_Mat's; S2R_InfoMatGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoMatGroupsTwin_Mat's; S2R_InfoOwnGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoOwnGroupsTwin_Mat's; S2R_InfoShadowID_Mat: warned as expect… |
| `shaderinfo.lit_s2r_info_forward.toon_threshold` | PASS | sources ['glsl']: worst 0.0291% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_info_forward.negative_controls` | PASS | 30 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped, world_strength_ignored) |
| `shaderinfo.lit_s2r_info_deferred.toon_threshold` | PASS | sources ['glsl']: worst 0.0291% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_info_deferred.negative_controls` | PASS | 30 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped, world_strength_ignored) |
| `shaderinfo.lit_s2r_infospot_forward.toon_threshold` | PASS | sources ['glsl']: worst 0.0436% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infospot_forward.negative_controls` | PASS | 20 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infospot_deferred.toon_threshold` | PASS | sources ['glsl']: worst 0.0436% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infospot_deferred.negative_controls` | PASS | 20 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infowindow_forward.toon_threshold` | PASS | sources ['glsl']: worst 0.0% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infowindow_forward.negative_controls` | PASS | 16 comparisons against a reference with one of Goo's rules broken, every one rejected (cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infowindow_deferred.toon_threshold` | PASS | sources ['glsl']: worst 0.0% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infowindow_deferred.negative_controls` | PASS | 16 comparisons against a reference with one of Goo's rules broken, every one rejected (cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infodim_forward.toon_threshold` | PASS | sources ['glsl']: worst 0.0145% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infodim_forward.negative_controls` | PASS | 18 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, sum_denominator, upper_words_dropped) |
| `shaderinfo.lit_s2r_infodim_deferred.toon_threshold` | PASS | sources ['glsl']: worst 0.0145% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infodim_deferred.negative_controls` | PASS | 18 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, sum_denominator, upper_words_dropped) |
| `shaderinfo.lit_s2r_infomany_forward.negative_controls` | PASS | 9 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infomany_deferred.negative_controls` | PASS | 9 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infogroups_forward.negative_controls` | PASS | 80 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, groups_ignored, ignore_default_shadow_ignored, ignore_shadow_ignored, light_set_for_shadows, material_set_for_own, sign_bit_dropped, unshadowed_in_sums, upper_words_dropped) |
| `shaderinfo.lit_s2r_infogroups_deferred.negative_controls` | PASS | 80 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, groups_ignored, ignore_default_shadow_ignored, ignore_shadow_ignored, light_set_for_shadows, material_set_for_own, sign_bit_dropped, unshadowed_in_sums, upper_words_dropped) |
| `shaderinfo.negative_controls_cover_every_rule` | PASS | averaged_half_lambert: 46 states; cone_ignored: 48 states; groups_ignored: 16 states; ignore_default_shadow_ignored: 16 states; ignore_shadow_ignored: 16 states; light_set_for_shadows: 16 states; material_set_for_own: 16 states; shadowed_diffuse: 32 states; sign_bit_dropped: 54 states; sum_denominator: 6 states; unshadowed_in_sums: 16 states; upper_words_dropped: 54 states; world_strength_ignored… |
| `infogroups.lit_s2r_infogroups_forward.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.lit_s2r_infogroups_forward.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.lit_s2r_infogroups_forward.generated_sets` | PASS | 21 of 21 nodes call fz_shader_info_g with their canonical light and shadow sets; the export notes name the lights each leaves out |
| `infogroups.lit_s2r_infogroups_forward.properties_unchanged` | PASS | .blend unchanged (6d2bf49d9ef2); names and flags unchanged; stored bits unchanged |
| `infogroups.lit_s2r_infogroups_forward.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.lit_s2r_infogroups_forward.contribution` | PASS | sources ['analytic', 'glsl']: each solo light changes the Diffuse Shading spheres it reaches (at least 20.0% of pixels), nothing whose node leaves it out and no Cast Shadows surface that takes it without its shadows (at most 1.0%) |
| `infogroups.lit_s2r_infogroups_forward.goo_session_sets` | SKIP | no Goo Engine render (--goo-render with Goo Engine) |
| `infogroups.lit_s2r_infogroups_deferred.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.lit_s2r_infogroups_deferred.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.lit_s2r_infogroups_deferred.generated_sets` | PASS | 21 of 21 nodes call fz_shader_info_g with their canonical light and shadow sets; the export notes name the lights each leaves out |
| `infogroups.lit_s2r_infogroups_deferred.properties_unchanged` | PASS | .blend unchanged (31174b2b7228); names and flags unchanged; stored bits unchanged |
| `infogroups.lit_s2r_infogroups_deferred.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.lit_s2r_infogroups_deferred.contribution` | PASS | sources ['analytic', 'glsl']: each solo light changes the Diffuse Shading spheres it reaches (at least 20.0% of pixels), nothing whose node leaves it out and no Cast Shadows surface that takes it without its shadows (at most 1.0%) |
| `infogroups.lit_s2r_infogroups_deferred.goo_session_sets` | SKIP | no Goo Engine render (--goo-render with Goo Engine) |
| `infogroups.info_session_b.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.info_session_b.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.info_session_b.properties_unchanged` | PASS | .blend unchanged (dba52c644568); names and flags unchanged; stored bits unchanged |
| `infogroups.info_session_b.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.info_session_c.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.info_session_c.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.info_session_c.properties_unchanged` | PASS | .blend unchanged (2b7a7d49c514); names and flags unchanged; stored bits unchanged |
| `infogroups.info_session_c.stale_bits_warning` | PASS | stored bits stale for ['S2R_GrpNamedDiffuse_Mat'], warned for exactly those, worded as Goo's session numbering |
| `infogroups.sessions.identical_exports` | PASS | ['info_session_b', 'info_session_c'] export every compiled file byte for byte as lit_s2r_infogroups_forward (109 files) |
| `infogroups.sessions.numberings_differ` | PASS | 3 different stored numberings among 3 export sessions (bit positions of the single-name groups: {'lit_s2r_infogroups_forward': '{"g031": [49], "g040": [40], "g080": [0]}', 'info_session_b': '{"g031": [2], "g040": [34], "g080": [23]}', 'info_session_c': '{"g031": [32], "g040": [62], "g080": [44]}'}); every session recorded: {'lit_s2r_infogroups_forward': {'stored_numbering': {'g031': [49], 'g040':… |
| `groups.groups_s2r_deferred.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['S2R_GrpsLamp_Mat'] not named |
| `groups.groups_s2r_forward.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['S2R_GrpsLamp_Mat'] not named |
| `groups.identity_groups_deferred.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['Lamp_Mat'] not named |
| `groups.identity_groups_forward.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['Lamp_Mat'] not named |
| `f3.fuzion.f3_cache.subruns` | PASS | sub-runs completed in 9.27 s; no export error logged |
| `f3.fuzion.f3_cache.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_control.subruns` | PASS | sub-runs completed in 2.17 s; no export error logged |
| `f3.fuzion.f3_changes_json.subruns` | PASS | sub-runs completed in 17.63 s; no export error logged |
| `f3.fuzion.f3_changes_json.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_changes_binary.subruns` | PASS | sub-runs completed in 13.39 s; no export error logged |
| `f3.fuzion.f3_changes_binary.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_live.subruns` | PASS | sub-runs completed in 2.3 s; no export error logged |
| `f3.fuzion.f3_live.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_batch_fresh.subruns` | PASS | sub-runs completed in 0.04 s; no export error logged |
| `f3.fuzion.f3_batch_fresh.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_batch_cached.subruns` | PASS | sub-runs completed in 2.17 s; no export error logged |
| `f3.fuzion.f3_batch_cached.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_batch_control.subruns` | PASS | sub-runs completed in 2.04 s; no export error logged |
| `f3.fuzion.f3_batch_clean.subruns` | PASS | sub-runs completed in 2.01 s; no export error logged |
| `f3.fuzion.f3_batch_clean.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_nested.subruns` | PASS | sub-runs completed in 0.32 s; no export error logged |
| `f3.fuzion.f3_nested.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_perf_groups.subruns` | PASS | sub-runs completed in 2.82 s; no export error logged |
| `f3.fuzion.f3_perf_groups.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.fuzion.f3_perf_goofree.subruns` | PASS | sub-runs completed in 0.14 s; no export error logged |
| `f3.fuzion.f3_perf_goofree.hooks` | PASS | SDK patch 0018 present (extension_signature, extension_recache); Fuzion registered material_signature and material_recache |
| `f3.previous.f3_cache.subruns` | PASS | sub-runs completed in 8.3 s; no export error logged |
| `f3.previous.f3_control.subruns` | PASS | sub-runs completed in 2.13 s; no export error logged |
| `f3.previous.f3_changes_json.subruns` | PASS | sub-runs completed in 15.58 s; no export error logged |
| `f3.previous.f3_changes_binary.subruns` | PASS | sub-runs completed in 12.98 s; no export error logged |
| `f3.previous.f3_live.subruns` | PASS | sub-runs completed in 2.1 s; no export error logged |
| `f3.previous.f3_batch_fresh.subruns` | PASS | sub-runs completed in 0.03 s; no export error logged |
| `f3.previous.f3_batch_cached.subruns` | PASS | sub-runs completed in 2.02 s; no export error logged |
| `f3.previous.f3_batch_control.subruns` | PASS | sub-runs completed in 1.96 s; no export error logged |
| `f3.previous.f3_batch_clean.subruns` | PASS | sub-runs completed in 2.01 s; no export error logged |
| `f3.previous.f3_nested.subruns` | PASS | sub-runs completed in 0.44 s; no export error logged |
| `f3.previous.f3_perf_groups.subruns` | PASS | sub-runs completed in 3.01 s; no export error logged |
| `f3.previous.f3_perf_goofree.subruns` | PASS | sub-runs completed in 0.21 s; no export error logged |
| `f3.stock.f3_nested.subruns` | PASS | sub-runs completed in 0.24 s; no export error logged |
| `f3.a1.previous.shift_cached_stale` | PASS | FuzionSDK-si-2b (previous SDK), shift_cached, flags forced: 18 of 21 stale (want 18, as measured on the Linux stand-ins): ['S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat', 'S2R_GrpIgnoreDefaultShadowHL_Mat', 'S2R_GrpIgnoreShadowCast_Mat'] ... |
| `f3.a1.previous.fresh.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a1.previous.again_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a1.previous.clean_correct` | PASS | after Armory's Clean (arm.make.clean()) and an export: 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's - Clean verified as a workaround without batching on this platform |
| `f3.a2.fresh.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.again_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.again_cached.identical_to_fresh` | INFO | NOT equal (not an A2 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultD… |
| `f3.a2.shift_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.shift_cached.identical_to_fresh` | INFO | NOT equal (not an A2 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultD… |
| `f3.a2.shift_cleared.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.shift_cleared.identical_to_fresh` | INFO | NOT equal (not an A2 pass condition; recorded): 2 file(s) not equal to the fresh export's: differ [], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultDiffuse_Mat_shadowmap.vert.glsl'], only fresh []; F3A-10 comparison: raw NOT byte-identical: 0 differ [], 2 only in the cached export ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpD… |
| `f3.a2.unshift_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.unshift_cached.identical_to_fresh` | INFO | NOT equal (not an A2 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultD… |
| `f3.a2.reshift_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.reshift_cached.identical_to_fresh` | INFO | NOT equal (not an A2 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultD… |
| `f3.a2.clean.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a2.clean.identical_to_fresh` | INFO | equal: 109 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a2.rewrite_targets` | INFO | optimisation targets (predicted, R3 A2) all met as measured: again_cached: no material fragment shader written; shift_cached: fragment shaders written only for the 18 materials whose sets changed, none of the others; shift_cached: content changed in the fragment shaders of those materials only; unshift_cached: fragment shaders written only for the 18 materials whose sets changed, none of the othe… |
| `f3.a6.steps` | PASS | all 8 expected steps recorded exactly once, in order |
| `f3.a6.again_cached.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.again_cached_2.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.again_cached_3.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.rename_order_kept.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.light_edit_no_input.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.unrelated_material_edit.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.shift_cached.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 23 differ ['Shaders/F3_Unreached_Mat_data.json', 'Shaders/F3_Unrelated_Mat_data.json', 'Shaders/S2R_GrpDefaultCast_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Unreached_Mat_shadowmap.vert.glsl', 'Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 … |
| `f3.a6.again_cached.no_shader_rewrite` | PASS | 2 material shader file(s) written (raw), each a new C27-A duplicate vertex shader recognised by this step's comparison: ['F3_Unreached_Mat_shadowmap.vert.glsl', 'S2R_GrpDefaultCast_Mat_mesh.vert.glsl']; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.again_cached_2.no_shader_rewrite` | PASS | no material shader file (.glsl) written; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.again_cached_3.no_shader_rewrite` | PASS | no material shader file (.glsl) written; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.rename_order_kept.no_shader_rewrite` | PASS | no material shader file (.glsl) written; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.light_edit_no_input.no_shader_rewrite` | PASS | no material shader file (.glsl) written; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.unrelated_material_edit.no_shader_rewrite` | PASS | no material shader file (.glsl) written except F3_Unrelated_Mat's; fragment shaders written 0; render-path shaders written as on every export: ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl'] |
| `f3.a6.c27_stability` | PASS | stable: one complete, equivalent comparison per export; the same duplicates, of the same kind, in all three no-edit cached exports, none added, none gone, none written again; the same recognised classification: C27 duplicates per export: [2, 2, 2] (['F3_Unreached_Mat_shadowmap.vert.glsl C27-A', 'S2R_GrpDefaultCast_Mat_mesh.vert.glsl C27-A']); recognised per export: [25, 25, 25]; .glsl files writt… |
| `f3.a6.c27_repeat_writes` | INFO | files each no-edit cached export writes (recorded): again_cached: 63 files, .glsl ['F3_Unreached_Mat_shadowmap.vert.glsl', 'S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'compositor_pass.frag.glsl', 'compositor_pass.vert.glsl']; again_cached_2: 61 files, .glsl ['compositor_pass.frag.glsl', 'compositor_pass.vert.glsl']; again_cached_3: 61 files, .glsl ['compositor_pass.frag.glsl', 'compositor_pass.vert.… |
| `f3.a6.conservative` | PASS | F3_Unreached_Mat: key non-empty, 1 conservative entry (linked, not reachable from the Material Output, no call emitted); after the shift its files were written with identical content (F3A-9: accepted, recorded) |
| `f3.a6.ambient_only` | PASS | F3_AmbientOnly_Mat (only Ambient Lighting linked): key '', not written after the shift |
| `f3.a7.fuzion.f3_cache` | INFO | fresh: correct 21/21, fragments written 21, changed -, files written 109, changed -; again_cached: correct 21/21, fragments written 0, changed 0, files written 57, changed 22; shift_cached: correct 21/21, fragments written 18, changed 18, files written 73, changed 19; shift_cleared: correct 21/21, fragments written 21, changed 0, files written 79, changed 20; unshift_cached: correct 21/21, fragme… |
| `f3.a7.previous.f3_cache` | INFO | fresh: correct 21/21, fragments written 21, changed -, files written 109, changed -; again_cached: correct 21/21, fragments written 0, changed 0, files written 57, changed 22; shift_cached: correct 3/21, fragments written 0, changed 0, files written 55, changed 1; shift_cleared: correct 21/21, fragments written 21, changed 18, files written 79, changed 38; unshift_cached: correct 3/21, fragments … |
| `f3.a3.hooks_unregistered` | PASS | material_signature and material_recache unregistered before the process's first export; new project and build folder; every signature reset and every flag cleared at the start |
| `f3.a3.shift_cached_stale` | PASS | this SDK with both hooks unregistered, shift_cached, flags forced: 18 of 21 stale (want 18, as measured on the Linux stand-ins): ['S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat', 'S2R_GrpIgnoreDefaultShadowHL_Mat', 'S2R_GrpIgnoreShadowCast_Mat'] ... |
| `f3.a3.no_stored_key` | PASS | no stored signature holds \|fzgroups: in the main export or any of 4 steps |
| `f3.a3.clean_correct` | PASS | after Clean: 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a4.json.steps` | PASS | all 19 expected steps recorded exactly once, in order |
| `f3.a4.json.fresh.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.again_cached.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.again_cached.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72125 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.again_cached.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.again_cached.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.again_cached.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.again_cached.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.again_cached.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.again_cached.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.again_cached.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.json.group_added.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.group_added.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72109 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.group_added.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.group_added.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.group_added.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.group_added.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.group_added.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.group_added.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.group_added.fixture` | PASS | the edit changes the expected sets of 21 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'F3_Repeat_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat'] ... |
| `f3.a4.json.group_renamed_order_kept.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.group_renamed_order_kept.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72109 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.group_renamed_order_kept.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.group_renamed_order_kept.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.group_renamed_order_kept.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.group_renamed_order_kept.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.group_renamed_order_kept.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.group_renamed_order_kept.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.group_renamed_order_kept.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.json.group_renamed_order_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.group_renamed_order_changed.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72106 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.group_renamed_order_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.group_renamed_order_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.group_renamed_order_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.group_renamed_order_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.group_renamed_order_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.group_renamed_order_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.group_renamed_order_changed.fixture` | PASS | the edit changes the expected sets of 21 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'F3_Repeat_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat'] ... |
| `f3.a4.json.group_deleted.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.group_deleted.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72104 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.group_deleted.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.group_deleted.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.group_deleted.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.group_deleted.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.group_deleted.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.group_deleted.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.group_deleted.fixture` | PASS | the edit changes the expected sets of 20 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.json.light_deleted.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.light_deleted.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (70418 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.light_deleted.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.light_deleted.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.light_deleted.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.light_deleted.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.light_deleted.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.light_deleted.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.light_deleted.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.json.light_moved_between_groups.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.light_moved_between_groups.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (70419 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.light_moved_between_groups.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.light_moved_between_groups.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.light_moved_between_groups.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.light_moved_between_groups.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.light_moved_between_groups.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.light_moved_between_groups.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.light_moved_between_groups.fixture` | PASS | the edit changes the expected sets of 20 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.json.light_use_default_toggled.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.light_use_default_toggled.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (70429 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.light_use_default_toggled.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.light_use_default_toggled.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.light_use_default_toggled.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.light_use_default_toggled.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.light_use_default_toggled.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.light_use_default_toggled.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.light_use_default_toggled.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Linked_Mat'] ... |
| `f3.a4.json.scene_export_toggled_on.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.scene_export_toggled_on.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (70430 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.scene_export_toggled_on.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.scene_export_toggled_on.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.scene_export_toggled_on.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.scene_export_toggled_on.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.scene_export_toggled_on.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.scene_export_toggled_on.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.scene_export_toggled_on.fixture` | PASS | the edit changes the expected sets of 11 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.json.light_moved_between_scenes.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.light_moved_between_scenes.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.light_moved_between_scenes.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.light_moved_between_scenes.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.light_moved_between_scenes.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.light_moved_between_scenes.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.light_moved_between_scenes.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.light_moved_between_scenes.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.light_moved_between_scenes.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.json.node_use_own_toggled.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.node_use_own_toggled.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.node_use_own_toggled.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.node_use_own_toggled.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.node_use_own_toggled.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.node_use_own_toggled.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.node_use_own_toggled.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.node_use_own_toggled.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.node_use_own_toggled.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpOwnDiffuse_Mat'] ... |
| `f3.a4.json.node_own_groups_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.node_own_groups_changed.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.node_own_groups_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.node_own_groups_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.node_own_groups_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.node_own_groups_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.node_own_groups_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.node_own_groups_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.node_own_groups_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpOwnHL_Mat'] ... |
| `f3.a4.json.material_groups_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.material_groups_changed.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.material_groups_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.material_groups_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.material_groups_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.material_groups_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.material_groups_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.material_groups_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.material_groups_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpNamedCast_Mat'] ... |
| `f3.a4.json.grouped_to_ungrouped.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.grouped_to_ungrouped.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.grouped_to_ungrouped.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.grouped_to_ungrouped.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.grouped_to_ungrouped.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.grouped_to_ungrouped.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.grouped_to_ungrouped.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.grouped_to_ungrouped.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.grouped_to_ungrouped.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpDefaultHL_Mat'] ... |
| `f3.a4.json.ungrouped_to_grouped.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.ungrouped_to_grouped.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.ungrouped_to_grouped.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.ungrouped_to_grouped.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.ungrouped_to_grouped.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.ungrouped_to_grouped.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.ungrouped_to_grouped.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.ungrouped_to_grouped.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.ungrouped_to_grouped.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpDefaultHL_Mat'] ... |
| `f3.a4.json.nested_instance_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.nested_instance_changed.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.nested_instance_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.nested_instance_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.nested_instance_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.nested_instance_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.nested_instance_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.nested_instance_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.nested_instance_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Nested_Mat'] ... |
| `f3.a4.json.repeated_instances_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.repeated_instances_changed.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.repeated_instances_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.repeated_instances_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.repeated_instances_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.repeated_instances_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.repeated_instances_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.repeated_instances_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.repeated_instances_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Repeat_Mat'] ... |
| `f3.a4.json.local_group_changed_beside_linked_same_name.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.json.local_group_changed_beside_linked_same_name.scene_file` | PASS | LitS2R.json present and non-empty in the incremental export (72009 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.json.local_group_changed_beside_linked_same_name.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.json.local_group_changed_beside_linked_same_name.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_M… |
| `f3.a4.json.local_group_changed_beside_linked_same_name.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.json', 'Shaders/F3_Nested_Mat_data.json', 'Shaders/F3_Repeat_Mat_data.json'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.json.local_group_changed_beside_linked_same_name.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.json shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.json: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.json.local_group_changed_beside_linked_same_name.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.json.local_group_changed_beside_linked_same_name.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.json.local_group_changed_beside_linked_same_name.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Linked_Mat'] ... |
| `f3.a4.json.previous` | INFO | FuzionSDK-si-2b, stale per step (recorded, not a pass condition): fresh 0, again_cached 0, group_added 21, group_renamed_order_kept 21, group_renamed_order_changed 21, group_deleted 21, light_deleted 21, light_moved_between_groups 17, light_use_default_toggled 17, scene_export_toggled_on 21, light_moved_between_scenes 21, node_use_own_toggled 21, node_own_groups_changed 21, material_groups_change… |
| `f3.a4.binary.steps` | PASS | all 19 expected steps recorded exactly once, in order |
| `f3.a4.binary.fresh.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.again_cached.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.again_cached.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21324 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.again_cached.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.again_cached.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.again_cached.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.again_cached.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.again_cached.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.again_cached.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.again_cached.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.binary.group_added.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.group_added.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21318 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.group_added.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.group_added.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.group_added.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.group_added.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.group_added.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.group_added.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.group_added.fixture` | PASS | the edit changes the expected sets of 21 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'F3_Repeat_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat'] ... |
| `f3.a4.binary.group_renamed_order_kept.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.group_renamed_order_kept.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21318 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.group_renamed_order_kept.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.group_renamed_order_kept.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.group_renamed_order_kept.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.group_renamed_order_kept.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.group_renamed_order_kept.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.group_renamed_order_kept.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.group_renamed_order_kept.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.binary.group_renamed_order_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.group_renamed_order_changed.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21314 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.group_renamed_order_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.group_renamed_order_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.group_renamed_order_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.group_renamed_order_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.group_renamed_order_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.group_renamed_order_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.group_renamed_order_changed.fixture` | PASS | the edit changes the expected sets of 21 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'F3_Repeat_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat'] ... |
| `f3.a4.binary.group_deleted.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.group_deleted.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21314 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.group_deleted.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.group_deleted.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.group_deleted.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.group_deleted.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.group_deleted.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.group_deleted.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.group_deleted.fixture` | PASS | the edit changes the expected sets of 20 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.binary.light_deleted.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.light_deleted.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (20812 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.light_deleted.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.light_deleted.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.light_deleted.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.light_deleted.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.light_deleted.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.light_deleted.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.light_deleted.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.binary.light_moved_between_groups.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.light_moved_between_groups.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (20812 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.light_moved_between_groups.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.light_moved_between_groups.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.light_moved_between_groups.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.light_moved_between_groups.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.light_moved_between_groups.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.light_moved_between_groups.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.light_moved_between_groups.fixture` | PASS | the edit changes the expected sets of 20 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.binary.light_use_default_toggled.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.light_use_default_toggled.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (20816 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.light_use_default_toggled.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.light_use_default_toggled.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.light_use_default_toggled.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.light_use_default_toggled.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.light_use_default_toggled.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.light_use_default_toggled.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.light_use_default_toggled.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Linked_Mat'] ... |
| `f3.a4.binary.scene_export_toggled_on.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.scene_export_toggled_on.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (20818 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.scene_export_toggled_on.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.scene_export_toggled_on.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.scene_export_toggled_on.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.scene_export_toggled_on.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.scene_export_toggled_on.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.scene_export_toggled_on.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.scene_export_toggled_on.fixture` | PASS | the edit changes the expected sets of 11 material(s): ['F3_Linked_Mat', 'F3_Nested_Mat', 'S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat'] ... |
| `f3.a4.binary.light_moved_between_scenes.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.light_moved_between_scenes.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.light_moved_between_scenes.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.light_moved_between_scenes.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.light_moved_between_scenes.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.light_moved_between_scenes.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.light_moved_between_scenes.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.light_moved_between_scenes.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.light_moved_between_scenes.fixture` | PASS | no material's expected sets change, as designed: 0 changed oracle entries |
| `f3.a4.binary.node_use_own_toggled.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.node_use_own_toggled.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.node_use_own_toggled.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.node_use_own_toggled.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.node_use_own_toggled.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.node_use_own_toggled.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.node_use_own_toggled.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.node_use_own_toggled.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.node_use_own_toggled.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpOwnDiffuse_Mat'] ... |
| `f3.a4.binary.node_own_groups_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.node_own_groups_changed.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.node_own_groups_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.node_own_groups_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.node_own_groups_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.node_own_groups_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.node_own_groups_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.node_own_groups_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.node_own_groups_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpOwnHL_Mat'] ... |
| `f3.a4.binary.material_groups_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.material_groups_changed.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.material_groups_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.material_groups_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.material_groups_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.material_groups_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.material_groups_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.material_groups_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.material_groups_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpNamedCast_Mat'] ... |
| `f3.a4.binary.grouped_to_ungrouped.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.grouped_to_ungrouped.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.grouped_to_ungrouped.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.grouped_to_ungrouped.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.grouped_to_ungrouped.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.grouped_to_ungrouped.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.grouped_to_ungrouped.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.grouped_to_ungrouped.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.grouped_to_ungrouped.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpDefaultHL_Mat'] ... |
| `f3.a4.binary.ungrouped_to_grouped.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.ungrouped_to_grouped.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.ungrouped_to_grouped.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.ungrouped_to_grouped.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.ungrouped_to_grouped.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.ungrouped_to_grouped.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.ungrouped_to_grouped.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.ungrouped_to_grouped.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.ungrouped_to_grouped.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['S2R_GrpDefaultHL_Mat'] ... |
| `f3.a4.binary.nested_instance_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.nested_instance_changed.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.nested_instance_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.nested_instance_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.nested_instance_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.nested_instance_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.nested_instance_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.nested_instance_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.nested_instance_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Nested_Mat'] ... |
| `f3.a4.binary.repeated_instances_changed.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.repeated_instances_changed.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.repeated_instances_changed.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.repeated_instances_changed.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.repeated_instances_changed.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.repeated_instances_changed.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.repeated_instances_changed.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.repeated_instances_changed.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.repeated_instances_changed.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Repeat_Mat'] ... |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.correct` | PASS | 24 of 24 correct by the oracle (want 24); every material's constants equal the fresh export's |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.scene_file` | PASS | LitS2R.arm present and non-empty in the incremental export (21329 bytes) and the fresh one; compared byte for byte below |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.comparison` | PASS | complete and equivalent to the fresh export: F3A-10 comparison: raw NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_… |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.raw_byte_identity` | INFO | NOT byte-identical: 24 differ ['Shaders/F3_Linked_Mat_data.arm', 'Shaders/F3_Nested_Mat_data.arm', 'Shaders/F3_Repeat_Mat_data.arm'], 1 only in the cached export ['Shaders/F3_Linked_Mat_shadowmap.vert.glsl'], 0 only in the fresh one [] |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.c27_recognised` | INFO | C27-A 1 (e.g. Shaders/F3_Linked_Mat_shadowmap.vert.glsl = Shaders/F3_Deep_Mat_shadowmap.vert.glsl byte for byte, owner Shaders/F3_Linked_Mat_data.arm shadowmap); C27-B 24 (e.g. Shaders/F3_Linked_Mat_data.arm: vertex_shader F3_Linked_Mat_shadowmap.vert (cached) / F3_Deep_Mat_shadowmap.vert (fresh)); C27-C 0 |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.shader_content` | PASS | all 102 shader references (each material's shader data, pass and context, every stage) resolve in both exports and name files with the same bytes |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.no_unexpected_difference` | PASS | every raw difference is a recognised C27 kind (25 files); every other file byte-identical |
| `f3.a4.binary.local_group_changed_beside_linked_same_name.fixture` | PASS | the edit changes the expected sets of 1 material(s): ['F3_Linked_Mat'] ... |
| `f3.a4.binary.previous` | INFO | FuzionSDK-si-2b, stale per step (recorded, not a pass condition): fresh 0, again_cached 0, group_added 21, group_renamed_order_kept 21, group_renamed_order_changed 21, group_deleted 21, light_deleted 21, light_moved_between_groups 17, light_use_default_toggled 17, scene_export_toggled_on 21, light_moved_between_scenes 21, node_use_own_toggled 21, node_own_groups_changed 21, material_groups_change… |
| `f3.a5.live_light_group_change.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a5.live_light_group_change.identical_to_fresh` | PASS | within what live patching rewrites (the current scene and its materials): 46 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a5.live_light_group_change.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a5.live_light_group_change.retained_cache` | PASS | retained-cache behaviour exercised: flag set at the exporter's entry for 18 and at the signature check for 18 of the 18 materials whose sets changed |
| `f3.a5.live_light_deleted.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a5.live_light_deleted.identical_to_fresh` | PASS | within what live patching rewrites (the current scene and its materials): 46 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a5.live_light_deleted.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a5.live_light_deleted.retained_cache` | PASS | retained-cache behaviour exercised: flag set at the exporter's entry for 12 and at the signature check for 12 of the 12 materials whose sets changed |
| `f3.a5.live_scene_export_toggled.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a5.live_scene_export_toggled.identical_to_fresh` | PASS | within what live patching rewrites (the current scene and its materials): 46 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a5.live_scene_export_toggled.dimensions` | PASS | no object dimension differs from the fresh export |
| `f3.a5.live_scene_export_toggled.retained_cache` | PASS | retained-cache behaviour exercised: flag set at the exporter's entry for 15 and at the signature check for 15 of the 15 materials whose sets changed |
| `f3.a5.previous.live_light_group_change` | INFO | FuzionSDK-si-2b (recorded, not a pass condition): 18 stale; flag set at entry 18, at the signature check 18 of 18 materials whose sets changed |
| `f3.a5.previous.live_light_deleted` | INFO | FuzionSDK-si-2b (recorded, not a pass condition): 18 stale; flag set at entry 12, at the signature check 12 of 12 materials whose sets changed |
| `f3.a5.previous.live_scene_export_toggled` | INFO | FuzionSDK-si-2b (recorded, not a pass condition): 18 stale; flag set at entry 15, at the signature check 15 of 15 materials whose sets changed |
| `f3.a10a.correct` | PASS | two mesh fragment shaders [['F3_BatchA_Mat_mesh.frag.glsl'], ['F3_BatchB_Mat_mesh.frag.glsl']]; 2 of 2 correct by the oracle (want 2); no fresh export in this step |
| `f3.a10a.previous_sharing` | PASS | FuzionSDK-si-2b: batch signatures shared [['F3_BatchA_Mat', 'F3_BatchB_Mat']]; F3_BatchB_Mat uses F3_BatchA_Mat_data.json with F3_BatchA_Mat's constants (stale): the predicted B-1 sharing |
| `f3.a10a.sdk_differences` | PASS | differences from FuzionSDK-si-2b limited to the explicit list: new ['Shaders/F3_BatchB_Mat_data.json', 'Shaders/F3_BatchB_Mat_mesh.frag.glsl'] (the second material's shader data and its own mesh fragment shader) and, in ['Assets/F3Batch.json'], only F3_BatchB_Mat's shader reference; explained by the decoded constants (this SDK {'fzinfo_ShaderInfo': {'grouped': True, 'light': [0, 0, 0, 0, 0, 1, 0,… |
| `f3.a10b.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10b.shift_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a10b.shift_cached.identical_to_fresh` | INFO | NOT equal (not an A10 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefault… |
| `f3.a10b.live_light_group_change.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a10b.live_light_group_change.identical_to_fresh` | INFO | equal: 46 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a10b.live_light_group_change.retained_cache` | INFO | exercised: flag set at entry for 18, at the signature check for 0 of 18 (Batch Materials: the recheck runs between the two) |
| `f3.a10b.previous.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10b.previous.shift_cached_stale` | PASS | FuzionSDK-si-2b, Batch Materials, shift_cached (the B-2 reproduction): 18 of 21 stale (want 18, as measured on the Linux stand-ins): ['S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat', 'S2R_GrpIgnoreDefaultShadowHL_Mat', 'S2R_GrpIgnoreShadowCast_Mat'] ... |
| `f3.a10b_ctl.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10b_ctl.hooks` | PASS | material_signature registered, material_recache unregistered before the first export; new project and build folder |
| `f3.a10b_ctl.shift_cached_stale` | PASS | key on, recheck off, Batch Materials, shift_cached: 18 of 21 stale (want 18, as measured on the Linux stand-ins): ['S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat', 'S2R_GrpIgnoreDefaultShadowHL_Mat', 'S2R_GrpIgnoreShadowCast_Mat'] ... |
| `f3.a10b_ctl.live_light_group_change` | INFO | 18 stale after the live edit; flag set at the signature check for 18 of 18 |
| `f3.a10b_ctl.previous.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10b_ctl.previous.shift_cached` | INFO | FuzionSDK-si-2b on the control fixture (recorded): 18 of 21 stale after shift_cached |
| `f3.a10c.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10c.shift_cached.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a10c.shift_cached.identical_to_fresh` | INFO | NOT equal (not an A10 pass condition; recorded): 22 file(s) not equal to the fresh export's: differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowDiffuse_Mat_data.json'], only incremental ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefault… |
| `f3.a10c.clean.correct` | PASS | 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's |
| `f3.a10c.clean.identical_to_fresh` | INFO | equal: 109 files equal the fresh export's, names and bytes; scene file LitS2R.json present and non-empty in both |
| `f3.a10c.previous.pre_edit` | PASS | pre-edit state 21 of 21 correct; no two materials share a batch signature (fixture isolation, requirement 1) |
| `f3.a10c.previous.shift_cached_stale` | PASS | FuzionSDK-si-2b, Batch Materials, shift_cached (the state Clean starts from): 18 of 21 stale (want 18, as measured on the Linux stand-ins): ['S2R_GrpIgnoreDefaultShadowCast_Mat', 'S2R_GrpIgnoreDefaultShadowDiffuse_Mat', 'S2R_GrpIgnoreDefaultShadowHL_Mat', 'S2R_GrpIgnoreShadowCast_Mat'] ... |
| `f3.a10c.previous.clean_correct` | PASS | after Armory's Clean: 21 of 21 correct by the oracle (want 21); every material's constants equal the fresh export's - Clean verified as a workaround for cached Batch Materials on this platform |
| `f3.a7.measurements` | PASS | correctness, content changed and files written recorded separately in all 74 steps |
| `f3.a8.signature_identity` | PASS | 820 material signatures in 147 phases: 644 equal to FuzionSDK-si-2b's (where the signature hook was unregistered, every one), 176 (grouped Shader Info) equal to it plus \|fzgroups: and 64 hex digits |
| `f3.a8.deep_goo_free` | PASS | 72 levels of nested node groups and 12 repeated instances, no Shader Info: exported without error; key '' (3.4e-05 s, no relevant group walked) |
| `f3.a11b.main_exports` | PASS | 397 Shader Info materials in 157 phases: every emitted instance in the key with the oracle's and the decoded constants' value; 0 material(s) with conservative entries only where graph-unreachable (F3A-9); all-ungrouped materials keep key '' |
| `f3.oracle.main_exports` | PASS | every Shader Info call written in 157 phases' main exports equals the independent oracle |
| `f3.a11b.subruns` | PASS | 1602 material records in 74 sub-run steps consistent; in the controls (hooks unregistered) 54 stale material record(s) whose constants differ from entries that equal the oracle (the demonstrated defect) |
| `f3.a15.f3_perf_groups.batch_off` | INFO | total export (median of 5): this SDK 0.2327 s, FuzionSDK-si-2b 0.2335 s, ratio 0.997; hook cost (this SDK, median): material_recache 0.000 ms over 0 calls; material_signature 2.009 ms over 21 calls; this SDK runs 0.2186-0.2543 s; previous runs 0.2120-0.2518 s; generated: this SDK: 21 shader data file(s) for 21 material(s), 56 .glsl files; previous: 21 shader data file(s) for 21 material(s), 56 .g… |
| `f3.a15.f3_perf_groups.batch_on` | INFO | total export (median of 5): this SDK 0.2294 s, FuzionSDK-si-2b 0.2562 s, ratio 0.895; hook cost (this SDK, median): material_recache 1.187 ms over 21 calls; material_signature 1.791 ms over 42 calls; this SDK runs 0.1907-0.2318 s; previous runs 0.2043-0.3202 s; generated: this SDK: 6 shader data file(s) for 21 material(s), 41 .glsl files; previous: 1 shader data file(s) for 21 material(s), 36 .gl… |
| `f3.a15.f3_perf_goofree.batch_off` | INFO | total export (median of 5): this SDK 0.0234 s, FuzionSDK-si-2b 0.023 s, ratio 1.017; hook cost (this SDK, median): material_recache 0.000 ms over 0 calls; material_signature 0.104 ms over 2 calls; this SDK runs 0.0198-0.0251 s; previous runs 0.0221-0.0887 s; generated: this SDK: 2 shader data file(s) for 2 material(s), 47 .glsl files; previous: 2 shader data file(s) for 2 material(s), 47 .glsl fi… |
| `f3.c27.stock.goo_free.again_cached` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 2 differ ['Shaders/F3_Plain2_Mat_data.json', 'Shaders/F3_Plain_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 (e.g. Shaders/F3_Plain2_… |
| `f3.c27.stock.goo_free.again_cleared` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 0 differ [], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 0; C27-B 0; C27-C 2 (e.g. Shaders/F3_Plain2_Mat_mesh.vert.glsl = Shaders/F3_Deep_Mat_mesh.ver… |
| `f3.c27.previous.goo_free.again_cached` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 2 differ ['Shaders/F3_Plain2_Mat_data.json', 'Shaders/F3_Plain_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 (e.g. Shaders/F3_Plain2_… |
| `f3.c27.previous.goo_free.again_cleared` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 0 differ [], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 0; C27-B 0; C27-C 2 (e.g. Shaders/F3_Plain2_Mat_mesh.vert.glsl = Shaders/F3_Deep_Mat_mesh.ver… |
| `f3.c27.fuzion.goo_free.again_cached` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 2 differ ['Shaders/F3_Plain2_Mat_data.json', 'Shaders/F3_Plain_Mat_data.json'], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 2 (e.g. Shaders/F3_Plain2_… |
| `f3.c27.fuzion.goo_free.again_cleared` | INFO | candidate stock defect C27, Goo-free scene with no Fuzion node (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 0 differ [], 2 only in the cached export ['Shaders/F3_Plain2_Mat_mesh.vert.glsl', 'Shaders/F3_Plain2_Mat_shadowmap.vert.glsl'], 0 only in the fresh one []; recognised C27: C27-A 0; C27-B 0; C27-C 2 (e.g. Shaders/F3_Plain2_Mat_mesh.vert.glsl = Shaders/F3_Deep_Mat_mesh.ver… |
| `f3.c27.previous.f3_cache.again_cached` | INFO | FuzionSDK-si-2b, the light-group scene, first cached export (evidence; recorded): F3A-10 comparison: raw NOT byte-identical: 20 differ ['Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'Shaders/S2R_GrpDefaultHL_Mat_data.json', 'Shaders/S2R_GrpIgnoreDefaultShadowCast_Mat_data.json'], 2 only in the cached export ['Shaders/S2R_GrpDefaultDiffuse_Mat_mesh.vert.glsl', 'Shaders/S2R_GrpDefaultDiffuse_Mat_s… |
| `f3.c27.controls.fuzion.f3_cache.cache.shift_cleared` | PASS | unmutated pair accepted; 9 mutation(s) all rejected; not applicable here: ['shader_reference_unresolved', 'reference_to_different_content', 'duplicate_not_attributable'] |
| `f3.c27.controls.fuzion.f3_cache.rewrites.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.fuzion.f3_changes_json.changes.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.fuzion.f3_changes_binary.changes.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.fuzion.f3_nested.goo_free_cache.again_cached` | PASS | unmutated pair accepted; 11 mutation(s) all rejected; not applicable here: ['light_group_constant_stale'] |
| `f3.c27.controls.previous.f3_cache.cache.shift_cleared` | PASS | unmutated pair accepted; 9 mutation(s) all rejected; not applicable here: ['shader_reference_unresolved', 'reference_to_different_content', 'duplicate_not_attributable'] |
| `f3.c27.controls.previous.f3_cache.rewrites.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.previous.f3_changes_json.changes.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.previous.f3_changes_binary.changes.again_cached` | PASS | unmutated pair accepted; 12 mutation(s) all rejected |
| `f3.c27.controls.previous.f3_nested.goo_free_cache.again_cached` | PASS | unmutated pair accepted; 11 mutation(s) all rejected; not applicable here: ['light_group_constant_stale'] |
| `f3.c27.controls.stock.f3_nested.goo_free_cache.again_cached` | PASS | unmutated pair accepted; 11 mutation(s) all rejected; not applicable here: ['light_group_constant_stale'] |
| `f3.c27.controls.coverage` | PASS | every negative control applied and rejected at least once on this SDK (12 cases), and every unmutated pair accepted |
| `f3.c27.previous_stale_detected` | PASS | FuzionSDK-si-2b: all 37 cached steps with stale materials are rejected by the F3A-10 comparison, each with unexpected fragment-shader differences (the C27 allowance does not hide F3) |
| `c18.identity_ortho_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.identity_ortho_forward.exported_camera` | PASS | authored clip [2.0, 20.0], lens shift [0.2, -0.1], scale 14.0; settings D16 on, D17 on, no Goo-node materials (stock export expected): exported near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]; expected -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375]; stock Armory -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375] |
| `c18.identity_ortho_forward.stock_export` | PASS | stock Armory exports near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]: C18 as documented |
| `c18.identity_ortho_forward.export_notes` | PASS | the settings are on without Goo-node materials: the declined note: ['Fuzion: Correct Orthographic Clipping (C18) and Correct Orthographic Lens Shift (C18) are on, but this project has no Goo-node materials, so its orthographic cameras are exported as stock Armory exports them (C18 settings apply only to projects with Goo-node materials)'] |
| `c20.identity_ortho_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.identity_ortho_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.identity_ortho_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.identity_ortho_forward.export_notes` | PASS | the declined note: ['Fuzion: Fill the World Background for Orthographic Cameras (C20) is on, but this project has no Goo-node materials, so worlds and orthographic cameras are exported as stock Armory exports them (C20 setting applies only to projects with Goo-node materials and the World background)'] |
| `c18.identity_ortho_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.identity_ortho_deferred.exported_camera` | PASS | authored clip [2.0, 20.0], lens shift [0.2, -0.1], scale 14.0; settings D16 on, D17 on, no Goo-node materials (stock export expected): exported near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]; expected -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375]; stock Armory -18.0, 18.0, [-7.0, 7.0, -3.9375, 3.9375] |
| `c18.identity_ortho_deferred.stock_export` | PASS | stock Armory exports near -18.0, far 18.0, box [-7.0, 7.0, -3.9375, 3.9375]: C18 as documented |
| `c18.identity_ortho_deferred.export_notes` | PASS | the settings are on without Goo-node materials: the declined note: ['Fuzion: Correct Orthographic Clipping (C18) and Correct Orthographic Lens Shift (C18) are on, but this project has no Goo-node materials, so its orthographic cameras are exported as stock Armory exports them (C18 settings apply only to projects with Goo-node materials)'] |
| `c20.identity_ortho_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.identity_ortho_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.identity_ortho_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.identity_ortho_deferred.export_notes` | PASS | the declined note: ['Fuzion: Fill the World Background for Orthographic Cameras (C20) is on, but this project has no Goo-node materials, so worlds and orthographic cameras are exported as stock Armory exports them (C20 setting applies only to projects with Goo-node materials and the World background)'] |
| `c18.lit_s2r_orthoclip_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoclip_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoclip_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoclip_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoclip_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoclip_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoclip_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoclip_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoclip_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoclip_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoclip_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoclip_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoclip_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoshift_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshift_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, 0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0]; expected 2.0, 6.0, [-3.0, 7.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshift_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshift_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoshift_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-3, 7, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshift_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshift_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshift_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, -0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0]; expected 2.0, 6.0, [-7.0, 3.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshift_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshift_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoshift_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-7, 3, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshift_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshiftonly_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0]; expected -4.0, 4.0, [-7.0, 3.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshiftonly_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshiftonly_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoshiftonly_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-7, 3, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshiftonly_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoshiftonly_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshiftonly_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0]; expected -4.0, 4.0, [-3.0, 7.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoshiftonly_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoshiftonly_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoshiftonly_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-3, 7, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c18.lit_s2r_orthoshiftonly_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthoshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthooff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthooff_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthooff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthooff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthooff_forward.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthooff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthooff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthooff_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthooff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthooff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthooff_deferred.background` | PASS | Armory background 'Clear' (C20: the World background cannot fill an orthographic view) |
| `c18.lit_s2r_orthooff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthooff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthoshadow_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadow_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadow_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoshadow_forward.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadow_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadow_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadow_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c18.lit_s2r_orthoshadow_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadowoff_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 off, D17 off: exported near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]; expected -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadowoff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthoshadowoff_forward.runtime_camera_headless` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoshadowoff_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 off, D17 off: exported near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]; expected -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoshadowoff_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthoshadowoff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c18.lit_s2r_orthoshadowoff_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthoworld_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworld_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworld_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoworld_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoworld_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworld_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworld_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworld_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworld_forward.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworld_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworld_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworld_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworld_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworld_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoworld_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoworld_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworld_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworld_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworld_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworld_deferred.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworld_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworld_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworldshift_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldshift_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, 0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0]; expected 2.0, 6.0, [-3.0, 7.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldshift_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldshift_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoworldshift_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-3, 7, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthoworldshift_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldshift_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldshift_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldshift_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldshift_forward.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshift_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoworldshift_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldshift_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, -0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0]; expected 2.0, 6.0, [-7.0, 3.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldshift_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldshift_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoworldshift_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-7, 3, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthoworldshift_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldshift_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldshift_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldshift_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldshift_deferred.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshift_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoworldshiftonly_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldshiftonly_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0]; expected -4.0, 4.0, [-7.0, 3.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldshiftonly_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldshiftonly_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoworldshiftonly_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-7, 3, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthoworldshiftonly_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldshiftonly_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldshiftonly_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldshiftonly_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldshiftonly_forward.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshiftonly_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoworldshiftonly_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldshiftonly_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0]; expected -4.0, 4.0, [-3.0, 7.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldshiftonly_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldshiftonly_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoworldshiftonly_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-3, 7, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthoworldshiftonly_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldshiftonly_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldshiftonly_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldshiftonly_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldshiftonly_deferred.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshiftonly_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoworldoff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldoff_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldoff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoworldoff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c20.lit_s2r_orthoworldoff_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldoff_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldoff_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldoff_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldoff_forward.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldoff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldoff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthoworldoff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoworldoff_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoworldoff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoworldoff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c20.lit_s2r_orthoworldoff_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworldoff_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworldoff_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworldoff_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworldoff_deferred.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldoff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldoff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthofill_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofill_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofill_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofill_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofill_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofill_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofill_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofill_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofill_forward.runtime_flag_headless` | PASS | 5 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofill_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofill_forward.runtime_camera_headless` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofill_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofill_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofill_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofill_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofill_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofill_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofill_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofill_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofill_deferred.runtime_flag_headless` | PASS | 5 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofill_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofill_deferred.runtime_camera_headless` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillshift_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshift_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, 0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0]; expected 2.0, 6.0, [-3.0, 7.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillshift_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillshift_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofillshift_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-3, 7, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthofillshift_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshift_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshift_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshift_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshift_forward.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshift_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthofillshift_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshift_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, -0.1], scale 10.0; settings D16 on, D17 on: exported near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0]; expected 2.0, 6.0, [-7.0, 3.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillshift_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillshift_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofillshift_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4); ortho [-7, 3, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Clipping (C18), Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthofillshift_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshift_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshift_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshift_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshift_deferred.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshift_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthofillshiftonly_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshiftonly_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0]; expected -4.0, 4.0, [-7.0, 3.0, -4.0, 6.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillshiftonly_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillshiftonly_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofillshiftonly_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-7, 3, -4, 6] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthofillshiftonly_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshiftonly_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshiftonly_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshiftonly_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshiftonly_forward.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshiftonly_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthofillshiftonly_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshiftonly_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 on: exported near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0]; expected -4.0, 4.0, [-3.0, 7.0, -6.0, 4.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillshiftonly_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillshiftonly_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofillshiftonly_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with ortho [-3, 7, -6, 4] (stock Armory: [-5, 5, -5, 5]) (C18; project settings Correct Orthographic Lens Shift (C18))'] |
| `c20.lit_s2r_orthofillshiftonly_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshiftonly_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshiftonly_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshiftonly_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshiftonly_deferred.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshiftonly_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthofilloff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofilloff_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.2, -0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofilloff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofilloff_forward.export_notes` | PASS | both settings off: no C18 note: [] |
| `c20.lit_s2r_orthofilloff_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofilloff_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofilloff_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofilloff_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofilloff_forward.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilloff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilloff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthofilloff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofilloff_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [-0.2, 0.1], scale 10.0; settings D16 off, D17 off: exported near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]; expected -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofilloff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofilloff_deferred.export_notes` | PASS | both settings off: no C18 note: [] |
| `c20.lit_s2r_orthofilloff_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofilloff_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofilloff_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofilloff_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofilloff_deferred.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilloff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilloff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthofilltransparent_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofilltransparent_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofilltransparent_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofilltransparent_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofilltransparent_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofilltransparent_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofilltransparent_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_backgroundCol', '_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofilltransparent_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofilltransparent_forward.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilltransparent_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilltransparent_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofilltransparent_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofilltransparent_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofilltransparent_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofilltransparent_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofilltransparent_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofilltransparent_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofilltransparent_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_backgroundCol', '_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofilltransparent_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofilltransparent_deferred.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilltransparent_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilltransparent_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthosky_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthosky_forward.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthosky_forward.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthosky_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthosky_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthosky_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthosky_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthosky_forward.world_pass` | PASS | context World_C20_Sky_World_fz_ortho: fragment shader World_C20_Sky_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_sunDirection', '_nishitaDensity', '_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Sky_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthosky_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthosky_forward.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthosky_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthosky_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthosky_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthosky_deferred.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthosky_deferred.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthosky_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthosky_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthosky_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthosky_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthosky_deferred.world_pass` | PASS | context World_C20_Sky_World_fz_ortho: fragment shader World_C20_Sky_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_sunDirection', '_nishitaDensity', '_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Sky_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthosky_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthosky_deferred.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthosky_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthosky_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenv_forward.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenv_forward.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenv_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoenv_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenv_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthoenv_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthoenv_forward.world_pass` | PASS | context World_C20_Env_World_fz_ortho: fragment shader World_C20_Env_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Env_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthoenv_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthoenv_forward.env_fixture` | PASS | project/c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenv_forward.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthoenv_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenv_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenv_deferred.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenv_deferred.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenv_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoenv_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenv_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthoenv_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthoenv_deferred.world_pass` | PASS | context World_C20_Env_World_fz_ortho: fragment shader World_C20_Env_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Env_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthoenv_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthoenv_deferred.env_fixture` | PASS | project/c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenv_deferred.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthoenv_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenv_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenvoff_forward.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenvoff_forward.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenvoff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoenvoff_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenvoff_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoenvoff_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoenvoff_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoenvoff_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoenvoff_forward.env_fixture` | PASS | project/c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenvoff_forward.runtime_flag_headless` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoenvoff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenvoff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenvoff_deferred.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenvoff_deferred.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenvoff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoenvoff_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenvoff_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoenvoff_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoenvoff_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoenvoff_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoenvoff_deferred.env_fixture` | PASS | project/c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenvoff_deferred.runtime_flag_headless` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoenvoff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenvoff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillpost_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillpost_forward.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_forward.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillpost_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthofillpost_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillpost_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillpost_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillpost_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillpost_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillpost_forward.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillpost_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillpost_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillpost_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillpost_deferred.exported_camera` | PASS | authored clip [2.0, 6.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0]; expected 2.0, 6.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -4.0, 4.0, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_deferred.stock_export` | PASS | stock Armory exports near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthofillpost_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthofillpost_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 2 (stock Armory: -4); far_plane 6 (stock Armory: 4) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillpost_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillpost_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillpost_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillpost_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillpost_deferred.runtime_flag_headless` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillpost_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillpost_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillshadow_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshadow_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthofillshadow_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillshadow_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshadow_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshadow_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshadow_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshadow_forward.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshadow_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshadow_forward.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshadow_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthofillshadow_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillshadow_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshadow_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshadow_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshadow_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshadow_deferred.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshadow_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshadow_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `parity.c18.lit_s2r_orthoclip_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoclip_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoclip_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoclip_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthoclip_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoclip_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 173773 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoclip_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 21458 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoclip_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoclip_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthoshift_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 28.5213, 'sun_turned': 28.5213, 'camera_forward': 87.252}, 'other box': {'authored': 24.762, 'sun_turned': 24.762, 'camera_forward': 26.9844}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshift_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 203914 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 17864 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoshift_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoshift_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthoshift_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.8302, 'sun_turned': 29.8302, 'camera_forward': 83.7402}, 'other box': {'authored': 27.9278, 'sun_turned': 27.9278, 'camera_forward': 34.0858}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshift_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 185375 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshift_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Pit, dE_OK 29.13; must be >= 10.0); 16983 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [255… |
| `parity.c18.lit_s2r_orthoshift_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoshift_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthoshiftonly_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 30.0488, 'sun_turned': 30.0488, 'camera_forward': 85.7246}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 51282 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthoshiftonly_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoshiftonly_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 28.0548, 'sun_turned': 28.0548, 'camera_forward': 85.5156}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 59607 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthoshiftonly_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthooff_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthooff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthooff_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthooff_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c18.lit_s2r_orthooff_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 37.1544, 'sun_turned': 37.1544, 'camera_forward': 83.7402}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c18.lit_s2r_orthooff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c18.lit_s2r_orthooff_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c18.lit_s2r_orthooff_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c18.lit_s2r_orthooff_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofill_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402, 'camera_pan': 32.5195, 'camera_yaw': 35.3703}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofill_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328, 'camera_pan': 3200, 'camera_yaw': 3277} px per state |
| `parity.c20.lit_s2r_orthofill_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 5 states; worst mean dE_OK 0.0008, worst over-threshold 0.0034%, lowest identical pixels 99.9966%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofill_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofill_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofill_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofill_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402, 'camera_pan': 32.5195, 'camera_yaw': 35.3703}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofill_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328, 'camera_pan': 3200, 'camera_yaw': 3277} px per state |
| `parity.c20.lit_s2r_orthofill_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 5 states; worst mean dE_OK 0.0008, worst over-threshold 0.0034%, lowest identical pixels 99.9966%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofill_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofill_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofill_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofillshift_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.7909, 'sun_turned': 29.7909, 'camera_forward': 87.252}, 'other box': {'authored': 25.5306, 'sun_turned': 25.5306, 'camera_forward': 28.001}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshift_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofillshift_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 207242 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshift_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshift_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofillshift_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofillshift_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 31.0509, 'sun_turned': 31.0509, 'camera_forward': 83.7402}, 'other box': {'authored': 28.6522, 'sun_turned': 28.6522, 'camera_forward': 35.0487}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshift_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3200, 'sun_turned': 3200, 'camera_forward': 3200} px per state |
| `parity.c20.lit_s2r_orthofillshift_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 188575 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshift_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshift_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofillshift_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 31.2695, 'sun_turned': 31.2695, 'camera_forward': 85.7246}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 51282 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.3243, 'sun_turned': 29.3243, 'camera_forward': 85.5156}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 59607 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofilloff_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilloff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilloff_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilloff_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofilloff_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofilloff_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilloff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilloff_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilloff_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofilloff_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofilltransparent_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofilltransparent_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.krom_vs_goo` | SKIP | no --goo-render requested |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.krom_vs_analytic` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.krom_vs_goo` | SKIP | no --goo-render requested |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl, against lit_s2r_orthoshadowoff_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_krom` | SKIP | no images of both scenes |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl, against lit_s2r_orthoshadowoff_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_krom` | SKIP | no images of both scenes |
| `c20.lit_s2r_orthofillshadow_forward.same_as_setting_off_glsl` | PASS | C20 World pass on vs off (glsl, against lit_s2r_orthoshadow_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_forward.same_as_setting_off_krom` | SKIP | no images of both scenes |
| `c20.lit_s2r_orthofillshadow_deferred.same_as_setting_off_glsl` | PASS | C20 World pass on vs off (glsl, against lit_s2r_orthoshadow_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_deferred.same_as_setting_off_krom` | SKIP | no images of both scenes |
| `c20.lit_s2r_orthoworld_forward.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworld_deferred.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldshift_forward.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldshift_deferred.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldshiftonly_forward.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldshiftonly_deferred.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldoff_forward.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoworldoff_deferred.sky_dome_as_documented` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthosky_forward.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthosky_deferred.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoenv_forward.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoenv_deferred.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoenvoff_forward.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthoenvoff_deferred.open_view` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthofillpost_forward.vignette_exported` | PASS | compositor: _CVignette, strength 0.7, Standard output (render path {'effect': 'vignette', 'strength': 0.699999988079071, 'compositor_nodes': True, 'render_to_texture': True}) |
| `parity.c20.lit_s2r_orthofillpost_forward.vignette_krom` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `c20.lit_s2r_orthofillpost_deferred.vignette_exported` | PASS | compositor: _CVignette, strength 0.7, Standard output (render path {'effect': 'vignette', 'strength': 0.699999988079071, 'compositor_nodes': True, 'render_to_texture': True}) |
| `parity.c20.lit_s2r_orthofillpost_deferred.vignette_krom` | SKIP | no Krom capture (run with --compile --run on a desktop) |
| `sdk.fuzion_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.stock_copy_intact_after_run` | PASS | git status clean; toolchain files present |
| `sdk.previous_fuzion_unchanged` | PASS | 4283 files: paths, sizes and mtimes unchanged; git status clean |
| `sdk.original_unchanged` | PASS | 3056 files: paths, sizes and mtimes unchanged |
| `runtime` | SKIP | Krom run not requested (needs the complete Kha toolchain and a desktop session); headless runs above |
