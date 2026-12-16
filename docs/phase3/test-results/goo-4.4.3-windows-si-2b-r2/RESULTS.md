# Fuzion regression results - goo-4.4.3-Goo-Engine

- Date (UTC): 2026-12-16T00:42:39+00:00
- Blender build: 4.4.3 Goo Engine (Goo Engine)
- Stock SDK copy: C:\Fuzion\TestResults\stock-sdk
- Test code: Fuzion checkout 97a69e5c01a89a46102ca1242afb3da4840710ac
- Fuzion SDK: C:\Fuzion\FuzionSDK-si-2b (built from Fuzion commit c34180451758c8ba6effe52ec1536d7683a3b8fb)
- Phases: gameplay_forward, gameplay_deferred, gameplay_binary, materials, npr_twirl, lit_transfer, lit_states, perf_lights_1, perf_lights_4, perf_lights_16, perf_cull_off, perf_cull_on, perf_cull_stockshadow, perf_world_ortho_plain_forward_off, perf_world_ortho_plain_forward_on, perf_world_ortho_plain_deferred_off, perf_world_ortho_plain_deferred_on, perf_world_ortho_sky_forward_off, perf_world_ortho_sky_forward_on, perf_world_ortho_sky_deferred_off, perf_world_ortho_sky_deferred_on, perf_world_persp_sky_forward_off, perf_world_persp_sky_forward_on, perf_world_persp_sky_deferred_off, perf_world_persp_sky_deferred_on, identity_sun_forward, identity_sun_deferred, identity_point_forward, identity_point_deferred, identity_spot_forward, identity_spot_deferred, identity_points_forward, identity_points_deferred, identity_atlas_forward, identity_atlas_deferred, identity_many_forward, identity_many_deferred, identity_ortho_forward, identity_ortho_deferred, identity_toon_forward, identity_toon_deferred, identity_transparent_forward, identity_transparent_deferred, identity_groups_forward, identity_groups_deferred, lit_s2r_sun_forward, lit_s2r_sun_deferred, lit_s2r_point_forward, lit_s2r_point_deferred, lit_s2r_spot_forward, lit_s2r_spot_deferred, lit_s2r_lights_forward, lit_s2r_lights_deferred, lit_s2r_shadows_forward, lit_s2r_atlas_deferred, lit_s2r_shadowspot_forward, lit_s2r_shadowpoint_deferred, lit_s2r_rig_forward, lit_s2r_mix_forward, lit_s2r_mix_deferred, lit_s2r_principled_forward, lit_s2r_many_forward, lit_s2r_many_deferred, lit_s2r_cull_forward, lit_s2r_cull_deferred, lit_s2r_orthoclip_forward, lit_s2r_orthoclip_deferred, lit_s2r_orthoshift_forward, lit_s2r_orthoshift_deferred, lit_s2r_orthoshiftonly_forward, lit_s2r_orthoshiftonly_deferred, lit_s2r_orthooff_forward, lit_s2r_orthooff_deferred, lit_s2r_orthoshadow_forward, lit_s2r_orthoshadow_deferred, lit_s2r_orthoshadowoff_forward, lit_s2r_orthoshadowoff_deferred, lit_s2r_orthoworld_forward, lit_s2r_orthoworld_deferred, lit_s2r_orthoworldshift_forward, lit_s2r_orthoworldshift_deferred, lit_s2r_orthoworldshiftonly_forward, lit_s2r_orthoworldshiftonly_deferred, lit_s2r_orthoworldoff_forward, lit_s2r_orthoworldoff_deferred, lit_s2r_toon_forward, lit_s2r_toon_deferred, lit_s2r_orthofill_forward, lit_s2r_orthofill_deferred, lit_s2r_orthofillshift_forward, lit_s2r_orthofillshift_deferred, lit_s2r_orthofillshiftonly_forward, lit_s2r_orthofillshiftonly_deferred, lit_s2r_orthofilloff_forward, lit_s2r_orthofilloff_deferred, lit_s2r_orthofilltransparent_forward, lit_s2r_orthofilltransparent_deferred, lit_s2r_orthosky_forward, lit_s2r_orthosky_deferred, lit_s2r_orthoenv_forward, lit_s2r_orthoenv_deferred, lit_s2r_orthoenvoff_forward, lit_s2r_orthoenvoff_deferred, lit_s2r_orthofillpost_forward, lit_s2r_orthofillpost_deferred, lit_s2r_orthofillshadow_forward, lit_s2r_orthofillshadow_deferred, lit_s2r_info_forward, lit_s2r_info_deferred, lit_s2r_infospot_forward, lit_s2r_infospot_deferred, lit_s2r_infowindow_forward, lit_s2r_infowindow_deferred, lit_s2r_infodim_forward, lit_s2r_infodim_deferred, lit_s2r_infomany_forward, lit_s2r_infomany_deferred, lit_s2r_infogroups_forward, lit_s2r_infogroups_deferred, lit_s2r_inforig_forward, lit_s2r_infoenv_forward, perf_info_1_forward_info, perf_info_1_forward_s2r, perf_info_1_deferred_info, perf_info_1_deferred_s2r, perf_info_4_forward_info, perf_info_4_forward_s2r, perf_info_4_deferred_info, perf_info_4_deferred_s2r, perf_info_16_forward_info, perf_info_16_forward_s2r, perf_info_16_deferred_info, perf_info_16_deferred_s2r, info_fallback_forward, info_fallback_deferred, perf_info_1_forward_groups, perf_info_1_deferred_groups, perf_info_4_forward_groups, perf_info_4_deferred_groups, perf_info_16_forward_groups, perf_info_16_deferred_groups, info_session_b, info_session_c, groups_s2r_forward, groups_s2r_deferred; target krom; compile True; run True; headless True; world probes on; cmft OpenCL off (--cmft-opencl-off, D21 option a)
- Totals: **5359 passed, 0 failed, 1 skipped, 110 expected failures (known stock defects), 136 informational**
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
| `sdk.fuzion_built_from_these_patches` | PASS | 16 patches match sdk/patches |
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
| `export.fuzion.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_forward_off.references_complete` | PASS | 50 references, all present |
| `export.fuzion.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_forward_on.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.fuzion.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.fuzion.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_forward_on.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.fuzion.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_world_persp_sky_forward_off` | PASS |  |
| `export.fuzion.perf_world_persp_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.fuzion.perf_world_persp_sky_forward_on` | PASS |  |
| `export.fuzion.perf_world_persp_sky_forward_on.references_complete` | PASS | 50 references, all present |
| `export.fuzion.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.fuzion.perf_world_persp_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.fuzion.perf_world_persp_sky_deferred_on.references_complete` | PASS | 54 references, all present |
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
| `export.fuzion.identity_transparent_forward` | PASS |  |
| `export.fuzion.identity_transparent_forward.references_complete` | PASS | 36 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.fuzion.identity_transparent_deferred` | PASS |  |
| `export.fuzion.identity_transparent_deferred.references_complete` | PASS | 40 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.fuzion.identity_groups_forward` | PASS |  |
| `export.fuzion.identity_groups_forward.references_complete` | PASS | 52 references, all present |
| `export.fuzion.identity_groups_deferred` | PASS |  |
| `export.fuzion.identity_groups_deferred.references_complete` | PASS | 56 references, all present |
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
| `export.fuzion.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_toon_forward` | PASS |  |
| `export.fuzion.lit_s2r_toon_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_toon_deferred` | PASS |  |
| `export.fuzion.lit_s2r_toon_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_orthofill_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofill_forward.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthofill_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofill_deferred.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshift_forward.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofilloff_forward.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 39 references, all present |
| `export.fuzion.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 43 references, all present |
| `export.fuzion.lit_s2r_orthosky_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthosky_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthosky_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthosky_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthoenv_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoenv_forward.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoenv_deferred.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 42 references, all present |
| `export.fuzion.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 46 references, all present |
| `export.fuzion.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillpost_forward.references_complete` | PASS | 50 references, all present |
| `export.fuzion.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 34 references, all present |
| `export.fuzion.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 38 references, all present |
| `export.fuzion.lit_s2r_info_forward` | PASS |  |
| `export.fuzion.lit_s2r_info_forward.references_complete` | PASS | 72 references, all present |
| `export.fuzion.lit_s2r_info_deferred` | PASS |  |
| `export.fuzion.lit_s2r_info_deferred.references_complete` | PASS | 76 references, all present |
| `export.fuzion.lit_s2r_infospot_forward` | PASS |  |
| `export.fuzion.lit_s2r_infospot_forward.references_complete` | PASS | 72 references, all present |
| `export.fuzion.lit_s2r_infospot_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infospot_deferred.references_complete` | PASS | 76 references, all present |
| `export.fuzion.lit_s2r_infowindow_forward` | PASS |  |
| `export.fuzion.lit_s2r_infowindow_forward.references_complete` | PASS | 54 references, all present |
| `export.fuzion.lit_s2r_infowindow_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infowindow_deferred.references_complete` | PASS | 58 references, all present |
| `export.fuzion.lit_s2r_infodim_forward` | PASS |  |
| `export.fuzion.lit_s2r_infodim_forward.references_complete` | PASS | 72 references, all present |
| `export.fuzion.lit_s2r_infodim_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infodim_deferred.references_complete` | PASS | 76 references, all present |
| `export.fuzion.lit_s2r_infomany_forward` | PASS |  |
| `export.fuzion.lit_s2r_infomany_forward.references_complete` | PASS | 26 references, all present |
| `export.fuzion.lit_s2r_infomany_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infomany_deferred.references_complete` | PASS | 30 references, all present |
| `export.fuzion.lit_s2r_infogroups_forward` | PASS |  |
| `export.fuzion.lit_s2r_infogroups_forward.references_complete` | PASS | 151 references, all present |
| `export.fuzion.lit_s2r_infogroups_deferred` | PASS |  |
| `export.fuzion.lit_s2r_infogroups_deferred.references_complete` | PASS | 155 references, all present |
| `export.fuzion.lit_s2r_inforig_forward` | PASS |  |
| `export.fuzion.lit_s2r_inforig_forward.references_complete` | PASS | 29 references, all present |
| `export.fuzion.lit_s2r_infoenv_forward` | PASS |  |
| `export.fuzion.lit_s2r_infoenv_forward.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_1_forward_info` | PASS |  |
| `export.fuzion.perf_info_1_forward_info.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_1_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_1_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_1_deferred_info` | PASS |  |
| `export.fuzion.perf_info_1_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_1_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_1_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_4_forward_info` | PASS |  |
| `export.fuzion.perf_info_4_forward_info.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_4_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_4_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_4_deferred_info` | PASS |  |
| `export.fuzion.perf_info_4_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_4_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_4_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_16_forward_info` | PASS |  |
| `export.fuzion.perf_info_16_forward_info.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_16_forward_s2r` | PASS |  |
| `export.fuzion.perf_info_16_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_16_deferred_info` | PASS |  |
| `export.fuzion.perf_info_16_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_16_deferred_s2r` | PASS |  |
| `export.fuzion.perf_info_16_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.fuzion.info_fallback_forward` | PASS |  |
| `export.fuzion.info_fallback_forward.references_complete` | PASS | 66 references, all present |
| `export.fuzion.info_fallback_deferred` | PASS |  |
| `export.fuzion.info_fallback_deferred.references_complete` | PASS | 70 references, all present |
| `export.fuzion.perf_info_1_forward_groups` | PASS |  |
| `export.fuzion.perf_info_1_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_1_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_1_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_4_forward_groups` | PASS |  |
| `export.fuzion.perf_info_4_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_4_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_4_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.fuzion.perf_info_16_forward_groups` | PASS |  |
| `export.fuzion.perf_info_16_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.fuzion.perf_info_16_deferred_groups` | PASS |  |
| `export.fuzion.perf_info_16_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.fuzion.info_session_b` | PASS |  |
| `export.fuzion.info_session_b.references_complete` | PASS | 151 references, all present |
| `export.fuzion.info_session_c` | PASS |  |
| `export.fuzion.info_session_c.references_complete` | PASS | 151 references, all present |
| `export.fuzion.groups_s2r_forward` | PASS |  |
| `export.fuzion.groups_s2r_forward.references_complete` | PASS | 36 references, all present |
| `export.fuzion.groups_s2r_deferred` | PASS |  |
| `export.fuzion.groups_s2r_deferred.references_complete` | PASS | 40 references, all present |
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
| `export.stock.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.stock.perf_world_ortho_plain_forward_off.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.stock.perf_world_ortho_plain_forward_on.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.stock.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.stock.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.stock.perf_world_ortho_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.stock.perf_world_ortho_sky_forward_on.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.stock.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.stock.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_world_persp_sky_forward_off` | PASS |  |
| `export.stock.perf_world_persp_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_persp_sky_forward_on` | PASS |  |
| `export.stock.perf_world_persp_sky_forward_on.references_complete` | PASS | 50 references, all present |
| `export.stock.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.stock.perf_world_persp_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.stock.perf_world_persp_sky_deferred_on.references_complete` | PASS | 54 references, all present |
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
| `export.stock.identity_transparent_forward` | PASS |  |
| `export.stock.identity_transparent_forward.references_complete` | PASS | 36 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.stock.identity_transparent_deferred` | PASS |  |
| `export.stock.identity_transparent_deferred.references_complete` | PASS | 40 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.stock.identity_groups_forward` | PASS |  |
| `export.stock.identity_groups_forward.references_complete` | PASS | 52 references, all present |
| `export.stock.identity_groups_deferred` | PASS |  |
| `export.stock.identity_groups_deferred.references_complete` | PASS | 56 references, all present |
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
| `export.stock.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_toon_forward` | PASS |  |
| `export.stock.lit_s2r_toon_forward.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_toon_deferred` | PASS |  |
| `export.stock.lit_s2r_toon_deferred.references_complete` | PASS | 38 references, all present |
| `export.stock.lit_s2r_orthofill_forward` | PASS |  |
| `export.stock.lit_s2r_orthofill_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofill_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofill_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshift_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.stock.lit_s2r_orthofilloff_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.stock.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 35 references, all present |
| `export.stock.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 39 references, all present |
| `export.stock.lit_s2r_orthosky_forward` | PASS |  |
| `export.stock.lit_s2r_orthosky_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthosky_deferred` | PASS |  |
| `export.stock.lit_s2r_orthosky_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoenv_forward` | PASS |  |
| `export.stock.lit_s2r_orthoenv_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoenv_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.stock.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 42 references, all present |
| `export.stock.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.stock.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillpost_forward.references_complete` | PASS | 46 references, all present |
| `export.stock.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 50 references, all present |
| `export.stock.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.stock.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.stock.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 34 references, all present |
| `export.stock.lit_s2r_info_forward` | PASS |  |
| `export.stock.lit_s2r_info_forward.references_complete` | PASS | 72 references, all present |
| `export.stock.lit_s2r_info_deferred` | PASS |  |
| `export.stock.lit_s2r_info_deferred.references_complete` | PASS | 76 references, all present |
| `export.stock.lit_s2r_infospot_forward` | PASS |  |
| `export.stock.lit_s2r_infospot_forward.references_complete` | PASS | 72 references, all present |
| `export.stock.lit_s2r_infospot_deferred` | PASS |  |
| `export.stock.lit_s2r_infospot_deferred.references_complete` | PASS | 76 references, all present |
| `export.stock.lit_s2r_infowindow_forward` | PASS |  |
| `export.stock.lit_s2r_infowindow_forward.references_complete` | PASS | 54 references, all present |
| `export.stock.lit_s2r_infowindow_deferred` | PASS |  |
| `export.stock.lit_s2r_infowindow_deferred.references_complete` | PASS | 58 references, all present |
| `export.stock.lit_s2r_infodim_forward` | PASS |  |
| `export.stock.lit_s2r_infodim_forward.references_complete` | PASS | 72 references, all present |
| `export.stock.lit_s2r_infodim_deferred` | PASS |  |
| `export.stock.lit_s2r_infodim_deferred.references_complete` | PASS | 76 references, all present |
| `export.stock.lit_s2r_infomany_forward` | PASS |  |
| `export.stock.lit_s2r_infomany_forward.references_complete` | PASS | 26 references, all present |
| `export.stock.lit_s2r_infomany_deferred` | PASS |  |
| `export.stock.lit_s2r_infomany_deferred.references_complete` | PASS | 30 references, all present |
| `export.stock.lit_s2r_infogroups_forward` | PASS |  |
| `export.stock.lit_s2r_infogroups_forward.references_complete` | PASS | 151 references, all present |
| `export.stock.lit_s2r_infogroups_deferred` | PASS |  |
| `export.stock.lit_s2r_infogroups_deferred.references_complete` | PASS | 155 references, all present |
| `export.stock.lit_s2r_inforig_forward` | PASS |  |
| `export.stock.lit_s2r_inforig_forward.references_complete` | PASS | 29 references, all present |
| `export.stock.lit_s2r_infoenv_forward` | PASS |  |
| `export.stock.lit_s2r_infoenv_forward.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_1_forward_info` | PASS |  |
| `export.stock.perf_info_1_forward_info.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_1_forward_s2r` | PASS |  |
| `export.stock.perf_info_1_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_1_deferred_info` | PASS |  |
| `export.stock.perf_info_1_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_1_deferred_s2r` | PASS |  |
| `export.stock.perf_info_1_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_4_forward_info` | PASS |  |
| `export.stock.perf_info_4_forward_info.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_4_forward_s2r` | PASS |  |
| `export.stock.perf_info_4_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_4_deferred_info` | PASS |  |
| `export.stock.perf_info_4_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_4_deferred_s2r` | PASS |  |
| `export.stock.perf_info_4_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_16_forward_info` | PASS |  |
| `export.stock.perf_info_16_forward_info.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_16_forward_s2r` | PASS |  |
| `export.stock.perf_info_16_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_16_deferred_info` | PASS |  |
| `export.stock.perf_info_16_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_16_deferred_s2r` | PASS |  |
| `export.stock.perf_info_16_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.stock.info_fallback_forward` | PASS |  |
| `export.stock.info_fallback_forward.references_complete` | PASS | 66 references, all present |
| `export.stock.info_fallback_deferred` | PASS |  |
| `export.stock.info_fallback_deferred.references_complete` | PASS | 70 references, all present |
| `export.stock.perf_info_1_forward_groups` | PASS |  |
| `export.stock.perf_info_1_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_1_deferred_groups` | PASS |  |
| `export.stock.perf_info_1_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_4_forward_groups` | PASS |  |
| `export.stock.perf_info_4_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_4_deferred_groups` | PASS |  |
| `export.stock.perf_info_4_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.stock.perf_info_16_forward_groups` | PASS |  |
| `export.stock.perf_info_16_forward_groups.references_complete` | PASS | 54 references, all present |
| `export.stock.perf_info_16_deferred_groups` | PASS |  |
| `export.stock.perf_info_16_deferred_groups.references_complete` | PASS | 58 references, all present |
| `export.stock.info_session_b` | PASS |  |
| `export.stock.info_session_b.references_complete` | PASS | 151 references, all present |
| `export.stock.info_session_c` | PASS |  |
| `export.stock.info_session_c.references_complete` | PASS | 151 references, all present |
| `export.stock.groups_s2r_forward` | PASS |  |
| `export.stock.groups_s2r_forward.references_complete` | PASS | 36 references, all present |
| `export.stock.groups_s2r_deferred` | PASS |  |
| `export.stock.groups_s2r_deferred.references_complete` | PASS | 40 references, all present |
| `export.previous.gameplay_forward` | PASS |  |
| `export.previous.gameplay_forward.references_complete` | PASS | 86 references, all present |
| `export.previous.gameplay_deferred` | PASS |  |
| `export.previous.gameplay_deferred.references_complete` | PASS | 90 references, all present |
| `export.previous.gameplay_binary` | PASS |  |
| `export.previous.gameplay_binary.references_complete` | PASS | 86 references, all present |
| `export.previous.materials` | PASS |  |
| `export.previous.materials.references_complete` | PASS | 690 references, all present |
| `export.previous.npr_twirl` | PASS |  |
| `export.previous.npr_twirl.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_transfer` | PASS |  |
| `export.previous.lit_transfer.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_states` | PASS |  |
| `export.previous.lit_states.references_complete` | PASS | 55 references, all present |
| `export.previous.perf_lights_1` | PASS |  |
| `export.previous.perf_lights_1.references_complete` | PASS | 74 references, all present |
| `export.previous.perf_lights_4` | PASS |  |
| `export.previous.perf_lights_4.references_complete` | PASS | 74 references, all present |
| `export.previous.perf_lights_16` | PASS |  |
| `export.previous.perf_lights_16.references_complete` | PASS | 74 references, all present |
| `export.previous.perf_cull_off` | PASS |  |
| `export.previous.perf_cull_off.references_complete` | PASS | 90 references, all present |
| `export.previous.perf_cull_on` | PASS |  |
| `export.previous.perf_cull_on.references_complete` | PASS | 90 references, all present |
| `export.previous.perf_cull_stockshadow` | PASS |  |
| `export.previous.perf_cull_stockshadow.references_complete` | PASS | 90 references, all present |
| `export.previous.perf_world_ortho_plain_forward_off` | PASS |  |
| `export.previous.perf_world_ortho_plain_forward_off.references_complete` | PASS | 50 references, all present |
| `export.previous.perf_world_ortho_plain_forward_on` | PASS |  |
| `export.previous.perf_world_ortho_plain_forward_on.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_world_ortho_plain_deferred_off` | PASS |  |
| `export.previous.perf_world_ortho_plain_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_world_ortho_plain_deferred_on` | PASS |  |
| `export.previous.perf_world_ortho_plain_deferred_on.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_world_ortho_sky_forward_off` | PASS |  |
| `export.previous.perf_world_ortho_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.previous.perf_world_ortho_sky_forward_on` | PASS |  |
| `export.previous.perf_world_ortho_sky_forward_on.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_world_ortho_sky_deferred_off` | PASS |  |
| `export.previous.perf_world_ortho_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_world_ortho_sky_deferred_on` | PASS |  |
| `export.previous.perf_world_ortho_sky_deferred_on.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_world_persp_sky_forward_off` | PASS |  |
| `export.previous.perf_world_persp_sky_forward_off.references_complete` | PASS | 50 references, all present |
| `export.previous.perf_world_persp_sky_forward_on` | PASS |  |
| `export.previous.perf_world_persp_sky_forward_on.references_complete` | PASS | 50 references, all present |
| `export.previous.perf_world_persp_sky_deferred_off` | PASS |  |
| `export.previous.perf_world_persp_sky_deferred_off.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_world_persp_sky_deferred_on` | PASS |  |
| `export.previous.perf_world_persp_sky_deferred_on.references_complete` | PASS | 54 references, all present |
| `export.previous.identity_sun_forward` | PASS |  |
| `export.previous.identity_sun_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_sun_deferred` | PASS |  |
| `export.previous.identity_sun_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_point_forward` | PASS |  |
| `export.previous.identity_point_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_point_deferred` | PASS |  |
| `export.previous.identity_point_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_spot_forward` | PASS |  |
| `export.previous.identity_spot_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_spot_deferred` | PASS |  |
| `export.previous.identity_spot_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_points_forward` | PASS |  |
| `export.previous.identity_points_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_points_deferred` | PASS |  |
| `export.previous.identity_points_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_atlas_forward` | PASS |  |
| `export.previous.identity_atlas_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_atlas_deferred` | PASS |  |
| `export.previous.identity_atlas_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_many_forward` | PASS |  |
| `export.previous.identity_many_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_many_deferred` | PASS |  |
| `export.previous.identity_many_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_ortho_forward` | PASS |  |
| `export.previous.identity_ortho_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.identity_ortho_deferred` | PASS |  |
| `export.previous.identity_ortho_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.identity_toon_forward` | PASS |  |
| `export.previous.identity_toon_forward.references_complete` | PASS | 58 references, all present |
| `export.previous.identity_toon_deferred` | PASS |  |
| `export.previous.identity_toon_deferred.references_complete` | PASS | 62 references, all present |
| `export.previous.identity_transparent_forward` | PASS |  |
| `export.previous.identity_transparent_forward.references_complete` | PASS | 36 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.previous.identity_transparent_deferred` | PASS |  |
| `export.previous.identity_transparent_deferred.references_complete` | PASS | 40 references; the one missing is World_radiance.hdr, the radiance map the world's probe names and Armory never writes with Film > Transparent: stock defect C23, documented (c23.*), not fixed by Fuzion |
| `export.previous.identity_groups_forward` | PASS |  |
| `export.previous.identity_groups_forward.references_complete` | PASS | 52 references, all present |
| `export.previous.identity_groups_deferred` | PASS |  |
| `export.previous.identity_groups_deferred.references_complete` | PASS | 56 references, all present |
| `export.previous.lit_s2r_sun_forward` | PASS |  |
| `export.previous.lit_s2r_sun_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_sun_deferred` | PASS |  |
| `export.previous.lit_s2r_sun_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_point_forward` | PASS |  |
| `export.previous.lit_s2r_point_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_point_deferred` | PASS |  |
| `export.previous.lit_s2r_point_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_spot_forward` | PASS |  |
| `export.previous.lit_s2r_spot_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_spot_deferred` | PASS |  |
| `export.previous.lit_s2r_spot_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_lights_forward` | PASS |  |
| `export.previous.lit_s2r_lights_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_lights_deferred` | PASS |  |
| `export.previous.lit_s2r_lights_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_shadows_forward` | PASS |  |
| `export.previous.lit_s2r_shadows_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_atlas_deferred` | PASS |  |
| `export.previous.lit_s2r_atlas_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_shadowspot_forward` | PASS |  |
| `export.previous.lit_s2r_shadowspot_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_shadowpoint_deferred` | PASS |  |
| `export.previous.lit_s2r_shadowpoint_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_rig_forward` | PASS |  |
| `export.previous.lit_s2r_rig_forward.references_complete` | PASS | 29 references, all present |
| `export.previous.lit_s2r_mix_forward` | PASS |  |
| `export.previous.lit_s2r_mix_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_mix_deferred` | PASS |  |
| `export.previous.lit_s2r_mix_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_principled_forward` | PASS |  |
| `export.previous.lit_s2r_principled_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_many_forward` | PASS |  |
| `export.previous.lit_s2r_many_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_many_deferred` | PASS |  |
| `export.previous.lit_s2r_many_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_cull_forward` | PASS |  |
| `export.previous.lit_s2r_cull_forward.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_cull_deferred` | PASS |  |
| `export.previous.lit_s2r_cull_deferred.references_complete` | PASS | 58 references, all present |
| `export.previous.lit_s2r_orthoclip_forward` | PASS |  |
| `export.previous.lit_s2r_orthoclip_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthoclip_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoclip_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshift_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthoshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshift_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshiftonly_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthoshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshiftonly_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthooff_forward` | PASS |  |
| `export.previous.lit_s2r_orthooff_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthooff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthooff_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoshadow_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshadow_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoshadow_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshadow_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoshadowoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoshadowoff_forward.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_orthoshadowoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoshadowoff_deferred.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthoworld_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworld_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthoworld_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworld_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoworldshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldshift_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoworldshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldshift_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthoworldshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldshiftonly_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoworldshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldshiftonly_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthoworldoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoworldoff_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoworldoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoworldoff_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_toon_forward` | PASS |  |
| `export.previous.lit_s2r_toon_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_toon_deferred` | PASS |  |
| `export.previous.lit_s2r_toon_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_orthofill_forward` | PASS |  |
| `export.previous.lit_s2r_orthofill_forward.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthofill_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofill_deferred.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_orthofillshift_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshift_forward.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthofillshift_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshift_deferred.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_orthofillshiftonly_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshiftonly_forward.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthofillshiftonly_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshiftonly_deferred.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_orthofilloff_forward` | PASS |  |
| `export.previous.lit_s2r_orthofilloff_forward.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthofilloff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofilloff_deferred.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_orthofilltransparent_forward` | PASS |  |
| `export.previous.lit_s2r_orthofilltransparent_forward.references_complete` | PASS | 39 references, all present |
| `export.previous.lit_s2r_orthofilltransparent_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofilltransparent_deferred.references_complete` | PASS | 43 references, all present |
| `export.previous.lit_s2r_orthosky_forward` | PASS |  |
| `export.previous.lit_s2r_orthosky_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthosky_deferred` | PASS |  |
| `export.previous.lit_s2r_orthosky_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthoenv_forward` | PASS |  |
| `export.previous.lit_s2r_orthoenv_forward.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthoenv_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoenv_deferred.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthoenvoff_forward` | PASS |  |
| `export.previous.lit_s2r_orthoenvoff_forward.references_complete` | PASS | 42 references, all present |
| `export.previous.lit_s2r_orthoenvoff_deferred` | PASS |  |
| `export.previous.lit_s2r_orthoenvoff_deferred.references_complete` | PASS | 46 references, all present |
| `export.previous.lit_s2r_orthofillpost_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillpost_forward.references_complete` | PASS | 50 references, all present |
| `export.previous.lit_s2r_orthofillpost_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillpost_deferred.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_orthofillshadow_forward` | PASS |  |
| `export.previous.lit_s2r_orthofillshadow_forward.references_complete` | PASS | 34 references, all present |
| `export.previous.lit_s2r_orthofillshadow_deferred` | PASS |  |
| `export.previous.lit_s2r_orthofillshadow_deferred.references_complete` | PASS | 38 references, all present |
| `export.previous.lit_s2r_info_forward` | PASS |  |
| `export.previous.lit_s2r_info_forward.references_complete` | PASS | 72 references, all present |
| `export.previous.lit_s2r_info_deferred` | PASS |  |
| `export.previous.lit_s2r_info_deferred.references_complete` | PASS | 76 references, all present |
| `export.previous.lit_s2r_infospot_forward` | PASS |  |
| `export.previous.lit_s2r_infospot_forward.references_complete` | PASS | 72 references, all present |
| `export.previous.lit_s2r_infospot_deferred` | PASS |  |
| `export.previous.lit_s2r_infospot_deferred.references_complete` | PASS | 76 references, all present |
| `export.previous.lit_s2r_infowindow_forward` | PASS |  |
| `export.previous.lit_s2r_infowindow_forward.references_complete` | PASS | 54 references, all present |
| `export.previous.lit_s2r_infowindow_deferred` | PASS |  |
| `export.previous.lit_s2r_infowindow_deferred.references_complete` | PASS | 58 references, all present |
| `export.previous.lit_s2r_infodim_forward` | PASS |  |
| `export.previous.lit_s2r_infodim_forward.references_complete` | PASS | 72 references, all present |
| `export.previous.lit_s2r_infodim_deferred` | PASS |  |
| `export.previous.lit_s2r_infodim_deferred.references_complete` | PASS | 76 references, all present |
| `export.previous.lit_s2r_infomany_forward` | PASS |  |
| `export.previous.lit_s2r_infomany_forward.references_complete` | PASS | 26 references, all present |
| `export.previous.lit_s2r_infomany_deferred` | PASS |  |
| `export.previous.lit_s2r_infomany_deferred.references_complete` | PASS | 30 references, all present |
| `export.previous.lit_s2r_inforig_forward` | PASS |  |
| `export.previous.lit_s2r_inforig_forward.references_complete` | PASS | 29 references, all present |
| `export.previous.lit_s2r_infoenv_forward` | PASS |  |
| `export.previous.lit_s2r_infoenv_forward.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_1_forward_info` | PASS |  |
| `export.previous.perf_info_1_forward_info.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_1_forward_s2r` | PASS |  |
| `export.previous.perf_info_1_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_1_deferred_info` | PASS |  |
| `export.previous.perf_info_1_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_info_1_deferred_s2r` | PASS |  |
| `export.previous.perf_info_1_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_info_4_forward_info` | PASS |  |
| `export.previous.perf_info_4_forward_info.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_4_forward_s2r` | PASS |  |
| `export.previous.perf_info_4_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_4_deferred_info` | PASS |  |
| `export.previous.perf_info_4_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_info_4_deferred_s2r` | PASS |  |
| `export.previous.perf_info_4_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_info_16_forward_info` | PASS |  |
| `export.previous.perf_info_16_forward_info.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_16_forward_s2r` | PASS |  |
| `export.previous.perf_info_16_forward_s2r.references_complete` | PASS | 54 references, all present |
| `export.previous.perf_info_16_deferred_info` | PASS |  |
| `export.previous.perf_info_16_deferred_info.references_complete` | PASS | 58 references, all present |
| `export.previous.perf_info_16_deferred_s2r` | PASS |  |
| `export.previous.perf_info_16_deferred_s2r.references_complete` | PASS | 58 references, all present |
| `export.previous.info_fallback_forward` | PASS |  |
| `export.previous.info_fallback_forward.references_complete` | PASS | 66 references, all present |
| `export.previous.info_fallback_deferred` | PASS |  |
| `export.previous.info_fallback_deferred.references_complete` | PASS | 70 references, all present |
| `export.previous.groups_s2r_forward` | PASS |  |
| `export.previous.groups_s2r_forward.references_complete` | PASS | 36 references, all present |
| `export.previous.groups_s2r_deferred` | PASS |  |
| `export.previous.groups_s2r_deferred.references_complete` | PASS | 40 references, all present |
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
| `sdk.envmap_generator_identical` | INFO | identical: 2 Armory probe scripts, 4 cmft files and 3 kraffiti binaries identical; make_world.py differs only by patch 0016, outside the radiance-map code |
| `regression.identical_output.gameplay_forward` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene files identical except… |
| `regression.identical_output.gameplay_deferred` | PASS | 95 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive … |
| `regression.identical_output.gameplay_binary` | PASS | 93 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added); scene fil… |
| `regression.identical_output.materials` | PASS | 404 files compared; differences limited to files of newly supported nodes ['ShaderNodeBsdfToon', 'ShaderNodeShaderInfo', 'ShaderNodeShaderToRGB', 'ShaderNodeTwirl']; lit-node coverage materials ['cov_ShaderNodeShaderInfo', 'cov_ShaderNodeShaderToRGB']: ['build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeBsdfToon_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/cov_ShaderNodeShaderInfo_… |
| `regression.identical_output.npr_twirl` | PASS | 61 files compared; differences limited to Twirl material and its mesh: ['build_fuzion_baseline/compiled/Assets/meshes/mesh_TwirlPlane.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/NPR_Twirl_Mat_mesh.vert.glsl']; env maps identical except Blender's JPEG comment … |
| `regression.identical_output.lit_transfer` | PASS | 61 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compiled.inc: only #define _CToneStandard added (stock falls back to Off), compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.lit_states` | PASS | 78 files compared; differences limited to C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.arm']; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_1` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_4` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_lights_16` | PASS | 96 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.perf_cull_off` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.perf_cull_on` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.perf_cull_stockshadow` | PASS | 109 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_b… |
| `regression.identical_output.perf_world_ortho_plain_forward_off` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_plain_forward_on` | PASS | 77 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_plain_deferred_off` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_plain_deferred_on` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_sky_forward_off` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_sky_forward_on` | PASS | 77 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_ortho_sky_deferred_off` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_ortho_sky_deferred_on` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_persp_sky_forward_off` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_persp_sky_forward_on` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfGround_Mat_data.arm', 'build_fuzion_baseline/compiled/… |
| `regression.identical_output.perf_world_persp_sky_deferred_off` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.perf_world_persp_sky_deferred_on` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfBall_Mat_mesh.frag.glsl', 'build_fuzion_ba… |
| `regression.identical_output.identity_sun_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.render_time, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_sun_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_point_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_spot_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_points_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_atlas_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_many_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_forward` | PASS | 69 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_ortho_deferred` | PASS | 71 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_toon_forward` | PASS | 75 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_toon_deferred` | PASS | 77 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_transparent_forward` | PASS | 57 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_transparent_deferred` | PASS | 59 files compared; differences limited to none: none; identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_groups_forward` | PASS | 72 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
| `regression.identical_output.identity_groups_deferred` | PASS | 74 files compared; differences limited to none: none; env maps identical except Blender's JPEG comment metadata (env_World.jpg: Blender:Date, Blender:File, Blender:RenderTime, Blender:cycles.ViewLayer.total_time); identical except the C9 Standard output transform (compositor_pass.frag.glsl: only the inactive _CToneStandard block added) |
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
| `regression.identical_output.lit_s2r_orthoworldshift_forward` | PASS | 75 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldshift_deferred` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoworldshiftonly_forward` | PASS | 75 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldshiftonly_deferred` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoworldoff_forward` | PASS | 75 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoworldoff_deferred` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_toon_forward` | PASS | 65 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sp… |
| `regression.identical_output.lit_s2r_toon_deferred` | PASS | 69 files compared; differences limited to the lit-node materials' shader files and the Toon BSDF material Toon_Direct_Mat's shader files (D18): ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Sha… |
| `regression.identical_output.lit_s2r_orthofill_forward` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofill_deferred` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshift_forward` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillshift_deferred` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshiftonly_forward` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillshiftonly_deferred` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofilloff_forward` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofilloff_deferred` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofilltransparent_forward` | PASS | 64 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofilltransparent_deferred` | PASS | 68 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthosky_forward` | PASS | 73 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthosky_deferred` | PASS | 77 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoenv_forward` | PASS | 72 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoenv_deferred` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthoenvoff_forward` | PASS | 71 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthoenvoff_deferred` | PASS | 75 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillpost_forward` | PASS | 76 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Ground_Mat_data.json', 'build_fuzion_baseline/compiled/S… |
| `regression.identical_output.lit_s2r_orthofillpost_deferred` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_C18_Far_Mat_mesh.frag.glsl', 'build_fuzion_baseli… |
| `regression.identical_output.lit_s2r_orthofillshadow_forward` | PASS | 61 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Sphere_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R… |
| `regression.identical_output.lit_s2r_orthofillshadow_deferred` | PASS | 65 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_Plane_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compi… |
| `regression.identical_output.lit_s2r_info_forward` | PASS | 81 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_info_deferred` | PASS | 85 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infospot_forward` | PASS | 81 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infospot_deferred` | PASS | 85 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infowindow_forward` | PASS | 79 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infowindow_deferred` | PASS | 83 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infodim_forward` | PASS | 81 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.lit_s2r_infodim_deferred` | PASS | 85 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'bui… |
| `regression.identical_output.lit_s2r_infomany_forward` | PASS | 58 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoHalfLambert_Mat_data.json', 'build_fuzion_basel… |
| `regression.identical_output.lit_s2r_infomany_deferred` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoGround_Mat_mesh.frag.glsl', 'build_f… |
| `regression.identical_output.lit_s2r_infogroups_forward` | PASS | 124 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.lit_s2r_infogroups_deferred` | PASS | 128 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.fra… |
| `regression.identical_output.lit_s2r_inforig_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files and the C2 action file: ['build_fuzion_baseline/compiled/Assets/meshes/action_AV_Rig_AV_Shared_Dodge.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat_armskin_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat_armskin_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoRig_Mat… |
| `regression.identical_output.lit_s2r_infoenv_forward` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoAmbient_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoCast_Mat_data.json', 'build_fuzion_baseline/… |
| `regression.identical_output.perf_info_1_forward_info` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_forward_s2r` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_deferred_info` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_1_deferred_s2r` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_forward_info` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_forward_s2r` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_deferred_info` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_deferred_s2r` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_forward_info` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_forward_s2r` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_deferred_info` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_deferred_s2r` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.info_fallback_forward` | PASS | 77 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroups_Mat_data.json', … |
| `regression.identical_output.info_fallback_deferred` | PASS | 81 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_InfoMatGroupsTwin_M… |
| `regression.identical_output.perf_info_1_forward_groups` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_1_deferred_groups` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_4_forward_groups` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_4_deferred_groups` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.perf_info_16_forward_groups` | PASS | 78 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoGround_Mat_data.arm', 'build_fuzion_ba… |
| `regression.identical_output.perf_info_16_deferred_groups` | PASS | 80 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_PerfInfoBall_Mat_mesh.frag.glsl', … |
| `regression.identical_output.info_session_b` | PASS | 123 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.info_session_c` | PASS | 123 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultCast_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpDefaultDiffuse_Mat_data.json', 'bui… |
| `regression.identical_output.groups_s2r_forward` | PASS | 62 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_data.json', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsLamp_Mat_data.json', 'build_fuzion_baseline/com… |
| `regression.identical_output.groups_s2r_deferred` | PASS | 66 files compared; differences limited to the lit-node materials' shader files: ['build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_data.arm', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_fz_forward.frag.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_fz_forward.vert.glsl', 'build_fuzion_baseline/compiled/Shaders/S2R_GrpsGround_Mat_mesh.frag.glsl', 'build_f… |
| `regression.previous_fuzion_identical.gameplay_binary` | PASS | 93 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.gameplay_deferred` | PASS | 95 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.gameplay_forward` | PASS | 93 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.groups_s2r_deferred` | PASS | 66 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.groups_s2r_forward` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.identity_atlas_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_atlas_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_groups_deferred` | PASS | 74 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_groups_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_many_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_many_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_ortho_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_ortho_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_point_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_point_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_points_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_points_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_spot_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_spot_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_sun_deferred` | PASS | 71 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_sun_forward` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_toon_deferred` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_toon_forward` | PASS | 75 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.identity_transparent_deferred` | PASS | 59 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.identity_transparent_forward` | PASS | 57 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.info_fallback_deferred` | PASS | 81 files identical to the previous Fuzion SDK's export; scene files identical except the light-group fields gate 2b adds (D26): InfoFallback.arm: ['Key.fz_groups_0', 'Key.fz_groups_1', 'Key.fz_groups_2', 'Key.fz_groups_3']; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.info_fallback_forward` | PASS | 77 files identical to the previous Fuzion SDK's export; scene files identical except the light-group fields gate 2b adds (D26): InfoFallback.json: ['Key.fz_groups_0', 'Key.fz_groups_1', 'Key.fz_groups_2', 'Key.fz_groups_3']; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_atlas_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_cull_deferred` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_cull_forward` | PASS | 73 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_info_deferred` | PASS | 85 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_info_forward` | PASS | 81 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infodim_deferred` | PASS | 85 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infodim_forward` | PASS | 81 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infoenv_forward` | PASS | 78 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_infomany_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infomany_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_inforig_forward` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infospot_deferred` | PASS | 85 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infospot_forward` | PASS | 81 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infowindow_deferred` | PASS | 83 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_infowindow_forward` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_lights_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_lights_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_many_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_many_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_mix_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_mix_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoclip_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoclip_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoenv_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenv_forward` | PASS | 72 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenvoff_deferred` | PASS | 75 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthoenvoff_forward` | PASS | 71 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofill_deferred` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofill_forward` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofilloff_deferred` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofilloff_forward` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillpost_deferred` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillpost_forward` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshadow_deferred` | PASS | 65 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshadow_forward` | PASS | 61 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshift_deferred` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshift_forward` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshiftonly_deferred` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofillshiftonly_forward` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthofilltransparent_deferred` | PASS | 68 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthofilltransparent_forward` | PASS | 64 files identical to the previous Fuzion SDK's export |
| `regression.previous_fuzion_identical.lit_s2r_orthooff_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthooff_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadow_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadow_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadowoff_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshadowoff_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshift_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshift_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshiftonly_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoshiftonly_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthosky_deferred` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthosky_forward` | PASS | 73 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworld_deferred` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworld_forward` | PASS | 72 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldoff_deferred` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldoff_forward` | PASS | 75 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshift_deferred` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshift_forward` | PASS | 75 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshiftonly_deferred` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_orthoworldshiftonly_forward` | PASS | 75 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_point_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_point_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_principled_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_rig_forward` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadowpoint_deferred` | PASS | 64 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadows_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_shadowspot_forward` | PASS | 60 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_spot_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_spot_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_sun_deferred` | PASS | 62 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_sun_forward` | PASS | 58 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_toon_deferred` | PASS | 69 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_s2r_toon_forward` | PASS | 65 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.lit_states` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.lit_transfer` | PASS | 61 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.materials` | PASS | 404 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.npr_twirl` | PASS | 61 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_cull_off` | PASS | 109 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_cull_on` | PASS | 109 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_cull_stockshadow` | PASS | 109 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_16_deferred_info` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_16_deferred_s2r` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_16_forward_info` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_16_forward_s2r` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_1_deferred_info` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_1_deferred_s2r` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_1_forward_info` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_1_forward_s2r` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_4_deferred_info` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_4_deferred_s2r` | PASS | 80 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_4_forward_info` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_info_4_forward_s2r` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_lights_1` | PASS | 96 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_lights_16` | PASS | 96 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_lights_4` | PASS | 96 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_deferred_off` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_deferred_on` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_forward_off` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_plain_forward_on` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_deferred_off` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_deferred_on` | PASS | 79 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_forward_off` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_ortho_sky_forward_on` | PASS | 77 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_persp_sky_deferred_off` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_persp_sky_deferred_on` | PASS | 78 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_persp_sky_forward_off` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `regression.previous_fuzion_identical.perf_world_persp_sky_forward_on` | PASS | 76 files identical to the previous Fuzion SDK's export; env maps differing in JPEG comment metadata only: ['build_fuzion_baseline/compiled/Assets/envmaps/env_C20_Sky_World.jpg'] |
| `sdk.cmft_mode` | PASS | cmft without OpenCL (--cmft-opencl-off, D21): Armory's preference 'CMFT: Use OpenCL' recorded off in all 425 exports |
| `regression.radiance_maps_reproducible` | PASS | 2992 of 2992 radiance maps byte-identical in 280 compared export pairs (cmft on the CPU in every export) |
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
| `c23.fuzion.identity_transparent_forward.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.fuzion.identity_transparent_deferred.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.stock.identity_transparent_forward.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.stock.identity_transparent_deferred.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.previous.identity_transparent_forward.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.previous.identity_transparent_deferred.as_documented` | PASS | stock defect C23 as documented: the world draws its background colour, World_irradiance.json exists, the probe names World_radiance.hdr (0 mips), which does not exist, and no shader samples it (no _Rad) |
| `c23.fuzion.lit_s2r_orthofilltransparent_forward.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.stock.lit_s2r_orthofilltransparent_forward.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.fuzion.lit_s2r_orthofilltransparent_deferred.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `c23.stock.lit_s2r_orthofilltransparent_deferred.workaround` | PASS | Radiance off (C23 workaround): the probe names no radiance map, every reference exists, no _Rad define |
| `regression.material_coverage` | PASS | no node lost support; improved: ['ShaderNodeBsdfToon: unsupported -> accepted', 'ShaderNodeShaderInfo: unsupported -> accepted', 'ShaderNodeShaderToRGB: unsupported -> accepted', 'ShaderNodeTwirl: unsupported -> accepted']; Fuzion status counts {'cannot_instantiate': 1, 'accepted': 71, 'unsupported': 34, 'no_outputs': 1, 'accepted_with_warnings': 2} |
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
| `runtime.fuzion.gameplay_forward.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 237, 233, 255] mean [209.15, 211.21, 210.5, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_deferred.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [72, 108, 108, 255] max [216, 236, 233, 255] mean [209.28, 211.29, 210.58, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 116, 116, 255] max [216, 237, 233, 255] mean [209.13, 211.24, 210.53, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.lit_states.frame_captured` | PASS | 640x360, attempt 1, rgba min [62, 62, 62, 0] max [215, 213, 213, 255] mean [151.11, 155.35, 152.87, 185.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6285 frames over 8 s at 1920x1080: mean 1.273 ms, p50 1.203, p95 2.114, p99 2.704, max 8.926 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 66.89% busy); also working for Krom: Intel(R) Graphics (3D engine 62.86%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 86.3% of one core |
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
| `runtime.fuzion.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2344 frames over 8.002 s at 1920x1080: mean 3.414 ms, p50 3.370, p95 3.745, p99 3.988, max 8.481 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.4 MB of Krom's GPU memory; 3D engine 27.22% busy); also working for Krom: Intel(R) Graphics (3D engine 43.7%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 115.3% of one core |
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
| `runtime.fuzion.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2167 frames over 8 s at 1920x1080: mean 3.692 ms, p50 3.644, p95 4.109, p99 4.376, max 9.076 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 27.69% busy); also working for Krom: Intel(R) Graphics (3D engine 42.71%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 106.5% of one core |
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
| `runtime.fuzion.perf_cull_off.frame_times_measured_vsync_off` | PASS | 4500 frames over 8 s at 1920x1080: mean 1.778 ms, p50 1.639, p95 3.178, p99 3.818, max 8.371 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 72.31% busy); also working for Krom: Intel(R) Graphics (3D engine 56.24%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 104.9% of one core |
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
| `runtime.fuzion.perf_cull_on.frame_times_measured_vsync_off` | PASS | 4606 frames over 8.001 s at 1920x1080: mean 1.737 ms, p50 1.599, p95 3.026, p99 4.003, max 7.831 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 71.74% busy); also working for Krom: Intel(R) Graphics (3D engine 57.18%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 106.8% of one core |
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
| `runtime.fuzion.perf_cull_stockshadow.frame_times_measured_vsync_off` | PASS | 4911 frames over 8 s at 1920x1080: mean 1.629 ms, p50 1.506, p95 2.727, p99 3.583, max 9.040 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.1 MB of Krom's GPU memory; 3D engine 71.43% busy); also working for Krom: Intel(R) Graphics (3D engine 56.73%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 108.5% of one core |
| `runtime.fuzion.perf_cull_stockshadow.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [0, 0, 0, 0] max [176, 184, 192, 255] mean [86.22, 90.51, 96.92, 121.83], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.frame_times_measured_vsync_off` | PASS | 6506 frames over 8 s at 1920x1080: mean 1.230 ms, p50 1.115, p95 2.331, p99 3.924, max 8.516 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 98.9 MB of Krom's GPU memory; 3D engine 13.16% busy); also working for Krom: Intel(R) Graphics (3D engine 78.95%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 56.4% of one core |
| `runtime.fuzion.perf_world_ortho_plain_forward_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [33, 46, 66, 0] max [176, 184, 192, 255] mean [98.54, 105.24, 115.52, 121.83], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.frame_times_measured_vsync_off` | PASS | 7861 frames over 8 s at 1920x1080: mean 1.018 ms, p50 0.941, p95 1.675, p99 2.407, max 8.540 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.0 MB of Krom's GPU memory; 3D engine 18.45% busy); also working for Krom: Intel(R) Graphics (3D engine 82.4%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 70.0% of one core |
| `runtime.fuzion.perf_world_ortho_plain_forward_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [0, 0, 0, 0] max [176, 184, 192, 255] mean [86.22, 90.5, 96.92, 183.43], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.frame_times_measured_vsync_off` | PASS | 7526 frames over 8 s at 1920x1080: mean 1.063 ms, p50 1.001, p95 1.744, p99 2.154, max 8.215 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 145.8 MB of Krom's GPU memory; 3D engine 62.56% busy); also working for Krom: Intel(R) Graphics (3D engine 70.61%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 79.5% of one core |
| `runtime.fuzion.perf_world_ortho_plain_deferred_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_plain_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [33, 46, 66, 0] max [176, 184, 192, 255] mean [98.54, 105.24, 115.52, 121.83], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.frame_times_measured_vsync_off` | PASS | 6577 frames over 8.001 s at 1920x1080: mean 1.217 ms, p50 1.091, p95 2.220, p99 3.077, max 7.790 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 145.8 MB of Krom's GPU memory; 3D engine 50.81% busy); also working for Krom: Intel(R) Graphics (3D engine 78.57%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 66.3% of one core |
| `runtime.fuzion.perf_world_ortho_plain_deferred_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [0, 0, 0, 0] max [222, 227, 230, 255] mean [127.44, 134.76, 139.41, 121.84], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.frame_times_measured_vsync_off` | PASS | 7294 frames over 8 s at 1920x1080: mean 1.097 ms, p50 1.013, p95 1.965, p99 2.663, max 8.358 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.2 MB of Krom's GPU memory; 3D engine 25.79% busy); also working for Krom: Intel(R) Graphics (3D engine 80.78%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 65.6% of one core |
| `runtime.fuzion.perf_world_ortho_sky_forward_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [89, 113, 129, 0] max [222, 227, 230, 255] mean [148.7, 162.25, 171, 121.83], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.frame_times_measured_vsync_off` | PASS | 8065 frames over 8.001 s at 1920x1080: mean 0.992 ms, p50 0.923, p95 1.528, p99 2.022, max 7.662 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.2 MB of Krom's GPU memory; 3D engine 35.31% busy); also working for Krom: Intel(R) Graphics (3D engine 81.59%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 69.5% of one core |
| `runtime.fuzion.perf_world_ortho_sky_forward_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [0, 0, 0, 0] max [222, 227, 230, 255] mean [127.44, 134.76, 139.4, 183.44], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 5913 frames over 8.001 s at 1920x1080: mean 1.353 ms, p50 1.206, p95 2.374, p99 3.087, max 151.638 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.0 MB of Krom's GPU memory; 3D engine 63.37% busy); also working for Krom: Intel(R) Graphics (3D engine 70.7%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 72.7% of one core |
| `runtime.fuzion.perf_world_ortho_sky_deferred_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_ortho_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [89, 113, 129, 0] max [222, 227, 230, 255] mean [148.7, 162.25, 171, 121.83], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 5337 frames over 8 s at 1920x1080: mean 1.499 ms, p50 1.341, p95 2.538, p99 3.117, max 247.812 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.1 MB of Krom's GPU memory; 3D engine 67.88% busy); also working for Krom: Intel(R) Graphics (3D engine 64.16%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 55.9% of one core |
| `runtime.fuzion.perf_world_ortho_sky_deferred_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_off.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_forward_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 103, 118, 0] max [222, 227, 230, 255] mean [173.4, 182.4, 188.21, 173.87], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_persp_sky_forward_off.frame_times_measured_vsync_off` | PASS | 6865 frames over 8 s at 1920x1080: mean 1.165 ms, p50 1.070, p95 1.990, p99 2.750, max 34.318 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.3 MB of Krom's GPU memory; 3D engine 22.62% busy); also working for Krom: Intel(R) Graphics (3D engine 81.56%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 66.6% of one core |
| `runtime.fuzion.perf_world_persp_sky_forward_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_forward_on.the_render_path_draws_draw_calls_issued` | PASS | 9345 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_forward_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_forward_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_forward_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 103, 118, 0] max [222, 227, 230, 255] mean [173.4, 182.4, 188.21, 173.87], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_persp_sky_forward_on.frame_times_measured_vsync_off` | PASS | 8167 frames over 8.001 s at 1920x1080: mean 0.980 ms, p50 0.918, p95 1.536, p99 1.942, max 49.390 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.4 MB of Krom's GPU memory; 3D engine 27.15% busy); also working for Krom: Intel(R) Graphics (3D engine 82.22%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 74.0% of one core |
| `runtime.fuzion.perf_world_persp_sky_forward_on.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_off.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_off.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 103, 118, 0] max [222, 227, 230, 255] mean [173.4, 182.4, 188.19, 173.87], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.frame_times_measured_vsync_off` | PASS | 5585 frames over 8.001 s at 1920x1080: mean 1.433 ms, p50 1.309, p95 2.660, p99 3.225, max 7.244 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.2 MB of Krom's GPU memory; 3D engine 67.67% busy); also working for Krom: Intel(R) Graphics (3D engine 64.68%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 56.6% of one core |
| `runtime.fuzion.perf_world_persp_sky_deferred_off.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_on.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_world_persp_sky_deferred_on.the_render_path_draws_draw_calls_issued` | PASS | 11837 indexed draws in 617 frames |
| `headless.fuzion.perf_world_persp_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [81, 103, 118, 0] max [222, 227, 230, 255] mean [173.4, 182.4, 188.19, 173.87], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.frame_times_measured_vsync_off` | PASS | 5708 frames over 8 s at 1920x1080: mean 1.402 ms, p50 1.300, p95 2.481, p99 3.017, max 7.960 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.1 MB of Krom's GPU memory; 3D engine 67.5% busy); also working for Krom: Intel(R) Graphics (3D engine 60.58%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 55.3% of one core |
| `runtime.fuzion.perf_world_persp_sky_deferred_on.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_rig_forward.frame_captured` | PASS | 640x360, attempt 1, rgba min [56, 63, 75, 0] max [197, 194, 193, 255] mean [139.3, 138.1, 138.42, 206.55], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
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
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [243, 243, 243, 255] mean [136, 136.72, 149.63, 240.86], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.state_sun_turned` | PASS | Sun moved; 80.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.state_camera_forward` | PASS | Camera moved; 86.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshift_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [255, 255, 255, 255] mean [134.99, 137, 154.25, 254.65], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.state_sun_turned` | PASS | Sun moved; 77.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshift_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [231, 218, 144, 255] mean [124.32, 114.92, 107.55, 205.12], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.state_sun_turned` | PASS | Sun moved; 64.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.state_camera_forward` | PASS | Camera moved; 14.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [231, 218, 144, 255] mean [112.42, 116.43, 104.19, 253.66], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_sun_turned` | PASS | Sun moved; 63.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.state_camera_forward` | PASS | Camera moved; 14.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldshiftonly_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [231, 218, 144, 255] mean [114.11, 111.7, 97.75, 192.66], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.state_camera_forward` | PASS | Camera moved; 16.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldoff_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 0] max [231, 218, 144, 255] mean [114.11, 111.7, 97.75, 253.49], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.state_camera_forward` | PASS | Camera moved; 16.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoworldoff_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofill_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofill_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofill_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [243, 243, 243, 255] mean [135.83, 138.34, 156.26, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofill_forward.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_s2r_orthofill_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofill_forward.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_forward.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_forward.state_camera_pan` | PASS | Camera moved; 27.9% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_forward.state_camera_yaw` | PASS | Camera moved; 23.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofill_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofill_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofill_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [255, 255, 255, 255] mean [136.4, 138.86, 157.01, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofill_deferred.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_s2r_orthofill_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofill_deferred.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_deferred.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_deferred.state_camera_pan` | PASS | Camera moved; 27.9% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_deferred.state_camera_yaw` | PASS | Camera moved; 23.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofill_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshift_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [243, 243, 243, 255] mean [139.06, 140.17, 153.73, 240.86], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.state_sun_turned` | PASS | Sun moved; 80.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.state_camera_forward` | PASS | Camera moved; 86.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshift_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [255, 255, 255, 255] mean [137.86, 140.22, 158.1, 241.59], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.state_sun_turned` | PASS | Sun moved; 77.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshift_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [231, 218, 144, 255] mean [134.98, 126.91, 121.83, 205.12], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.state_sun_turned` | PASS | Sun moved; 64.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.state_camera_forward` | PASS | Camera moved; 14.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [231, 218, 144, 255] mean [124.86, 130.43, 120.85, 197.02], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.state_sun_turned` | PASS | Sun moved; 63.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.state_camera_forward` | PASS | Camera moved; 14.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshiftonly_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofilloff_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [231, 218, 144, 255] mean [127.47, 126.73, 115.64, 192.66], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.state_camera_forward` | PASS | Camera moved; 16.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilloff_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [231, 218, 144, 255] mean [127.47, 126.73, 115.64, 192.66], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.state_sun_turned` | PASS | Sun moved; 54.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.state_camera_forward` | PASS | Camera moved; 16.3% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilloff_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [243, 243, 243, 255] mean [135.83, 138.34, 156.26, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilltransparent_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [56, 63, 75, 0] max [243, 243, 243, 255] mean [135.83, 138.34, 156.26, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofilltransparent_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthosky_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthosky_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthosky_forward.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [145, 185, 215, 0] max [145, 185, 215, 0] mean [145, 185, 215, 0], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight… |
| `runtime.fuzion.lit_s2r_orthosky_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthosky_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthosky_forward.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthosky_forward.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthosky_forward.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthosky_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthosky_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthosky_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthosky_deferred.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [145, 185, 215, 0] max [145, 185, 215, 0] mean [145, 185, 215, 0], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight… |
| `runtime.fuzion.lit_s2r_orthosky_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthosky_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthosky_deferred.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthosky_deferred.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthosky_deferred.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthosky_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoenv_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenv_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenv_forward.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [193, 207, 177, 0] max [193, 207, 177, 0] mean [193, 207, 177, 0], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight… |
| `runtime.fuzion.lit_s2r_orthoenv_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoenv_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoenv_forward.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthoenv_forward.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenv_forward.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenv_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoenv_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [193, 207, 177, 0] max [193, 207, 177, 0] mean [193, 207, 177, 0], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight… |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenv_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [0, 0, 0, 0] max [0, 0, 0, 0] mean [0, 0, 0, 0], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPix… |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenvoff_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.frame_captured` | PASS | a uniform frame, as this scene expects (only the World in view of an orthographic camera), and the read-back self-test returned its colour: 512x512, attempt 6, rgba min [0, 0, 0, 255] max [0, 0, 0, 255] mean [0, 0, 0, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 … |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_moved` | PASS | Camera moved; 0.000% of pixels changed: the same image as authored, as expected (the viewing direction is unchanged) |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_turned` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.state_camera_perspective` | PASS | Camera moved; 100.0% of pixels changed |
| `runtime.fuzion.lit_s2r_orthoenvoff_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillpost_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [48, 54, 64, 0] max [239, 239, 243, 255] mean [126.18, 128.57, 146.07, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillpost_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [48, 54, 64, 0] max [255, 255, 255, 255] mean [127.02, 129.28, 147.02, 237.36], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.state_sun_turned` | PASS | Sun moved; 75.6% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.state_camera_forward` | PASS | Camera moved; 82.5% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillpost_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [39, 44, 47, 255] max [255, 255, 239, 255] mean [199.92, 197.52, 191.65, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.state_point_moved` | PASS | Point moved; 89.4% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.state_spot_moved` | PASS | Spot moved; 71.7% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 63.1% of pixels changed |
| `runtime.fuzion.lit_s2r_orthofillshadow_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_info_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_info_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_info_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [185.22, 182.78, 180.45, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_info_forward.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_s2r_info_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_info_forward.state_point_moved` | PASS | Point moved; 66.2% of pixels changed |
| `runtime.fuzion.lit_s2r_info_forward.state_spot_moved` | PASS | Spot moved; 53.7% of pixels changed |
| `runtime.fuzion.lit_s2r_info_forward.state_point2_recoloured` | PASS | Point2 colour/strength set; 49.8% of pixels changed |
| `runtime.fuzion.lit_s2r_info_forward.state_sun_turned` | PASS | Sun moved; 66.4% of pixels changed |
| `runtime.fuzion.lit_s2r_info_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_info_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_info_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_info_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [185.22, 182.78, 180.45, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_info_deferred.probe_states_recorded` | PASS | 5 of 5 states |
| `runtime.fuzion.lit_s2r_info_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_info_deferred.state_point_moved` | PASS | Point moved; 66.2% of pixels changed |
| `runtime.fuzion.lit_s2r_info_deferred.state_spot_moved` | PASS | Spot moved; 53.7% of pixels changed |
| `runtime.fuzion.lit_s2r_info_deferred.state_point2_recoloured` | PASS | Point2 colour/strength set; 49.8% of pixels changed |
| `runtime.fuzion.lit_s2r_info_deferred.state_sun_turned` | PASS | Sun moved; 66.4% of pixels changed |
| `runtime.fuzion.lit_s2r_info_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infospot_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infospot_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infospot_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [149.46, 144.05, 137.9, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infospot_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_infospot_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infospot_forward.state_spot_moved_a` | PASS | Spot moved; 54.8% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_forward.state_spot_turned` | PASS | Spot moved; 18.3% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_forward.state_spot_recoloured` | PASS | Spot colour/strength set; 80.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infospot_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infospot_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infospot_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [149.46, 144.05, 137.9, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infospot_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_infospot_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infospot_deferred.state_spot_moved_a` | PASS | Spot moved; 54.8% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_deferred.state_spot_turned` | PASS | Spot moved; 18.3% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_deferred.state_spot_recoloured` | PASS | Spot colour/strength set; 80.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infospot_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infowindow_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infowindow_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infowindow_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [105.08, 104.86, 105.75, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infowindow_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_infowindow_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infowindow_forward.state_point_moved_a` | PASS | Point moved; 91.0% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_forward.state_point_moved_b` | PASS | Point moved; 71.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_forward.state_point_recoloured` | PASS | Point colour/strength set; 46.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infowindow_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infowindow_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infowindow_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [105.08, 104.86, 105.75, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infowindow_deferred.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_infowindow_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infowindow_deferred.state_point_moved_a` | PASS | Point moved; 91.0% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_deferred.state_point_moved_b` | PASS | Point moved; 71.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_deferred.state_point_recoloured` | PASS | Point colour/strength set; 46.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infowindow_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infodim_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infodim_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infodim_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [249, 243, 241, 255] mean [149.83, 148.91, 150.35, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infodim_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_infodim_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infodim_forward.state_dim_moved` | PASS | DimA moved; 60.7% of pixels changed |
| `runtime.fuzion.lit_s2r_infodim_forward.state_dim_recoloured` | PASS | DimB colour/strength set; 88.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infodim_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infodim_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infodim_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infodim_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [249, 243, 241, 255] mean [149.83, 148.91, 150.35, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infodim_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_infodim_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infodim_deferred.state_dim_moved` | PASS | DimA moved; 60.7% of pixels changed |
| `runtime.fuzion.lit_s2r_infodim_deferred.state_dim_recoloured` | PASS | DimB colour/strength set; 88.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infodim_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infomany_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infomany_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infomany_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [51, 48, 48, 255] max [180, 180, 180, 255] mean [136.76, 136.81, 136.81, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infomany_forward.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_infomany_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infomany_forward.state_ring_moved` | PASS | Ring00 moved; 93.8% of pixels changed |
| `runtime.fuzion.lit_s2r_infomany_forward.state_ring_recoloured` | PASS | Ring15 colour/strength set; 71.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infomany_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infomany_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infomany_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infomany_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [51, 48, 48, 255] max [180, 180, 180, 255] mean [136.76, 136.81, 136.81, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infomany_deferred.probe_states_recorded` | PASS | 3 of 3 states |
| `runtime.fuzion.lit_s2r_infomany_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infomany_deferred.state_ring_moved` | PASS | Ring00 moved; 93.8% of pixels changed |
| `runtime.fuzion.lit_s2r_infomany_deferred.state_ring_recoloured` | PASS | Ring15 colour/strength set; 71.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infomany_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infogroups_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infogroups_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infogroups_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [231, 231, 231, 255] mean [173.61, 173.57, 173.92, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infogroups_forward.probe_states_recorded` | PASS | 8 of 8 states |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_point_moved` | PASS | GrpPoint moved; 11.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_sun_turned` | PASS | Sun moved; 11.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_solo_sun` | PASS | Sun colour/strength set; 8.9% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_solo_grppoint` | PASS | GrpPoint colour/strength set; 2.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_solo_grppoint2` | PASS | GrpPoint2 colour/strength set; 20.9% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_solo_grpspot` | PASS | GrpSpot colour/strength set; 13.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_forward.state_solo_grplost` | PASS | GrpLost colour/strength set; 0.000% of pixels changed: the same image as authored, as expected (GrpLost shares no light group with any Shader Info node, so Goo leaves it out of every output; its uniforms still change (uploaded_light_uniforms)) |
| `runtime.fuzion.lit_s2r_infogroups_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infogroups_deferred.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infogroups_deferred.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infogroups_deferred.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [231, 231, 231, 255] mean [173.61, 173.57, 173.92, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infogroups_deferred.probe_states_recorded` | PASS | 8 of 8 states |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_point_moved` | PASS | GrpPoint moved; 11.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_sun_turned` | PASS | Sun moved; 11.4% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_sun` | PASS | Sun colour/strength set; 8.9% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_grppoint` | PASS | GrpPoint colour/strength set; 2.2% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_grppoint2` | PASS | GrpPoint2 colour/strength set; 20.9% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_grpspot` | PASS | GrpSpot colour/strength set; 13.6% of pixels changed |
| `runtime.fuzion.lit_s2r_infogroups_deferred.state_solo_grplost` | PASS | GrpLost colour/strength set; 0.000% of pixels changed: the same image as authored, as expected (GrpLost shares no light group with any Shader Info node, so Goo leaves it out of every output; its uniforms still change (uploaded_light_uniforms)) |
| `runtime.fuzion.lit_s2r_infogroups_deferred.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_inforig_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_inforig_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_inforig_forward.frame_captured` | PASS | 640x360, attempt 1, rgba min [56, 63, 75, 0] max [237, 218, 196, 255] mean [141.83, 140.7, 142.33, 206.53], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2560 bytes per 640-pixel row (tight: 2560), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_inforig_forward.probe_states_recorded` | PASS | 4 of 4 states |
| `runtime.fuzion.lit_s2r_inforig_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_inforig_forward.state_pose_held` | PASS | bone Arm held at 1.2000 rad = exported frame 9; 3.6% of pixels changed |
| `runtime.fuzion.lit_s2r_inforig_forward.state_pose_held_point_moved` | PASS | Point moved; bone Arm held at 1.2000 rad = exported frame 9; 66.2% of pixels changed |
| `runtime.fuzion.lit_s2r_inforig_forward.state_pose_held_sun_turned` | PASS | Sun moved; bone Arm held at 1.2000 rad = exported frame 9; 77.2% of pixels changed |
| `runtime.fuzion.lit_s2r_inforig_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.fuzion.lit_s2r_infoenv_forward.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.lit_s2r_infoenv_forward.no_script_exceptions` | PASS |  |
| `runtime.fuzion.lit_s2r_infoenv_forward.frame_captured` | PASS | 512x512, attempt 1, rgba min [0, 0, 0, 255] max [255, 255, 255, 255] mean [196.81, 193.94, 192.42, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 2048 bytes per 512-pixel row (tight: 2048), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.lit_s2r_infoenv_forward.probe_states_recorded` | PASS | 2 of 2 states |
| `runtime.fuzion.lit_s2r_infoenv_forward.state_authored` | PASS | captured |
| `runtime.fuzion.lit_s2r_infoenv_forward.state_point_moved` | PASS | Point moved; 50.0% of pixels changed |
| `runtime.fuzion.lit_s2r_infoenv_forward.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_forward_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_forward_info.frame_times_measured_vsync_off` | PASS | 8349 frames over 8.001 s at 1920x1080: mean 0.958 ms, p50 0.898, p95 1.543, p99 2.029, max 8.632 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.2 MB of Krom's GPU memory; 3D engine 19.19% busy); also working for Krom: Intel(R) Graphics (3D engine 81.34%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 90.0% of one core |
| `runtime.fuzion.perf_info_1_forward_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_forward_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_forward_s2r.frame_times_measured_vsync_off` | PASS | 8321 frames over 8.001 s at 1920x1080: mean 0.962 ms, p50 0.904, p95 1.531, p99 1.964, max 8.193 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.3 MB of Krom's GPU memory; 3D engine 21.77% busy); also working for Krom: Intel(R) Graphics (3D engine 81.46%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 87.3% of one core |
| `runtime.fuzion.perf_info_1_forward_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_deferred_info.frame_times_measured_vsync_off` | PASS | 7252 frames over 8 s at 1920x1080: mean 1.103 ms, p50 1.038, p95 1.752, p99 2.260, max 8.178 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.1 MB of Krom's GPU memory; 3D engine 64.34% busy); also working for Krom: Intel(R) Graphics (3D engine 67.2%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 81.9% of one core |
| `runtime.fuzion.perf_info_1_deferred_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_deferred_s2r.frame_times_measured_vsync_off` | PASS | 7135 frames over 8.001 s at 1920x1080: mean 1.121 ms, p50 1.060, p95 1.771, p99 2.289, max 8.462 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.2 MB of Krom's GPU memory; 3D engine 64.95% busy); also working for Krom: Intel(R) Graphics (3D engine 65.0%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 82.1% of one core |
| `runtime.fuzion.perf_info_1_deferred_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [134.37, 126.58, 143.6, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_forward_info.frame_times_measured_vsync_off` | PASS | 2551 frames over 8.002 s at 1920x1080: mean 3.137 ms, p50 3.099, p95 3.428, p99 3.667, max 8.131 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.5 MB of Krom's GPU memory; 3D engine 10.27% busy); also working for Krom: Intel(R) Graphics (3D engine 40.39%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 111.2% of one core |
| `runtime.fuzion.perf_info_4_forward_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [101.3, 91.21, 121.75, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_forward_s2r.frame_times_measured_vsync_off` | PASS | 2445 frames over 8.001 s at 1920x1080: mean 3.273 ms, p50 3.228, p95 3.567, p99 3.758, max 8.301 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.6 MB of Krom's GPU memory; 3D engine 11.5% busy); also working for Krom: Intel(R) Graphics (3D engine 40.4%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 110.1% of one core |
| `runtime.fuzion.perf_info_4_forward_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [134.37, 126.22, 143.6, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_deferred_info.frame_times_measured_vsync_off` | PASS | 2389 frames over 8.002 s at 1920x1080: mean 3.349 ms, p50 3.317, p95 3.651, p99 3.930, max 7.679 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.4 MB of Krom's GPU memory; 3D engine 25.14% busy); also working for Krom: Intel(R) Graphics (3D engine 39.63%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 104.8% of one core |
| `runtime.fuzion.perf_info_4_deferred_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [101.3, 91.14, 121.75, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_deferred_s2r.frame_times_measured_vsync_off` | PASS | 2402 frames over 8.002 s at 1920x1080: mean 3.331 ms, p50 3.294, p95 3.655, p99 3.895, max 8.158 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.8 MB of Krom's GPU memory; 3D engine 26.75% busy); also working for Krom: Intel(R) Graphics (3D engine 38.95%, 21.9 MB); nvidia-smi lists Krom; Krom CPU 107.4% of one core |
| `runtime.fuzion.perf_info_4_deferred_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_info.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [197.7, 194.31, 185.46, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_forward_info.frame_times_measured_vsync_off` | PASS | 596 frames over 8.013 s at 1920x1080: mean 13.445 ms, p50 13.407, p95 14.161, p99 14.959, max 17.246 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.6 MB of Krom's GPU memory; 3D engine 7.71% busy); also working for Krom: Intel(R) Graphics (3D engine 9.88%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 102.5% of one core |
| `runtime.fuzion.perf_info_16_forward_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_s2r.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [182.36, 177.91, 175.32, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_forward_s2r.frame_times_measured_vsync_off` | PASS | 589 frames over 8.002 s at 1920x1080: mean 13.586 ms, p50 13.570, p95 14.288, p99 14.837, max 17.840 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.6 MB of Krom's GPU memory; 3D engine 8.87% busy); also working for Krom: Intel(R) Graphics (3D engine 9.79%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 103.2% of one core |
| `runtime.fuzion.perf_info_16_forward_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_info.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_info.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_info.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_info.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_info.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_info.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_info.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [197.7, 193.4, 185.46, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_deferred_info.frame_times_measured_vsync_off` | PASS | 591 frames over 8.009 s at 1920x1080: mean 13.551 ms, p50 13.530, p95 14.160, p99 14.614, max 18.044 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 12.12% busy); also working for Krom: Intel(R) Graphics (3D engine 9.53%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 97.5% of one core |
| `runtime.fuzion.perf_info_16_deferred_info.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_s2r.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_s2r.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_s2r.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_s2r.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_s2r.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_s2r.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_s2r.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [182.36, 177.13, 175.32, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_deferred_s2r.frame_times_measured_vsync_off` | PASS | 586 frames over 8.008 s at 1920x1080: mean 13.665 ms, p50 13.669, p95 14.239, p99 14.435, max 17.256 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 12.06% busy); also working for Krom: Intel(R) Graphics (3D engine 9.6%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 102.4% of one core |
| `runtime.fuzion.perf_info_16_deferred_s2r.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_forward_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_forward_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_forward_groups.frame_times_measured_vsync_off` | PASS | 8312 frames over 8 s at 1920x1080: mean 0.962 ms, p50 0.907, p95 1.535, p99 2.049, max 8.095 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.1 MB of Krom's GPU memory; 3D engine 19.35% busy); also working for Krom: Intel(R) Graphics (3D engine 81.49%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 92.9% of one core |
| `runtime.fuzion.perf_info_1_forward_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_1_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_1_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_1_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_1_deferred_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_1_deferred_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [96, 84, 119, 255] mean [93.24, 82.59, 116.43, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_1_deferred_groups.frame_times_measured_vsync_off` | PASS | 7241 frames over 8 s at 1920x1080: mean 1.105 ms, p50 1.042, p95 1.776, p99 2.273, max 8.312 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.1 MB of Krom's GPU memory; 3D engine 63.96% busy); also working for Krom: Intel(R) Graphics (3D engine 65.28%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 79.9% of one core |
| `runtime.fuzion.perf_info_1_deferred_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_forward_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_forward_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [134.37, 126.58, 143.6, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_forward_groups.frame_times_measured_vsync_off` | PASS | 2463 frames over 8.003 s at 1920x1080: mean 3.249 ms, p50 3.206, p95 3.563, p99 3.774, max 7.442 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.5 MB of Krom's GPU memory; 3D engine 10.23% busy); also working for Krom: Intel(R) Graphics (3D engine 39.89%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 109.7% of one core |
| `runtime.fuzion.perf_info_4_forward_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_4_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_4_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_4_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_4_deferred_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_4_deferred_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [134.37, 126.22, 143.6, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_4_deferred_groups.frame_times_measured_vsync_off` | PASS | 2403 frames over 8.001 s at 1920x1080: mean 3.330 ms, p50 3.289, p95 3.647, p99 3.873, max 7.990 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.6 MB of Krom's GPU memory; 3D engine 25.64% busy); also working for Krom: Intel(R) Graphics (3D engine 39.49%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 114.9% of one core |
| `runtime.fuzion.perf_info_4_deferred_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_forward_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_forward_groups.the_render_path_draws_draw_calls_issued` | PASS | 28658 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_forward_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_forward_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_forward_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 207, 195, 255] mean [197.7, 194.31, 185.46, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_forward_groups.frame_times_measured_vsync_off` | PASS | 587 frames over 8.002 s at 1920x1080: mean 13.632 ms, p50 13.633, p95 14.339, p99 14.581, max 15.319 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.5 MB of Krom's GPU memory; 3D engine 10.58% busy); also working for Krom: Intel(R) Graphics (3D engine 9.64%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 101.0% of one core |
| `runtime.fuzion.perf_info_16_forward_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_groups.khamake_compile_krom` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.game_started_probe_active` | PASS | 617 frames |
| `headless.fuzion.perf_info_16_deferred_groups.no_script_exceptions` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.every_file_the_game_requested_exists` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.fuzion.perf_info_16_deferred_groups.the_render_path_draws_draw_calls_issued` | PASS | 31150 indexed draws in 617 frames |
| `headless.fuzion.perf_info_16_deferred_groups.frame_times_measured_vsync_off` | PASS | 480 frames over 8 s at 1920x1080: mean 16.667 ms, p50 16.667, p95 16.667, p99 16.667, max 16.667 ms; GPU: headless run (simulated 1/60 s frames) |
| `runtime.fuzion.perf_info_16_deferred_groups.krom_run_game_started_probe_active` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_groups.no_script_exceptions` | PASS |  |
| `runtime.fuzion.perf_info_16_deferred_groups.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [51, 61, 77, 0] max [211, 206, 195, 255] mean [197.7, 193.4, 185.46, 239.38], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.fuzion.perf_info_16_deferred_groups.frame_times_measured_vsync_off` | PASS | 584 frames over 8.013 s at 1920x1080: mean 13.721 ms, p50 13.720, p95 14.332, p99 14.757, max 15.146 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 12.48% busy); also working for Krom: Intel(R) Graphics (3D engine 9.73%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 104.0% of one core |
| `runtime.fuzion.perf_info_16_deferred_groups.krom_quit_by_itself_exit_code_0` | PASS |  |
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
| `runtime.stock.gameplay_forward.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baselin… |
| `runtime.stock.gameplay_forward.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom-cwd\stderr.txt / C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\krom.log) |
| `runtime.stock.gameplay_forward.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_f… |
| `runtime.stock.gameplay_forward.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-… |
| `runtime.stock.gameplay_forward.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_f… |
| `runtime.stock.gameplay_forward.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\ga… |
| `runtime.stock.gameplay_forward.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gamep… |
| `runtime.stock.gameplay_forward.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\… |
| `runtime.stock.gameplay_forward.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_forward\project\build_fuzion_baselin… |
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
| `runtime.stock.gameplay_deferred.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_baseli… |
| `runtime.stock.gameplay_deferred.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom-cwd\stderr.txt / C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\krom.lo… |
| `runtime.stock.gameplay_deferred.logic_nodes_on_init` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE logic:init" line; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_d… |
| `runtime.stock.gameplay_deferred.mouse_logic_node` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no "FUZION_PROBE input:mouse" line (the left-mouse logic node did not print); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-… |
| `runtime.stock.gameplay_deferred.character_movement` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.traits_keyboard` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.object_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.skeletal_animation` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.logic_keyboard_spawn` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.physics_fall` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.logic_gamepad_impulse` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; not reached: Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_… |
| `runtime.stock.gameplay_deferred.scene_transition_to_level2` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no Level2 report (probe.json.level2.json); Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\ga… |
| `runtime.stock.gameplay_deferred.world_irradiance_equals_the_exported_sh_coefficients` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; the probe reported no world irradiance; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gamep… |
| `runtime.stock.gameplay_deferred.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project… |
| `runtime.stock.gameplay_deferred.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\gameplay_deferred\project\build_fuzion_baseli… |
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
| `runtime.stock.gameplay_binary.frame_captured` | PASS | 1920x1080, attempt 1, rgba min [80, 116, 116, 255] max [216, 236, 233, 255] mean [209.16, 211.26, 210.52, 255], read-back test {'expected_rgba': [32, 96, 160, 255], 'got': [32, 96, 160, 255]}; Krom copies 7680 bytes per 1920-pixel row (tight: 7680), 128 per 4-pixel row (tight: 16; a 4x4 getPixels() overruns its buffer by 448 bytes: C13) |
| `runtime.stock.gameplay_binary.krom_quit_by_itself_exit_code_0` | PASS |  |
| `runtime.stock.npr_twirl.khamake_compile_krom` | PASS |  |
| `headless.stock.npr_twirl.game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; returncode 0; the headless run stopped (stopped after 1800 frames) after 1800 frames; the probe wrote no progress report; script exception: TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function |
| `headless.stock.npr_twirl.every_file_the_game_requested_exists` | PASS |  |
| `headless.stock.npr_twirl.render_target_pixel_reads_fit_their_buffers_c13` | PASS |  |
| `headless.stock.npr_twirl.the_render_path_draws_draw_calls_issued` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no draw call in 1800 frames: Iron's render path never became ready (a shader or other file it loads did not arrive) |
| `runtime.stock.npr_twirl.krom_run_game_started_probe_active` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debug… |
| `runtime.stock.npr_twirl.no_script_exceptions` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; TypeError: irradianceParsed.irradiance.getFloat32 is not a function (full text: C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom-cwd\stderr.txt / C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\npr_twirl\krom.log) |
| `runtime.stock.npr_twirl.frame_captured` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; no capture written; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_f… |
| `runtime.stock.npr_twirl.krom_quit_by_itself_exit_code_0` | XFAIL | known stock defect C10 (JSON scene data; fixed by sdk/patches/0004): TypeError: irradianceParsed.irradiance.getFloat32 is not a function; Krom was stopped 10 s after a script exception after 11.3 s; the probe wrote no progress report; last log line: C:\Fuzion\TestResults\stock-sdk/Krom/Krom.exe C:\Fuzion\TestResults-si-2b-r2\goo-4.4.3-Goo-Engine\stock\npr_twirl\project\build_fuzion_baseline\debug… |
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
| `runtime.stock.perf_lights_1.frame_times_measured_vsync_off` | PASS | 6285 frames over 8.001 s at 1920x1080: mean 1.273 ms, p50 1.202, p95 2.112, p99 2.686, max 8.285 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 65.89% busy); also working for Krom: Intel(R) Graphics (3D engine 60.56%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 79.3% of one core |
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
| `runtime.stock.perf_lights_4.frame_times_measured_vsync_off` | PASS | 2329 frames over 8 s at 1920x1080: mean 3.435 ms, p50 3.386, p95 3.832, p99 4.116, max 7.941 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.3 MB of Krom's GPU memory; 3D engine 26.77% busy); also working for Krom: Intel(R) Graphics (3D engine 37.49%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 112.4% of one core |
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
| `runtime.stock.perf_lights_16.frame_times_measured_vsync_off` | PASS | 2224 frames over 8.001 s at 1920x1080: mean 3.598 ms, p50 3.548, p95 3.977, p99 4.241, max 8.667 ms; GPU: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 28.11% busy); also working for Krom: Intel(R) Graphics (3D engine 36.52%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 118.0% of one core |
| `runtime.stock.perf_lights_16.krom_quit_by_itself_exit_code_0` | PASS |  |
| `perf.gameplay_forward` | INFO | fuzion: 161 frames, mean 16.84 ms, p95 21.12 ms, max 49.43 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_deferred` | INFO | fuzion: 162 frames, mean 16.75 ms, p95 19.84 ms, max 40.62 ms (1920x1080) - vsync-limited, informational |
| `perf.gameplay_binary` | INFO | fuzion: 161 frames, mean 16.83 ms, p95 21.34 ms, max 52.07 ms (1920x1080); stock: 161 frames, mean 16.86 ms, p95 19.68 ms, max 56.45 ms (1920x1080) - vsync-limited, informational |
| `perf.npr_twirl` | INFO | fuzion: 211 frames, mean 16.65 ms, p95 18.60 ms, max 20.17 ms (512x512) - vsync-limited, informational |
| `perf.lit_transfer` | INFO | fuzion: 211 frames, mean 16.65 ms, p95 18.70 ms, max 21.01 ms (512x512); stock: 211 frames, mean 16.64 ms, p95 19.86 ms, max 21.69 ms (512x512) - vsync-limited, informational |
| `perf.lit_states` | INFO | fuzion: 55 frames, mean 16.58 ms, p95 18.67 ms, max 21.64 ms (640x360); stock: 55 frames, mean 16.64 ms, p95 19.58 ms, max 19.80 ms (640x360) - vsync-limited, informational |
| `perf.lit_s2r_sun_forward` | INFO | fuzion: 52 frames, mean 17.25 ms, p95 20.54 ms, max 43.83 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_sun_deferred` | INFO | fuzion: 50 frames, mean 17.29 ms, p95 21.79 ms, max 46.38 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_point_forward` | INFO | fuzion: 52 frames, mean 16.94 ms, p95 20.51 ms, max 28.22 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_point_deferred` | INFO | fuzion: 50 frames, mean 16.60 ms, p95 18.99 ms, max 20.77 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_spot_forward` | INFO | fuzion: 52 frames, mean 16.59 ms, p95 19.72 ms, max 22.81 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_spot_deferred` | INFO | fuzion: 50 frames, mean 16.60 ms, p95 19.50 ms, max 20.43 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_lights_forward` | INFO | fuzion: 52 frames, mean 17.59 ms, p95 19.89 ms, max 59.89 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_lights_deferred` | INFO | fuzion: 50 frames, mean 16.95 ms, p95 20.05 ms, max 26.51 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadows_forward` | INFO | fuzion: 52 frames, mean 16.62 ms, p95 20.23 ms, max 24.01 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_atlas_deferred` | INFO | fuzion: 50 frames, mean 16.90 ms, p95 21.93 ms, max 25.98 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadowspot_forward` | INFO | fuzion: 52 frames, mean 16.63 ms, p95 19.44 ms, max 19.69 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_shadowpoint_deferred` | INFO | fuzion: 50 frames, mean 16.62 ms, p95 19.26 ms, max 20.72 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_rig_forward` | INFO | fuzion: 51 frames, mean 16.66 ms, p95 19.02 ms, max 19.27 ms (640x360) - vsync-limited, informational |
| `perf.lit_s2r_mix_forward` | INFO | fuzion: 52 frames, mean 16.91 ms, p95 22.90 ms, max 26.51 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_mix_deferred` | INFO | fuzion: 50 frames, mean 16.96 ms, p95 21.32 ms, max 26.99 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_principled_forward` | INFO | fuzion: 52 frames, mean 16.62 ms, p95 19.06 ms, max 21.72 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_many_forward` | INFO | fuzion: 47 frames, mean 18.41 ms, p95 36.74 ms, max 47.22 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_many_deferred` | INFO | fuzion: 45 frames, mean 19.43 ms, p95 36.73 ms, max 65.70 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_cull_forward` | INFO | fuzion: 47 frames, mean 16.95 ms, p95 22.38 ms, max 28.66 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_cull_deferred` | INFO | fuzion: 46 frames, mean 16.57 ms, p95 19.12 ms, max 19.60 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoclip_forward` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 19.19 ms, max 19.49 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoclip_deferred` | INFO | fuzion: 46 frames, mean 16.58 ms, p95 20.04 ms, max 24.20 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshift_forward` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 18.85 ms, max 19.76 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshift_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.80 ms, max 22.07 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshiftonly_forward` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.78 ms, max 20.84 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshiftonly_deferred` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 19.28 ms, max 22.12 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthooff_forward` | INFO | fuzion: 46 frames, mean 16.57 ms, p95 19.58 ms, max 21.10 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthooff_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 18.87 ms, max 19.29 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadow_forward` | INFO | fuzion: 52 frames, mean 16.95 ms, p95 19.90 ms, max 26.95 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadow_deferred` | INFO | fuzion: 50 frames, mean 17.31 ms, p95 24.57 ms, max 27.50 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadowoff_forward` | INFO | fuzion: 52 frames, mean 16.96 ms, p95 20.03 ms, max 28.75 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoshadowoff_deferred` | INFO | fuzion: 50 frames, mean 17.28 ms, p95 24.77 ms, max 30.29 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworld_forward` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 19.13 ms, max 23.44 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworld_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.34 ms, max 24.98 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldshift_forward` | INFO | fuzion: 46 frames, mean 16.61 ms, p95 19.09 ms, max 23.55 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldshift_deferred` | INFO | fuzion: 46 frames, mean 17.70 ms, p95 22.62 ms, max 47.98 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldshiftonly_forward` | INFO | fuzion: 46 frames, mean 17.31 ms, p95 22.70 ms, max 34.28 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldshiftonly_deferred` | INFO | fuzion: 46 frames, mean 16.59 ms, p95 19.41 ms, max 21.38 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldoff_forward` | INFO | fuzion: 45 frames, mean 16.56 ms, p95 19.42 ms, max 20.98 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoworldoff_deferred` | INFO | fuzion: 46 frames, mean 16.61 ms, p95 18.65 ms, max 18.92 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_toon_forward` | INFO | fuzion: 52 frames, mean 16.62 ms, p95 19.16 ms, max 23.45 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_toon_deferred` | INFO | fuzion: 50 frames, mean 16.97 ms, p95 20.86 ms, max 26.14 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofill_forward` | INFO | fuzion: 56 frames, mean 16.57 ms, p95 18.78 ms, max 20.12 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofill_deferred` | INFO | fuzion: 55 frames, mean 16.90 ms, p95 21.09 ms, max 27.58 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshift_forward` | INFO | fuzion: 46 frames, mean 16.20 ms, p95 19.56 ms, max 20.89 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshift_deferred` | INFO | fuzion: 45 frames, mean 16.92 ms, p95 20.10 ms, max 26.40 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshiftonly_forward` | INFO | fuzion: 45 frames, mean 16.59 ms, p95 19.86 ms, max 21.77 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshiftonly_deferred` | INFO | fuzion: 45 frames, mean 16.63 ms, p95 19.22 ms, max 20.72 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofilloff_forward` | INFO | fuzion: 45 frames, mean 16.64 ms, p95 22.86 ms, max 23.20 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofilloff_deferred` | INFO | fuzion: 46 frames, mean 16.70 ms, p95 19.45 ms, max 22.09 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofilltransparent_forward` | INFO | fuzion: 46 frames, mean 16.61 ms, p95 18.36 ms, max 20.03 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofilltransparent_deferred` | INFO | fuzion: 45 frames, mean 16.91 ms, p95 21.14 ms, max 25.55 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthosky_forward` | INFO | fuzion: 126 frames, mean 16.64 ms, p95 19.06 ms, max 21.28 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthosky_deferred` | INFO | fuzion: 126 frames, mean 16.65 ms, p95 19.15 ms, max 19.76 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoenv_forward` | INFO | fuzion: 126 frames, mean 16.65 ms, p95 18.90 ms, max 20.17 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoenv_deferred` | INFO | fuzion: 126 frames, mean 16.65 ms, p95 19.17 ms, max 19.96 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoenvoff_forward` | INFO | fuzion: 126 frames, mean 16.63 ms, p95 19.41 ms, max 19.86 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthoenvoff_deferred` | INFO | fuzion: 126 frames, mean 16.63 ms, p95 19.99 ms, max 23.81 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillpost_forward` | INFO | fuzion: 46 frames, mean 16.60 ms, p95 18.39 ms, max 19.14 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillpost_deferred` | INFO | fuzion: 46 frames, mean 16.62 ms, p95 18.76 ms, max 21.10 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshadow_forward` | INFO | fuzion: 52 frames, mean 16.88 ms, p95 19.82 ms, max 35.52 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_orthofillshadow_deferred` | INFO | fuzion: 50 frames, mean 16.96 ms, p95 23.83 ms, max 27.50 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_info_forward` | INFO | fuzion: 57 frames, mean 16.92 ms, p95 21.57 ms, max 35.99 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_info_deferred` | INFO | fuzion: 55 frames, mean 16.98 ms, p95 19.53 ms, max 30.36 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infospot_forward` | INFO | fuzion: 52 frames, mean 16.92 ms, p95 19.34 ms, max 29.08 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infospot_deferred` | INFO | fuzion: 51 frames, mean 16.93 ms, p95 18.88 ms, max 27.05 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infowindow_forward` | INFO | fuzion: 52 frames, mean 16.58 ms, p95 18.98 ms, max 23.74 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infowindow_deferred` | INFO | fuzion: 51 frames, mean 16.57 ms, p95 18.99 ms, max 19.81 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infodim_forward` | INFO | fuzion: 47 frames, mean 17.04 ms, p95 19.65 ms, max 32.09 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infodim_deferred` | INFO | fuzion: 46 frames, mean 16.58 ms, p95 19.17 ms, max 24.44 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infomany_forward` | INFO | fuzion: 47 frames, mean 18.47 ms, p95 37.76 ms, max 51.04 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infomany_deferred` | INFO | fuzion: 46 frames, mean 18.74 ms, p95 38.68 ms, max 44.21 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infogroups_forward` | INFO | fuzion: 72 frames, mean 17.16 ms, p95 24.66 ms, max 38.26 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_infogroups_deferred` | INFO | fuzion: 71 frames, mean 16.88 ms, p95 21.48 ms, max 33.84 ms (512x512) - vsync-limited, informational |
| `perf.lit_s2r_inforig_forward` | INFO | fuzion: 50 frames, mean 16.62 ms, p95 19.07 ms, max 19.61 ms (640x360) - vsync-limited, informational |
| `perf.lit_s2r_infoenv_forward` | INFO | fuzion: 42 frames, mean 16.60 ms, p95 19.40 ms, max 24.89 ms (512x512) - vsync-limited, informational |
| `perf.perf_lights_1` | INFO | fuzion: mean 1.273 ms, p50 1.203, p95 2.114, p99 2.704, max 8.926 ms over 6285 frames (1920x1080); stock: mean 1.273 ms, p50 1.202, p95 2.112, p99 2.686, max 8.285 ms over 6285 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 156.6 MB of Krom's GPU memory; 3D engine 66.89% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_lights_4` | INFO | fuzion: mean 3.414 ms, p50 3.370, p95 3.745, p99 3.988, max 8.481 ms over 2344 frames (1920x1080); stock: mean 3.435 ms, p50 3.386, p95 3.832, p99 4.116, max 7.941 ms over 2329 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.4 MB of Krom's GPU memory; 3D engine 27.22% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_lights_16` | INFO | fuzion: mean 3.692 ms, p50 3.644, p95 4.109, p99 4.376, max 9.076 ms over 2167 frames (1920x1080); stock: mean 3.598 ms, p50 3.548, p95 3.977, p99 4.241, max 8.667 ms over 2224 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 27.69% busy); also working for Krom: Intel(R) Graphics (3D eng… |
| `perf.perf_cull_off` | INFO | fuzion: mean 1.778 ms, p50 1.639, p95 3.178, p99 3.818, max 8.371 ms over 4500 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 72.31% busy); also working for Krom: Intel(R) Graphics (3D engine 56.24%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 104.9% of one core |
| `perf.perf_cull_on` | INFO | fuzion: mean 1.737 ms, p50 1.599, p95 3.026, p99 4.003, max 7.831 ms over 4606 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.0 MB of Krom's GPU memory; 3D engine 71.74% busy); also working for Krom: Intel(R) Graphics (3D engine 57.18%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 106.8% of one core |
| `perf.perf_cull_stockshadow` | INFO | fuzion: mean 1.629 ms, p50 1.506, p95 2.727, p99 3.583, max 9.040 ms over 4911 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 180.1 MB of Krom's GPU memory; 3D engine 71.43% busy); also working for Krom: Intel(R) Graphics (3D engine 56.73%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 108.5% of one core |
| `perf.perf_world_ortho_plain_forward_off` | INFO | fuzion: mean 1.230 ms, p50 1.115, p95 2.331, p99 3.924, max 8.516 ms over 6506 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 98.9 MB of Krom's GPU memory; 3D engine 13.16% busy); also working for Krom: Intel(R) Graphics (3D engine 78.95%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 56.4% of one core |
| `perf.perf_world_ortho_plain_forward_on` | INFO | fuzion: mean 1.018 ms, p50 0.941, p95 1.675, p99 2.407, max 8.540 ms over 7861 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.0 MB of Krom's GPU memory; 3D engine 18.45% busy); also working for Krom: Intel(R) Graphics (3D engine 82.4%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 70.0% of one core |
| `perf.perf_world_ortho_plain_deferred_off` | INFO | fuzion: mean 1.063 ms, p50 1.001, p95 1.744, p99 2.154, max 8.215 ms over 7526 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 145.8 MB of Krom's GPU memory; 3D engine 62.56% busy); also working for Krom: Intel(R) Graphics (3D engine 70.61%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 79.5% of one core |
| `perf.perf_world_ortho_plain_deferred_on` | INFO | fuzion: mean 1.217 ms, p50 1.091, p95 2.220, p99 3.077, max 7.790 ms over 6577 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 145.8 MB of Krom's GPU memory; 3D engine 50.81% busy); also working for Krom: Intel(R) Graphics (3D engine 78.57%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 66.3% of one core |
| `perf.perf_world_ortho_sky_forward_off` | INFO | fuzion: mean 1.097 ms, p50 1.013, p95 1.965, p99 2.663, max 8.358 ms over 7294 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.2 MB of Krom's GPU memory; 3D engine 25.79% busy); also working for Krom: Intel(R) Graphics (3D engine 80.78%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 65.6% of one core |
| `perf.perf_world_ortho_sky_forward_on` | INFO | fuzion: mean 0.992 ms, p50 0.923, p95 1.528, p99 2.022, max 7.662 ms over 8065 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.2 MB of Krom's GPU memory; 3D engine 35.31% busy); also working for Krom: Intel(R) Graphics (3D engine 81.59%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 69.5% of one core |
| `perf.perf_world_ortho_sky_deferred_off` | INFO | fuzion: mean 1.353 ms, p50 1.206, p95 2.374, p99 3.087, max 151.638 ms over 5913 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.0 MB of Krom's GPU memory; 3D engine 63.37% busy); also working for Krom: Intel(R) Graphics (3D engine 70.7%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 72.7% of one core |
| `perf.perf_world_ortho_sky_deferred_on` | INFO | fuzion: mean 1.499 ms, p50 1.341, p95 2.538, p99 3.117, max 247.812 ms over 5337 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.1 MB of Krom's GPU memory; 3D engine 67.88% busy); also working for Krom: Intel(R) Graphics (3D engine 64.16%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 55.9% of one core |
| `perf.perf_world_persp_sky_forward_off` | INFO | fuzion: mean 1.165 ms, p50 1.070, p95 1.990, p99 2.750, max 34.318 ms over 6865 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.3 MB of Krom's GPU memory; 3D engine 22.62% busy); also working for Krom: Intel(R) Graphics (3D engine 81.56%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 66.6% of one core |
| `perf.perf_world_persp_sky_forward_on` | INFO | fuzion: mean 0.980 ms, p50 0.918, p95 1.536, p99 1.942, max 49.390 ms over 8167 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 99.4 MB of Krom's GPU memory; 3D engine 27.15% busy); also working for Krom: Intel(R) Graphics (3D engine 82.22%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 74.0% of one core |
| `perf.perf_world_persp_sky_deferred_off` | INFO | fuzion: mean 1.433 ms, p50 1.309, p95 2.660, p99 3.225, max 7.244 ms over 5585 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.2 MB of Krom's GPU memory; 3D engine 67.67% busy); also working for Krom: Intel(R) Graphics (3D engine 64.68%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 56.6% of one core |
| `perf.perf_world_persp_sky_deferred_on` | INFO | fuzion: mean 1.402 ms, p50 1.300, p95 2.481, p99 3.017, max 7.960 ms over 5708 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 146.1 MB of Krom's GPU memory; 3D engine 67.5% busy); also working for Krom: Intel(R) Graphics (3D engine 60.58%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 55.3% of one core |
| `perf.perf_info_1_forward_info` | INFO | fuzion: mean 0.958 ms, p50 0.898, p95 1.543, p99 2.029, max 8.632 ms over 8349 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.2 MB of Krom's GPU memory; 3D engine 19.19% busy); also working for Krom: Intel(R) Graphics (3D engine 81.34%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 90.0% of one core |
| `perf.perf_info_1_forward_s2r` | INFO | fuzion: mean 0.962 ms, p50 0.904, p95 1.531, p99 1.964, max 8.193 ms over 8321 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.3 MB of Krom's GPU memory; 3D engine 21.77% busy); also working for Krom: Intel(R) Graphics (3D engine 81.46%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 87.3% of one core |
| `perf.perf_info_1_deferred_info` | INFO | fuzion: mean 1.103 ms, p50 1.038, p95 1.752, p99 2.260, max 8.178 ms over 7252 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.1 MB of Krom's GPU memory; 3D engine 64.34% busy); also working for Krom: Intel(R) Graphics (3D engine 67.2%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 81.9% of one core |
| `perf.perf_info_1_deferred_s2r` | INFO | fuzion: mean 1.121 ms, p50 1.060, p95 1.771, p99 2.289, max 8.462 ms over 7135 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.2 MB of Krom's GPU memory; 3D engine 64.95% busy); also working for Krom: Intel(R) Graphics (3D engine 65.0%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 82.1% of one core |
| `perf.perf_info_4_forward_info` | INFO | fuzion: mean 3.137 ms, p50 3.099, p95 3.428, p99 3.667, max 8.131 ms over 2551 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.5 MB of Krom's GPU memory; 3D engine 10.27% busy); also working for Krom: Intel(R) Graphics (3D engine 40.39%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 111.2% of one core |
| `perf.perf_info_4_forward_s2r` | INFO | fuzion: mean 3.273 ms, p50 3.228, p95 3.567, p99 3.758, max 8.301 ms over 2445 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.6 MB of Krom's GPU memory; 3D engine 11.5% busy); also working for Krom: Intel(R) Graphics (3D engine 40.4%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 110.1% of one core |
| `perf.perf_info_4_deferred_info` | INFO | fuzion: mean 3.349 ms, p50 3.317, p95 3.651, p99 3.930, max 7.679 ms over 2389 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.4 MB of Krom's GPU memory; 3D engine 25.14% busy); also working for Krom: Intel(R) Graphics (3D engine 39.63%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 104.8% of one core |
| `perf.perf_info_4_deferred_s2r` | INFO | fuzion: mean 3.331 ms, p50 3.294, p95 3.655, p99 3.895, max 8.158 ms over 2402 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.8 MB of Krom's GPU memory; 3D engine 26.75% busy); also working for Krom: Intel(R) Graphics (3D engine 38.95%, 21.9 MB); nvidia-smi lists Krom; Krom CPU 107.4% of one core |
| `perf.perf_info_16_forward_info` | INFO | fuzion: mean 13.445 ms, p50 13.407, p95 14.161, p99 14.959, max 17.246 ms over 596 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.6 MB of Krom's GPU memory; 3D engine 7.71% busy); also working for Krom: Intel(R) Graphics (3D engine 9.88%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 102.5% of one core |
| `perf.perf_info_16_forward_s2r` | INFO | fuzion: mean 13.586 ms, p50 13.570, p95 14.288, p99 14.837, max 17.840 ms over 589 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.6 MB of Krom's GPU memory; 3D engine 8.87% busy); also working for Krom: Intel(R) Graphics (3D engine 9.79%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 103.2% of one core |
| `perf.perf_info_16_deferred_info` | INFO | fuzion: mean 13.551 ms, p50 13.530, p95 14.160, p99 14.614, max 18.044 ms over 591 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 12.12% busy); also working for Krom: Intel(R) Graphics (3D engine 9.53%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 97.5% of one core |
| `perf.perf_info_16_deferred_s2r` | INFO | fuzion: mean 13.665 ms, p50 13.669, p95 14.239, p99 14.435, max 17.256 ms over 586 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.3 MB of Krom's GPU memory; 3D engine 12.06% busy); also working for Krom: Intel(R) Graphics (3D engine 9.6%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 102.4% of one core |
| `perf.perf_info_1_forward_groups` | INFO | fuzion: mean 0.962 ms, p50 0.907, p95 1.535, p99 2.049, max 8.095 ms over 8312 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 108.1 MB of Krom's GPU memory; 3D engine 19.35% busy); also working for Krom: Intel(R) Graphics (3D engine 81.49%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 92.9% of one core |
| `perf.perf_info_1_deferred_groups` | INFO | fuzion: mean 1.105 ms, p50 1.042, p95 1.776, p99 2.273, max 8.312 ms over 7241 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 155.1 MB of Krom's GPU memory; 3D engine 63.96% busy); also working for Krom: Intel(R) Graphics (3D engine 65.28%, 22.7 MB); nvidia-smi lists Krom; Krom CPU 79.9% of one core |
| `perf.perf_info_4_forward_groups` | INFO | fuzion: mean 3.249 ms, p50 3.206, p95 3.563, p99 3.774, max 7.442 ms over 2463 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 116.5 MB of Krom's GPU memory; 3D engine 10.23% busy); also working for Krom: Intel(R) Graphics (3D engine 39.89%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 109.7% of one core |
| `perf.perf_info_4_deferred_groups` | INFO | fuzion: mean 3.330 ms, p50 3.289, p95 3.647, p99 3.873, max 7.990 ms over 2403 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 164.6 MB of Krom's GPU memory; 3D engine 25.64% busy); also working for Krom: Intel(R) Graphics (3D engine 39.49%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 114.9% of one core |
| `perf.perf_info_16_forward_groups` | INFO | fuzion: mean 13.632 ms, p50 13.633, p95 14.339, p99 14.581, max 15.319 ms over 587 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 152.5 MB of Krom's GPU memory; 3D engine 10.58% busy); also working for Krom: Intel(R) Graphics (3D engine 9.64%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 101.0% of one core |
| `perf.perf_info_16_deferred_groups` | INFO | fuzion: mean 13.721 ms, p50 13.720, p95 14.332, p99 14.757, max 15.146 ms over 584 frames (1920x1080); VSync off; GPU, sampled while frames were timed: fuzion: NVIDIA GeForce RTX 5070 Laptop GPU (holds 200.4 MB of Krom's GPU memory; 3D engine 12.48% busy); also working for Krom: Intel(R) Graphics (3D engine 9.73%, 21.7 MB); nvidia-smi lists Krom; Krom CPU 104.0% of one core |
| `perf.d15_cost` | INFO | Backface Culling off vs on (camera draws back faces): +0.041 ms mean, +0.041 ms median; two-sided vs stock-culled shadow maps: +0.108 ms mean, +0.093 ms median (frame means 1.778 / 1.737 / 1.629 ms for off / on / stockshadow; GPU: NVIDIA GeForce RTX 5070 Laptop GPU) |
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
| `perf.c20_cost` | INFO | the C20 setting on vs off (World pass in place of the sky dome; perspective: should be noise): ortho plain forward: -0.212 ms mean, -0.174 ms median (1.230 -> 1.018 ms); ortho plain deferred: +0.153 ms mean, +0.090 ms median (1.063 -> 1.217 ms); ortho sky forward: -0.105 ms mean, -0.090 ms median (1.097 -> 0.992 ms); ortho sky deferred: +0.146 ms mean, +0.135 ms median (1.353 -> 1.499 ms); persp … |
| `perf.info_cost` | INFO | Shader Info toon vs Shader to RGB toon (the second light loop): 1 light forward: -0.003 ms mean, -0.006 ms median (0.962 -> 0.958 ms); 1 light deferred: -0.018 ms mean, -0.022 ms median (1.121 -> 1.103 ms); 4 lights forward: -0.136 ms mean, -0.129 ms median (3.273 -> 3.137 ms); 4 lights deferred: +0.018 ms mean, +0.024 ms median (3.331 -> 3.349 ms); 16 lights forward: -0.141 ms mean, -0.163 ms me… |
| `perf.info_groups_cost` | INFO | Shader Info with light groups (fz_shader_info_g, half the lights in a named group without their shadows) vs without: 1 light forward: +0.004 ms mean, +0.009 ms median (0.958 -> 0.962 ms); 1 light deferred: +0.002 ms mean, +0.005 ms median (1.103 -> 1.105 ms); 4 lights forward: +0.112 ms mean, +0.107 ms median (3.137 -> 3.249 ms); 4 lights deferred: -0.020 ms mean, -0.029 ms median (3.349 -> 3.330… |
| `runtime.gpu` | INFO | Krom rendered on NVIDIA GeForce RTX 5070 Laptop GPU in every run where the adapter was identified: NVIDIA GeForce RTX 5070 Laptop GPU: 46 runs (fuzion/lit_s2r_cull_forward, fuzion/lit_s2r_info_forward, fuzion/lit_s2r_infodim_forward, fuzion/lit_s2r_infoenv_forward, fuzion/lit_s2r_infogroups_forward, fuzion/lit_s2r_infospot_forward ...); not identified: 3 runs (stock/gameplay_deferred, stock/gamep… |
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
| `d15.fuzion.perf_cull_off.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_on.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.perf_cull_stockshadow.cull_modes` | PASS | S2R_PerfBall_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfBowl_Mat: lit-node, override None, camera clockwise, shadow map clockwise; S2R_PerfGround_Mat: lit-node, override none, camera clockwise, shadow map none |
| `d15.fuzion.lit_s2r_cull_forward.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `d15.fuzion.lit_s2r_cull_deferred.cull_modes` | PASS | Cull_Stock_Mat: stock, override None, camera clockwise, shadow map clockwise; S2R_BallOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BallOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_BowlOff_Mat: lit-node, override none, camera clockwise, shadow map none; S2R_BowlOn_Mat: lit-node, override None, camera clockwise, shadow map none; S2R_Plane_Mat: … |
| `sdk.iron_source_compiled.fuzion` | PASS | Haxe compiled iron.data.WorldData/Data (Probe) only from C:\Fuzion\FuzionSDK-si-2b\armory\Sources in ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_info_deferred', 'lit_s2r_info_forward', 'lit_s2r_infodim_deferred', 'lit_s2r_infodim_forward', 'lit_s2r_infoenv_forward', 'lit_s2r_infogroups_deferred', … |
| `c10.krom_js_has_fix.fuzion` | PASS | Data.parseJsonSceneRaw compiled into krom.js of ['gameplay_binary', 'gameplay_deferred', 'gameplay_forward', 'lit_s2r_atlas_deferred', 'lit_s2r_cull_deferred', 'lit_s2r_cull_forward', 'lit_s2r_info_deferred', 'lit_s2r_info_forward', 'lit_s2r_infodim_deferred', 'lit_s2r_infodim_forward', 'lit_s2r_infoenv_forward', 'lit_s2r_infogroups_deferred', 'lit_s2r_infogroups_forward', 'lit_s2r_infomany_defer… |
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
| `c10.loader.irradiance.sh26_json_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-si-2b-r2/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_json_truncated_irradiance.json" has 26 values, expected 27 |
| `c10.loader.irradiance.sh_json_non_number` | PASS | Scene data (JSON): "irradiance" holds a non-numeric value (x) |
| `c10.loader.irradiance.sh_json_missing` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-si-2b-r2/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh_json_missing_irradiance.json" has 0 values, expected 27 |
| `c10.loader.irradiance.sh27_armpack` | PASS | 27 coefficients equal the file (float32), padding 0 |
| `c10.loader.irradiance.sh26_armpack_truncated` | PASS | Probe "World": irradiance data "C:/Fuzion/TestResults-si-2b-r2/goo-4.4.3-Goo-Engine/iron_loader/fuzion/fixtures/sh26_armpack_truncated_irradiance.arm" has 26 values, expected 27 |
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
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_plain_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_ortho_sky_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_world_persp_sky_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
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
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshift_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshift_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshiftonly_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldshiftonly_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldoff_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoworldoff_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_forward` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_toon_deferred` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofill_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofill_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshift_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshift_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshiftonly_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshiftonly_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilloff_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilloff_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilltransparent_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofilltransparent_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthosky_forward` | PASS | 16 exported files through Data.getSceneRaw: 48 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthosky_deferred` | PASS | 16 exported files through Data.getSceneRaw: 48 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenv_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenv_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenvoff_forward` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthoenvoff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillpost_forward` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillpost_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshadow_forward` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_orthofillshadow_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_info_forward` | PASS | 22 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_info_deferred` | PASS | 22 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infospot_forward` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infospot_deferred` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infowindow_forward` | PASS | 22 exported files through Data.getSceneRaw: 62 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infowindow_deferred` | PASS | 22 exported files through Data.getSceneRaw: 62 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infodim_forward` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infodim_deferred` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infomany_forward` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infomany_deferred` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infogroups_forward` | PASS | 53 exported files through Data.getSceneRaw: 184 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infogroups_deferred` | PASS | 53 exported files through Data.getSceneRaw: 184 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_inforig_forward` | PASS | 11 exported files through Data.getSceneRaw: 47 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.lit_s2r_infoenv_forward` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_1_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_4_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.fuzion.scenes.perf_info_16_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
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
| `c10.loader.stock.scenes.perf_world_ortho_plain_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_plain_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_ortho_sky_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 70 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_forward_off` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_forward_on` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_deferred_off` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_world_persp_sky_deferred_on` | PASS | 16 exported files through Data.getSceneRaw: 69 typed-array fields hold the file's values, 12 object transforms load |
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
| `c10.loader.stock.scenes.lit_s2r_orthoworldshift_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshift_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshiftonly_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoworldshiftonly_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoworldoff_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthoworldoff_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_toon_forward` | XFAIL | known stock defect C10: 6/12 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+22 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_toon_deferred` | PASS | 12 exported files through Data.getSceneRaw: 38 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofill_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthofill_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshift_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthofillshift_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshiftonly_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthofillshiftonly_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofilloff_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthofilloff_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofilltransparent_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); S2R_World_ |
| `c10.loader.stock.scenes.lit_s2r_orthofilltransparent_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthosky_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_C20_Sk |
| `c10.loader.stock.scenes.lit_s2r_orthosky_deferred` | PASS | 16 exported files through Data.getSceneRaw: 48 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoenv_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); c20_env_ir |
| `c10.loader.stock.scenes.lit_s2r_orthoenv_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthoenvoff_forward` | XFAIL | known stock defect C10: 8/16 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+22 more); c20_env_ir |
| `c10.loader.stock.scenes.lit_s2r_orthoenvoff_deferred` | PASS | 16 exported files through Data.getSceneRaw: 46 typed-array fields hold the file's values, 9 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillpost_forward` | XFAIL | known stock defect C10: 9/18 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .camera_datas[1].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function (+24 more); env_S2R_Wo |
| `c10.loader.stock.scenes.lit_s2r_orthofillpost_deferred` | PASS | 18 exported files through Data.getSceneRaw: 52 typed-array fields hold the file's values, 10 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_orthofillshadow_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+18 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_orthofillshadow_deferred` | PASS | 8 exported files through Data.getSceneRaw: 26 typed-array fields hold the file's values, 7 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_info_forward` | XFAIL | known stock defect C10: 11/22 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+32 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_info_deferred` | PASS | 22 exported files through Data.getSceneRaw: 68 typed-array fields hold the file's values, 14 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infospot_forward` | XFAIL | known stock defect C10: 11/22 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_infospot_deferred` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infowindow_forward` | XFAIL | known stock defect C10: 11/22 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+26 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_infowindow_deferred` | PASS | 22 exported files through Data.getSceneRaw: 62 typed-array fields hold the file's values, 11 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infodim_forward` | XFAIL | known stock defect C10: 11/22 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_infodim_deferred` | PASS | 22 exported files through Data.getSceneRaw: 64 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infomany_forward` | XFAIL | known stock defect C10: 4/8 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+42 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_infomany_deferred` | PASS | 8 exported files through Data.getSceneRaw: 50 typed-array fields hold the file's values, 19 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_infogroups_forward` | XFAIL | known stock defect C10: 30/53 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+72 more); env_S2R_Worl |
| `c10.loader.stock.scenes.lit_s2r_infogroups_deferred` | PASS | 53 exported files through Data.getSceneRaw: 184 typed-array fields hold the file's values, 34 object transforms load |
| `c10.loader.stock.scenes.lit_s2r_inforig_forward` | XFAIL | known stock defect C10: 7/11 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function; .light_datas[0].color: TypeError: a.getFloat32 is not a function (+14 more); env_S2R_World |
| `c10.loader.stock.scenes.lit_s2r_infoenv_forward` | XFAIL | known stock defect C10: 11/22 files fail, e.g. LitS2R.json: .camera_datas[0].clear_color: TypeError: a.getFloat32 is not a function; .camera_datas[0].ortho: TypeError: a.getFloat32 is not a function; .gravity: TypeError: a.getFloat32 is not a function; .groups[0].instance_offset: TypeError: a.getFloat32 is not a function (+28 more); c20_env_irra |
| `c10.loader.stock.scenes.perf_info_1_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_info` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_s2r` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_info` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_s2r` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_1_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 67 typed-array fields hold the file's values, 12 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_4_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 73 typed-array fields hold the file's values, 15 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_forward_groups` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
| `c10.loader.stock.scenes.perf_info_16_deferred_groups` | PASS | 16 exported files through Data.getSceneRaw: 97 typed-array fields hold the file's values, 27 object transforms load |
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
| `parity.s2r.lit_s2r_orthofillshadow_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthofillshadow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthofillshadow_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0709% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthofillshadow_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthofillshadow_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthofillshadow_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8268% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 13.4892% of pixels change by more than dE_OK 2 (least: spot_moved/Spot; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by LWVPSpotArray[2]); 4 states; worst mean dE_OK 0.0141, worst over-threshold 0.0304%, lowest identical pixels 94.7931% (outside the 3 px shadow-edge band); band: worst 0.5905% over dE_OK 10.0 (limit 10.0%), worst mean 0.4731 |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0447, worst over-threshold 0.0304%, lowest identical pixels 79.0705% (outside the 3 px shadow-edge band); band: worst 0.5879% over dE_OK 10.0 (limit 10.0%), worst mean 0.4906 |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0171, worst over-threshold 0.0163%, lowest identical pixels 92.5107% (outside the 3 px shadow-edge band); band: worst 1.0448% over dE_OK 10.0 (limit 10.0%), worst mean 0.5234 |
| `parity.s2r.lit_s2r_orthofillshadow_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0416, worst over-threshold 0.0206%, lowest identical pixels 78.8263% (outside the 3 px shadow-edge band); band: worst 0.4741% over dE_OK 10.0 (limit 10.0%), worst mean 0.4354 |
| `parity.s2r.lit_s2r_info_forward.every_light_visible` | PASS | 4 lights; without any one of them at least 10.009% of pixels change by more than dE_OK 2 (least: spot_moved/Point2; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_info_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[2]; 5 states; worst mean dE_OK 0.0061, worst over-threshold 0.0585%, lowest identical pixels 99.3851% (outside the 3 px shadow-edge band); band: worst 2.5557% over dE_OK 10.0 (limit … |
| `parity.s2r.lit_s2r_info_forward.krom_vs_analytic` | PASS | Krom captures: 5 states; worst mean dE_OK 0.0356, worst over-threshold 0.0591%, lowest identical pixels 86.2945% (outside the 3 px shadow-edge band); band: worst 2.5545% over dE_OK 10.0 (limit 10.0%), worst mean 1.0464 |
| `parity.s2r.lit_s2r_info_forward.goo_renders` | PASS | 5 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_info_forward.goo_vs_analytic` | PASS | Goo Engine renders: 5 states; worst mean dE_OK 0.0086, worst over-threshold 0.0078%, lowest identical pixels 95.9616% (outside the 3 px shadow-edge band); band: worst 1.2597% over dE_OK 10.0 (limit 10.0%), worst mean 0.5436 |
| `parity.s2r.lit_s2r_info_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 5 states; worst mean dE_OK 0.0404, worst over-threshold 0.0557%, lowest identical pixels 83.7947% (outside the 3 px shadow-edge band); band: worst 1.8469% over dE_OK 10.0 (limit 10.0%), worst mean 0.6556 |
| `parity.s2r.lit_s2r_info_deferred.every_light_visible` | PASS | 4 lights; without any one of them at least 10.009% of pixels change by more than dE_OK 2 (least: spot_moved/Point2; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_info_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[2]; 5 states; worst mean dE_OK 0.0061, worst over-threshold 0.0585%, lowest identical pixels 99.3851% (outside the 3 px shadow-edge band); band: worst 2.5557% over dE_OK 10.0 (limit … |
| `parity.s2r.lit_s2r_info_deferred.krom_vs_analytic` | PASS | Krom captures: 5 states; worst mean dE_OK 0.0356, worst over-threshold 0.0591%, lowest identical pixels 86.2939% (outside the 3 px shadow-edge band); band: worst 2.5545% over dE_OK 10.0 (limit 10.0%), worst mean 1.0464 |
| `parity.s2r.lit_s2r_info_deferred.goo_renders` | PASS | 5 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_info_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 5 states; worst mean dE_OK 0.0086, worst over-threshold 0.0078%, lowest identical pixels 95.9616% (outside the 3 px shadow-edge band); band: worst 1.2597% over dE_OK 10.0 (limit 10.0%), worst mean 0.5436 |
| `parity.s2r.lit_s2r_info_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 5 states; worst mean dE_OK 0.0404, worst over-threshold 0.0557%, lowest identical pixels 83.7947% (outside the 3 px shadow-edge band); band: worst 1.8469% over dE_OK 10.0 (limit 10.0%), worst mean 0.6556 |
| `parity.s2r.lit_s2r_infospot_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 44.5087% of pixels change by more than dE_OK 2 (least: spot_moved_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infospot_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0043, worst over-threshold 0.0091%, lowest identical pixels 99.482% (outside the 3 px shadow-edge band); band: worst 1.1577% over dE_OK 10.0 (limit 10.0%), worst mean 0.4544 |
| `parity.s2r.lit_s2r_infospot_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.0109%, lowest identical pixels 92.0547% (outside the 3 px shadow-edge band); band: worst 1.1577% over dE_OK 10.0 (limit 10.0%), worst mean 0.4677 |
| `parity.s2r.lit_s2r_infospot_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infospot_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.011, worst over-threshold 0.0159%, lowest identical pixels 95.1401% (outside the 3 px shadow-edge band); band: worst 1.4464% over dE_OK 10.0 (limit 10.0%), worst mean 0.5092 |
| `parity.s2r.lit_s2r_infospot_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0231, worst over-threshold 0.01%, lowest identical pixels 88.5899% (outside the 3 px shadow-edge band); band: worst 0.945% over dE_OK 10.0 (limit 10.0%), worst mean 0.3267 |
| `parity.s2r.lit_s2r_infospot_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 44.5087% of pixels change by more than dE_OK 2 (least: spot_moved_a/Sun; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infospot_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (confirmed by fzSpotShadowMatrix, fzSunShadowMatrix); 4 states; worst mean dE_OK 0.0043, worst over-threshold 0.0091%, lowest identical pixels 99.4829% (outside the 3 px shadow-edge band); band: worst 1.1577% over dE_OK 10.0 (limit 10.0%), worst mean 0.4544 |
| `parity.s2r.lit_s2r_infospot_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.019, worst over-threshold 0.0109%, lowest identical pixels 92.0547% (outside the 3 px shadow-edge band); band: worst 1.1577% over dE_OK 10.0 (limit 10.0%), worst mean 0.4677 |
| `parity.s2r.lit_s2r_infospot_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infospot_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.011, worst over-threshold 0.0159%, lowest identical pixels 95.1401% (outside the 3 px shadow-edge band); band: worst 1.4464% over dE_OK 10.0 (limit 10.0%), worst mean 0.5092 |
| `parity.s2r.lit_s2r_infospot_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0231, worst over-threshold 0.01%, lowest identical pixels 88.5899% (outside the 3 px shadow-edge band); band: worst 0.945% over dE_OK 10.0 (limit 10.0%), worst mean 0.3267 |
| `parity.s2r.lit_s2r_infowindow_forward.every_light_visible` | PASS | 1 lights; without any one of them at least 88.0035% of pixels change by more than dE_OK 2 (least: point_moved_a/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infowindow_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0053, worst over-threshold 0.0141%, lowest identical pixels 99.4007% |
| `parity.s2r.lit_s2r_infowindow_forward.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0232, worst over-threshold 0.0519%, lowest identical pixels 92.8696% |
| `parity.s2r.lit_s2r_infowindow_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infowindow_forward.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0127, worst over-threshold 0.0172%, lowest identical pixels 95.6413% |
| `parity.s2r.lit_s2r_infowindow_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0252, worst over-threshold 0.0416%, lowest identical pixels 89.642% |
| `parity.s2r.lit_s2r_infowindow_deferred.every_light_visible` | PASS | 1 lights; without any one of them at least 88.0035% of pixels change by more than dE_OK 2 (least: point_moved_a/Point; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infowindow_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 4 states; worst mean dE_OK 0.0053, worst over-threshold 0.0141%, lowest identical pixels 99.4007% |
| `parity.s2r.lit_s2r_infowindow_deferred.krom_vs_analytic` | PASS | Krom captures: 4 states; worst mean dE_OK 0.0232, worst over-threshold 0.0519%, lowest identical pixels 92.8696% |
| `parity.s2r.lit_s2r_infowindow_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infowindow_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 4 states; worst mean dE_OK 0.0127, worst over-threshold 0.0172%, lowest identical pixels 95.6413% |
| `parity.s2r.lit_s2r_infowindow_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 4 states; worst mean dE_OK 0.0252, worst over-threshold 0.0416%, lowest identical pixels 89.642% |
| `parity.s2r.lit_s2r_infodim_forward.every_light_visible` | PASS | 2 lights; without any one of them at least 89.7888% of pixels change by more than dE_OK 2 (least: dim_recoloured/DimA; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infodim_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0048, worst over-threshold 0.0112%, lowest identical pixels 99.5788% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.054 |
| `parity.s2r.lit_s2r_infodim_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0246, worst over-threshold 0.0177%, lowest identical pixels 90.7339% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.0701 |
| `parity.s2r.lit_s2r_infodim_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infodim_forward.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0107, worst over-threshold 0.0116%, lowest identical pixels 95.1575% (outside the 3 px shadow-edge band); band: worst 0.0994% over dE_OK 10.0 (limit 10.0%), worst mean 0.0682 |
| `parity.s2r.lit_s2r_infodim_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0258, worst over-threshold 0.0079%, lowest identical pixels 87.7852% (outside the 3 px shadow-edge band); band: worst 0.0085% over dE_OK 10.0 (limit 10.0%), worst mean 0.0592 |
| `parity.s2r.lit_s2r_infodim_deferred.every_light_visible` | PASS | 2 lights; without any one of them at least 89.7888% of pixels change by more than dE_OK 2 (least: dim_recoloured/DimA; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infodim_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); 3 states; worst mean dE_OK 0.0048, worst over-threshold 0.0112%, lowest identical pixels 99.5792% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.054 |
| `parity.s2r.lit_s2r_infodim_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0246, worst over-threshold 0.0177%, lowest identical pixels 90.7334% (outside the 3 px shadow-edge band); band: worst 0.0867% over dE_OK 10.0 (limit 10.0%), worst mean 0.0702 |
| `parity.s2r.lit_s2r_infodim_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infodim_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0107, worst over-threshold 0.0116%, lowest identical pixels 95.1575% (outside the 3 px shadow-edge band); band: worst 0.0994% over dE_OK 10.0 (limit 10.0%), worst mean 0.0682 |
| `parity.s2r.lit_s2r_infodim_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0258, worst over-threshold 0.0079%, lowest identical pixels 87.7847% (outside the 3 px shadow-edge band); band: worst 0.0085% over dE_OK 10.0 (limit 10.0%), worst mean 0.0592 |
| `parity.s2r.lit_s2r_infomany_forward.every_light_visible` | PASS | 16 lights; without any one of them at least 13.6108% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infomany_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0035, worst over-threshold 0.0122%, lowest identical pixels 99.3122% |
| `parity.s2r.lit_s2r_infomany_forward.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0275, worst over-threshold 0.0122%, lowest identical pixels 87.907% |
| `parity.s2r.lit_s2r_infomany_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infomany_forward.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0056, worst over-threshold 0.0122%, lowest identical pixels 98.053% |
| `parity.s2r.lit_s2r_infomany_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0267, worst over-threshold 0.0%, lowest identical pixels 87.7087% |
| `parity.s2r.lit_s2r_infomany_deferred.every_light_visible` | PASS | 16 lights; without any one of them at least 13.6108% of pixels change by more than dE_OK 2 (least: ring_recoloured/Ring00; must exceed 2.0%), so a light the game leaves out fails the comparisons |
| `parity.s2r.lit_s2r_infomany_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: 3 states; worst mean dE_OK 0.0035, worst over-threshold 0.0122%, lowest identical pixels 99.3126% |
| `parity.s2r.lit_s2r_infomany_deferred.krom_vs_analytic` | PASS | Krom captures: 3 states; worst mean dE_OK 0.0275, worst over-threshold 0.0122%, lowest identical pixels 87.907% |
| `parity.s2r.lit_s2r_infomany_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infomany_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 3 states; worst mean dE_OK 0.0056, worst over-threshold 0.0122%, lowest identical pixels 98.053% |
| `parity.s2r.lit_s2r_infomany_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0267, worst over-threshold 0.0%, lowest identical pixels 87.7087% |
| `parity.s2r.lit_s2r_infogroups_forward.every_light_visible` | PASS | 5 lights; without any one of them at least 6.8535% of pixels change by more than dE_OK 2 (least: solo_sun/GrpLost (if lit anyway); must exceed 2.0%), so a light the game leaves out fails the comparisons; lights the light groups exclude from every node, compared lit anyway: a game that lights with them fails the comparisons |
| `parity.s2r.lit_s2r_infogroups_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[3]; 8 states; worst mean dE_OK 0.6687, worst over-threshold 0.8365%, lowest identical pixels 98.763% (outside the 3 px shadow-edge band); band: worst 7.0992% over dE_OK 10.0 (limit 1… |
| `parity.s2r.lit_s2r_infogroups_forward.krom_vs_analytic` | PASS | Krom captures: 8 states; worst mean dE_OK 0.679, worst over-threshold 0.8365%, lowest identical pixels 95.6826% (outside the 3 px shadow-edge band); band: worst 7.0876% over dE_OK 10.0 (limit 10.0%), worst mean 3.9471 |
| `parity.s2r.lit_s2r_infogroups_forward.goo_renders` | PASS | 8 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infogroups_forward.goo_vs_analytic` | PASS | Goo Engine renders: 8 states; worst mean dE_OK 0.0017, worst over-threshold 0.0007%, lowest identical pixels 99.3882% (outside the 3 px shadow-edge band); band: worst 3.5075% over dE_OK 10.0 (limit 10.0%), worst mean 1.6746 |
| `parity.s2r.lit_s2r_infogroups_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 8 states; worst mean dE_OK 0.6791, worst over-threshold 0.8358%, lowest identical pixels 95.6178% (outside the 3 px shadow-edge band); band: worst 5.7769% over dE_OK 10.0 (limit 10.0%), worst mean 3.0321 |
| `parity.s2r.lit_s2r_infogroups_deferred.every_light_visible` | PASS | 5 lights; without any one of them at least 6.8535% of pixels change by more than dE_OK 2 (least: solo_sun/GrpLost (if lit anyway); must exceed 2.0%), so a light the game leaves out fails the comparisons; lights the light groups exclude from every node, compared lit anyway: a game that lights with them fails the comparisons |
| `parity.s2r.lit_s2r_infogroups_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms from the compiled game: shadow maps for the direct3d bias compiled into the game (no single sun or spot shadow matrix in this scene to confirm it with); not confirmed: LWVPSpotArray[3]; 8 states; worst mean dE_OK 0.6687, worst over-threshold 0.8365%, lowest identical pixels 98.763% (outside the 3 px shadow-edge band); band: worst 7.0992% over dE_OK 10.0 (limit 1… |
| `parity.s2r.lit_s2r_infogroups_deferred.krom_vs_analytic` | PASS | Krom captures: 8 states; worst mean dE_OK 0.679, worst over-threshold 0.8365%, lowest identical pixels 95.6826% (outside the 3 px shadow-edge band); band: worst 7.0876% over dE_OK 10.0 (limit 10.0%), worst mean 3.9471 |
| `parity.s2r.lit_s2r_infogroups_deferred.goo_renders` | PASS | 8 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infogroups_deferred.goo_vs_analytic` | PASS | Goo Engine renders: 8 states; worst mean dE_OK 0.0017, worst over-threshold 0.0007%, lowest identical pixels 99.3882% (outside the 3 px shadow-edge band); band: worst 3.5075% over dE_OK 10.0 (limit 10.0%), worst mean 1.6746 |
| `parity.s2r.lit_s2r_infogroups_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 8 states; worst mean dE_OK 0.6791, worst over-threshold 0.8358%, lowest identical pixels 95.6178% (outside the 3 px shadow-edge band); band: worst 5.7769% over dE_OK 10.0 (limit 10.0%), worst mean 3.0321 |
| `parity.s2r.lit_s2r_inforig_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_inforig_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.0525, worst over-threshold 0.0321%, lowest identical pixels 79.4475% |
| `parity.s2r.lit_s2r_infoenv_forward.goo_renders` | PASS | 2 states rendered by Goo Engine |
| `parity.s2r.lit_s2r_infoenv_forward.krom_vs_goo` | INFO | Krom vs Goo Engine: 2 states; worst mean dE_OK 0.1626, worst over-threshold 3.6537%, lowest identical pixels 88.2858% - Shader Info's Ambient Lighting under an environment-image world: Armory's harmonics, not Goo's probe; measured, not gating (SHADER_INFO_PLAN.md 7) |
| `shaderinfo.lit_s2r_info_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_info_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_info_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_info_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_info_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_info_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infospot_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infospot_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infospot_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infospot_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infospot_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infospot_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infowindow_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infowindow_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infowindow_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infowindow_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infowindow_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infowindow_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infodim_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infodim_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infodim_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infodim_deferred.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infodim_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infodim_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infomany_forward.fuzion_translates` | PASS | 2 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infomany_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infomany_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infomany_deferred.fuzion_translates` | PASS | 2 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infomany_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infomany_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infogroups_forward.fuzion_translates` | PASS | 21 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infogroups_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infogroups_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infogroups_deferred.fuzion_translates` | PASS | 21 shaders with one fz_shader_info or fz_shader_info_g call each; 0 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infogroups_deferred.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infogroups_deferred.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_inforig_forward.fuzion_translates` | PASS | 1 shaders with one fz_shader_info or fz_shader_info_g call each; 1 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_inforig_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_inforig_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.lit_s2r_infoenv_forward.fuzion_translates` | PASS | 7 shaders with one fz_shader_info or fz_shader_info_g call each; 2 without a Shader Info light loop (no Shader Info, or Ambient Lighting alone), none calling or defining it |
| `shaderinfo.lit_s2r_infoenv_forward.stock_rejects` | PASS | stock Armory reports the Shader Info node (SHADERINFO) as not supported |
| `shaderinfo.lit_s2r_infoenv_forward.no_fallback_warnings` | PASS | no D25 warning: Self Shadows and Shadow ID unused, and no light-group fallback (removed in gate 2b, D28) |
| `shaderinfo.info_fallback_forward.d25_fallbacks` | PASS | S2R_InfoSelfShadows_Mat: warned as expected; 1 shaders equal to S2R_InfoSelfShadowsTwin_Mat's; S2R_InfoMatGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoMatGroupsTwin_Mat's; S2R_InfoOwnGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoOwnGroupsTwin_Mat's; S2R_InfoShadowID_Mat: warned as expect… |
| `shaderinfo.info_fallback_deferred.d25_fallbacks` | PASS | S2R_InfoSelfShadows_Mat: warned as expected; 1 shaders equal to S2R_InfoSelfShadowsTwin_Mat's; S2R_InfoMatGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoMatGroupsTwin_Mat's; S2R_InfoOwnGroups_Mat: no fallback warning (light groups implemented, gate 2b, D28); 1 shaders equal to S2R_InfoOwnGroupsTwin_Mat's; S2R_InfoShadowID_Mat: warned as expect… |
| `shaderinfo.lit_s2r_info_forward.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0291% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_info_forward.negative_controls` | PASS | 60 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped, world_strength_ignored) |
| `shaderinfo.lit_s2r_info_deferred.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0291% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_info_deferred.negative_controls` | PASS | 60 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped, world_strength_ignored) |
| `shaderinfo.lit_s2r_infospot_forward.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0581% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infospot_forward.negative_controls` | PASS | 40 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infospot_deferred.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0581% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infospot_deferred.negative_controls` | PASS | 40 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infowindow_forward.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infowindow_forward.negative_controls` | PASS | 32 comparisons against a reference with one of Goo's rules broken, every one rejected (cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infowindow_deferred.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infowindow_deferred.negative_controls` | PASS | 32 comparisons against a reference with one of Goo's rules broken, every one rejected (cone_ignored, shadowed_diffuse, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infodim_forward.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0145% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infodim_forward.negative_controls` | PASS | 36 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, sum_denominator, upper_words_dropped) |
| `shaderinfo.lit_s2r_infodim_deferred.toon_threshold` | PASS | sources ['glsl', 'goo', 'krom']: worst 0.0145% of constant-ramp pixels on the wrong side (limit 0.5%; 2 px silhouettes and inputs within 0.001 of the threshold left out) |
| `shaderinfo.lit_s2r_infodim_deferred.negative_controls` | PASS | 36 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, shadowed_diffuse, sign_bit_dropped, sum_denominator, upper_words_dropped) |
| `shaderinfo.lit_s2r_infomany_forward.negative_controls` | PASS | 18 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infomany_deferred.negative_controls` | PASS | 18 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, sign_bit_dropped, upper_words_dropped) |
| `shaderinfo.lit_s2r_infogroups_forward.negative_controls` | PASS | 160 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, groups_ignored, ignore_default_shadow_ignored, ignore_shadow_ignored, light_set_for_shadows, material_set_for_own, sign_bit_dropped, unshadowed_in_sums, upper_words_dropped) |
| `shaderinfo.lit_s2r_infogroups_deferred.negative_controls` | PASS | 160 comparisons against a reference with one of Goo's rules broken, every one rejected (averaged_half_lambert, cone_ignored, groups_ignored, ignore_default_shadow_ignored, ignore_shadow_ignored, light_set_for_shadows, material_set_for_own, sign_bit_dropped, unshadowed_in_sums, upper_words_dropped) |
| `shaderinfo.negative_controls_cover_every_rule` | PASS | averaged_half_lambert: 46 states; cone_ignored: 48 states; groups_ignored: 16 states; ignore_default_shadow_ignored: 16 states; ignore_shadow_ignored: 16 states; light_set_for_shadows: 16 states; material_set_for_own: 16 states; shadowed_diffuse: 32 states; sign_bit_dropped: 54 states; sum_denominator: 6 states; unshadowed_in_sums: 16 states; upper_words_dropped: 54 states; world_strength_ignored… |
| `infogroups.lit_s2r_infogroups_forward.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.lit_s2r_infogroups_forward.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.lit_s2r_infogroups_forward.generated_sets` | PASS | 21 of 21 nodes call fz_shader_info_g with their canonical light and shadow sets; the export notes name the lights each leaves out |
| `infogroups.lit_s2r_infogroups_forward.properties_unchanged` | PASS | .blend unchanged (468fd3e098ea); names and flags unchanged; stored bits changed (recorded only: Goo Engine resyncs them itself) |
| `infogroups.lit_s2r_infogroups_forward.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.lit_s2r_infogroups_forward.contribution` | PASS | sources ['analytic', 'glsl', 'goo', 'krom']: each solo light changes the Diffuse Shading spheres it reaches (at least 20.0% of pixels), nothing whose node leaves it out and no Cast Shadows surface that takes it without its shadows (at most 1.0%) |
| `infogroups.lit_s2r_infogroups_forward.goo_session_sets` | PASS | Goo Engine's stored bits meet as the canonical sets do for 25 owners and 5 lights; its session numbering of the single-name groups: {'g031': [37], 'g040': [22], 'g080': [75]} |
| `infogroups.lit_s2r_infogroups_deferred.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.lit_s2r_infogroups_deferred.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.lit_s2r_infogroups_deferred.generated_sets` | PASS | 21 of 21 nodes call fz_shader_info_g with their canonical light and shadow sets; the export notes name the lights each leaves out |
| `infogroups.lit_s2r_infogroups_deferred.properties_unchanged` | PASS | .blend unchanged (d5d419252576); names and flags unchanged; stored bits changed (recorded only: Goo Engine resyncs them itself) |
| `infogroups.lit_s2r_infogroups_deferred.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.lit_s2r_infogroups_deferred.contribution` | PASS | sources ['analytic', 'glsl', 'goo', 'krom']: each solo light changes the Diffuse Shading spheres it reaches (at least 20.0% of pixels), nothing whose node leaves it out and no Cast Shadows surface that takes it without its shadows (at most 1.0%) |
| `infogroups.lit_s2r_infogroups_deferred.goo_session_sets` | PASS | Goo Engine's stored bits meet as the canonical sets do for 25 owners and 5 lights; its session numbering of the single-name groups: {'g031': [35], 'g040': [4], 'g080': [10]} |
| `infogroups.info_session_b.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.info_session_b.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.info_session_b.properties_unchanged` | PASS | .blend unchanged (1807273164d3); names and flags unchanged; stored bits changed (recorded only: Goo Engine resyncs them itself) |
| `infogroups.info_session_b.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.info_session_c.reference_sets_match_expected` | PASS | 7 cases, 21 materials: the reference's light and shadow sets equal the expected ones |
| `infogroups.info_session_c.exported_bits` | PASS | 5 lights carry their canonical words (81 names; words used [0, 1, 2, 3]; sign bit of a named group in ['GrpPoint', 'Sun']): {'GrpLost': [0, 0, 0, 0], 'GrpPoint': [-2147483648, 0, 0, 0], 'GrpPoint2': [0, 256, 0, -2147483648], 'GrpSpot': [0, 0, 65536, 0], 'Sun': [2147483647, -257, 65535, -2147483648]} |
| `infogroups.info_session_c.properties_unchanged` | PASS | .blend unchanged (ae91c705e4f8); names and flags unchanged; stored bits changed (recorded only: Goo Engine resyncs them itself) |
| `infogroups.info_session_c.stale_bits_warning` | PASS | stored bits agree with the names; no stale-bits warning |
| `infogroups.sessions.identical_exports` | PASS | ['info_session_b', 'info_session_c'] export every compiled file byte for byte as lit_s2r_infogroups_forward (122 files); env map JPEGs equal but for Blender's per-run comment fields (file name, date, render time; image data byte for byte): info_session_b: {'build_fuzion_baseline/compiled/Assets/envmaps/env_S2R_World.jpg': ['Blender:Date', 'Blender:File']}; info_session_c: {'build_fuzion_baseline/… |
| `infogroups.sessions.numberings_differ` | PASS | 3 different stored numberings among 3 export sessions (bit positions of the single-name groups: {'lit_s2r_infogroups_forward': '{"g031": [31], "g040": [5], "g080": [17]}', 'info_session_b': '{"g031": [23], "g040": [54], "g080": [31]}', 'info_session_c': '{"g031": [5], "g040": [26], "g080": [72]}'}); every session recorded: {'lit_s2r_infogroups_forward': {'stored_numbering': {'g031': [31], 'g040':… |
| `groups.groups_s2r_deferred.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['S2R_GrpsLamp_Mat'] not named |
| `groups.groups_s2r_forward.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['S2R_GrpsLamp_Mat'] not named |
| `groups.identity_groups_deferred.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['Lamp_Mat'] not named |
| `groups.identity_groups_forward.m3_warnings` | PASS | 2 D27 warnings, one per material Goo would light differently, naming excluded lighting and excluded shadows apart; ['Lamp_Mat'] not named |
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
| `c20.lit_s2r_orthoworld_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworld_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworld_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworld_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworld_forward.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c20.lit_s2r_orthoworld_forward.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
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
| `c20.lit_s2r_orthoworld_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoworld_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoworld_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoworld_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoworld_deferred.runtime_flag_headless` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c20.lit_s2r_orthoworld_deferred.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworld_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworld_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoworld_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworld_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthoworldshift_forward.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshift_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoworldshift_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshift_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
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
| `c20.lit_s2r_orthoworldshift_deferred.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshift_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoworldshift_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshift_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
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
| `c20.lit_s2r_orthoworldshiftonly_forward.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshiftonly_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthoworldshiftonly_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthoworldshiftonly_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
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
| `c20.lit_s2r_orthoworldshiftonly_deferred.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldshiftonly_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthoworldshiftonly_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthoworldshiftonly_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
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
| `c20.lit_s2r_orthoworldoff_forward.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldoff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldoff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthoworldoff_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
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
| `c20.lit_s2r_orthoworldoff_deferred.runtime_flag_krom` | PASS | 3 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoworldoff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoworldoff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthoworldoff_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoworldoff_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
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
| `c20.lit_s2r_orthofill_forward.runtime_flag_krom` | PASS | 5 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofill_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofill_forward.runtime_camera_headless` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofill_forward.runtime_camera_krom` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthofill_deferred.runtime_flag_krom` | PASS | 5 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofill_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofill_deferred.runtime_camera_headless` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofill_deferred.runtime_camera_krom` | PASS | 5 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofill_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 5 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthofillshift_forward.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshift_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshift_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshift_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthofillshift_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-3.0, 7.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshift_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, 0.1], D17 on) |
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
| `c20.lit_s2r_orthofillshift_deferred.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshift_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshift_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshift_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthofillshift_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-7.0, 3.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshift_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, -0.1], D17 on) |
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
| `c20.lit_s2r_orthofillshiftonly_forward.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshiftonly_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshiftonly_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshiftonly_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
| `c18.lit_s2r_orthofillshiftonly_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-7.0, 3.0, -4.0, 6.0] |
| `c18.lit_s2r_orthofillshiftonly_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [6.0] in 3 states; expected 6.0 (scale 10.0, shift [-0.2, 0.1], D17 on) |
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
| `c20.lit_s2r_orthofillshiftonly_deferred.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshiftonly_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshiftonly_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshiftonly_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
| `c18.lit_s2r_orthofillshiftonly_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-3.0, 7.0, -6.0, 4.0] |
| `c18.lit_s2r_orthofillshiftonly_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [14.0] in 3 states; expected 14.0 (scale 10.0, shift [0.2, -0.1], D17 on) |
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
| `c20.lit_s2r_orthofilloff_forward.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilloff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilloff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
| `c18.lit_s2r_orthofilloff_forward.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.2, -0.1], D17 off) |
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
| `c20.lit_s2r_orthofilloff_deferred.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilloff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilloff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
| `c18.lit_s2r_orthofilloff_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near -4.0, far 4.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilloff_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [-0.2, 0.1], D17 off) |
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
| `c20.lit_s2r_orthofilltransparent_forward.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilltransparent_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilltransparent_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofilltransparent_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthofilltransparent_deferred.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofilltransparent_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofilltransparent_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofilltransparent_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofilltransparent_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthosky_forward.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthosky_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthosky_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthosky_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthosky_deferred.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthosky_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthosky_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthosky_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthosky_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenv_forward.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenv_forward.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenv_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoenv_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenv_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthoenv_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthoenv_forward.world_pass` | PASS | context World_C20_Env_World_fz_ortho: fragment shader World_C20_Env_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Env_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthoenv_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthoenv_forward.env_fixture` | PASS | project\c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenv_forward.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c20.lit_s2r_orthoenv_forward.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthoenv_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenv_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenv_deferred.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenv_deferred.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenv_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoenv_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenv_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthoenv_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthoenv_deferred.world_pass` | PASS | context World_C20_Env_World_fz_ortho: fragment shader World_C20_Env_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_envmapStrength', '_cameraLook']; vertex shader ['World_C20_Env_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthoenv_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthoenv_deferred.env_fixture` | PASS | project\c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenv_deferred.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c20.lit_s2r_orthoenv_deferred.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthoenv_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenv_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenv_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenv_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenvoff_forward.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenvoff_forward.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenvoff_forward.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.999967038658944, 'fov': 0.6911111854780677} in both exports |
| `c18.lit_s2r_orthoenvoff_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenvoff_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoenvoff_forward.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoenvoff_forward.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoenvoff_forward.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoenvoff_forward.env_fixture` | PASS | project\c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenvoff_forward.runtime_flag_headless` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c20.lit_s2r_orthoenvoff_forward.runtime_flag_krom` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoenvoff_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenvoff_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthoenvoff_deferred.exported_camera` | PASS | authored clip [0.1, 20.0], lens shift [0.0, 0.0], scale 10.0; settings D16 on, D17 off: exported near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; expected 0.1, 20.0, [-5.0, 5.0, -5.0, 5.0]; stock Armory -19.9, 19.9, [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthoenvoff_deferred.stock_export` | PASS | stock Armory exports near -19.9, far 19.9, box [-5.0, 5.0, -5.0, 5.0]: C18 as documented |
| `c18.lit_s2r_orthoenvoff_deferred.perspective_camera_unchanged` | PASS | C18_PerspCamera: {'near_plane': 0.5, 'far_plane': 39.99996566772461, 'fov': 0.6911112070083618} in both exports |
| `c18.lit_s2r_orthoenvoff_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.1 (stock Armory: -19.9); far_plane 20 (stock Armory: 19.9) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthoenvoff_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set False |
| `c20.lit_s2r_orthoenvoff_deferred.camera_flag` | PASS | camera flags none (the setting does not take effect here) |
| `c20.lit_s2r_orthoenvoff_deferred.world_pass` | PASS | no World pass context, vertex shader or define: the world exported as stock Armory exports it |
| `c20.lit_s2r_orthoenvoff_deferred.export_notes` | PASS | the setting off: no C20 note: [] |
| `c20.lit_s2r_orthoenvoff_deferred.env_fixture` | PASS | project\c20_env.hdr (project file): all 32 cells hold the authored linear colours exactly, as Krom (stb_image) decodes them and as Blender read them |
| `c20.lit_s2r_orthoenvoff_deferred.runtime_flag_headless` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c20.lit_s2r_orthoenvoff_deferred.runtime_flag_krom` | PASS | 4 states: the active camera does not carry fz_ortho_world |
| `c18.lit_s2r_orthoenvoff_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthoenvoff_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthoenvoff_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 0.1, far 20.0, box [-5.0, 5.0, -5.0, 5.0]; 1 state(s) switched to perspective as set (['camera_perspective']) |
| `c18.lit_s2r_orthoenvoff_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthofillpost_forward.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillpost_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillpost_forward.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_forward.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillpost_forward.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_forward.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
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
| `c20.lit_s2r_orthofillpost_deferred.runtime_flag_krom` | PASS | 3 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillpost_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillpost_deferred.runtime_camera_headless` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_deferred.get_camera_scale_headless` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillpost_deferred.runtime_camera_krom` | PASS | 3 states: Iron used near 2.0, far 6.0, box [-5.0, 5.0, -5.0, 5.0] |
| `c18.lit_s2r_orthofillpost_deferred.get_camera_scale_krom` | PASS | Get Camera Scale returned [10.0] in 3 states; expected 10.0 (scale 10.0, shift [0.0, 0.0], D17 off) |
| `c18.lit_s2r_orthofillshadow_forward.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshadow_forward.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_forward.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthofillshadow_forward.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillshadow_forward.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshadow_forward.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshadow_forward.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshadow_forward.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshadow_forward.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c20.lit_s2r_orthofillshadow_forward.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshadow_forward.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshadow_forward.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_forward.runtime_camera_krom` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_deferred.settings_registered` | PASS | ['fz_correct_ortho_clip', 'fz_correct_ortho_shift'] are registered project settings, and the Fuzion panel under Armory Project is registered (patch 0014 register_ui) |
| `c18.lit_s2r_orthofillshadow_deferred.exported_camera` | PASS | authored clip [0.5, 6.0], lens shift [0.0, 0.0], scale 2.0; settings D16 on, D17 off: exported near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0]; expected 0.5, 6.0, [-1.0, 1.0, -1.0, 1.0]; stock Armory -5.5, 5.5, [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_deferred.stock_export` | PASS | stock Armory exports near -5.5, far 5.5, box [-1.0, 1.0, -1.0, 1.0]: C18 as documented |
| `c18.lit_s2r_orthofillshadow_deferred.export_notes` | PASS | the correction is logged: ['Fuzion: orthographic camera "Camera.001" exported with near_plane 0.5 (stock Armory: -5.5); far_plane 6 (stock Armory: 5.5) (C18; project settings Correct Orthographic Clipping (C18))'] |
| `c20.lit_s2r_orthofillshadow_deferred.setting_registered` | PASS | 'fz_ortho_world_fill' is a registered project setting, set True |
| `c20.lit_s2r_orthofillshadow_deferred.camera_flag` | PASS | camera flags {'Camera.001': True} (the orthographic scene camera Camera.001) |
| `c20.lit_s2r_orthofillshadow_deferred.world_pass` | PASS | context World_S2R_World_fz_ortho: fragment shader World_S2R_World.frag, full-screen triangle, depth test less_equal, no depth write, no culling, constants ['_cameraLook']; vertex shader ['World_S2R_World_fz_ortho.vert.glsl']; khafile define |
| `c20.lit_s2r_orthofillshadow_deferred.export_notes` | PASS | the World pass is logged: ['Fuzion: orthographic camera "Camera.001" draws the World background with the full-screen pass (C20; project setting Fill the World Background for Orthographic Cameras (C20))'] |
| `c20.lit_s2r_orthofillshadow_deferred.runtime_flag_headless` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c20.lit_s2r_orthofillshadow_deferred.runtime_flag_krom` | PASS | 4 states: the active camera carries fz_ortho_world |
| `c18.lit_s2r_orthofillshadow_deferred.background` | PASS | Armory background 'World' |
| `c18.lit_s2r_orthofillshadow_deferred.runtime_camera_headless` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
| `c18.lit_s2r_orthofillshadow_deferred.runtime_camera_krom` | PASS | 4 states: Iron used near 0.5, far 6.0, box [-1.0, 1.0, -1.0, 1.0] |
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
| `parity.c20.lit_s2r_orthofill_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402, 'camera_pan': 32.5195, 'camera_yaw': 35.3703}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofill_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328, 'camera_pan': 3200, 'camera_yaw': 3277} px per state |
| `parity.c20.lit_s2r_orthofill_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 5 states; worst mean dE_OK 0.0008, worst over-threshold 0.0034%, lowest identical pixels 99.9966%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofill_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofill_forward.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 5 states; worst mean dE_OK 0.0011, worst over-threshold 0.0043%, lowest identical pixels 99.9957%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofill_forward.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofill_forward.background_krom` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofill_forward.goo_renders` | PASS | 5 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofill_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 5 states; worst mean dE_OK 0.1169, worst over-threshold 0.0004%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofill_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofill_forward.background_goo` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofill_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 5 states; worst mean dE_OK 0.1169, worst over-threshold 0.0047%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofill_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402, 'camera_pan': 32.5195, 'camera_yaw': 35.3703}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofill_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328, 'camera_pan': 3200, 'camera_yaw': 3277} px per state |
| `parity.c20.lit_s2r_orthofill_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 5 states; worst mean dE_OK 0.0008, worst over-threshold 0.0034%, lowest identical pixels 99.9966%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofill_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofill_deferred.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 5 states; worst mean dE_OK 0.0011, worst over-threshold 0.0043%, lowest identical pixels 99.9957%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofill_deferred.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofill_deferred.background_krom` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofill_deferred.goo_renders` | PASS | 5 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofill_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 5 states; worst mean dE_OK 0.1169, worst over-threshold 0.0004%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofill_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofill_deferred.background_goo` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofill_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 5 states; worst mean dE_OK 0.1169, worst over-threshold 0.0047%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.7909, 'sun_turned': 29.7909, 'camera_forward': 87.252}, 'other box': {'authored': 25.5306, 'sun_turned': 25.5306, 'camera_forward': 28.001}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshift_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofillshift_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 207242 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshift_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshift_forward.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 9180 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_forward.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshift_forward.background_krom` | PASS | authored: 14536 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 247608 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 14536 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 247608 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshift_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofillshift_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1244, worst over-threshold 0.0%, lowest identical pixels 16.6435%; 9180 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 14536 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshift_forward.background_goo` | PASS | authored: 14536 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 247608 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 14536 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 247608 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshift_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.1244, worst over-threshold 0.0%, lowest identical pixels 16.6435%; 9180 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 31.0509, 'sun_turned': 31.0509, 'camera_forward': 83.7402}, 'other box': {'authored': 28.6522, 'sun_turned': 28.6522, 'camera_forward': 35.0487}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshift_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3200, 'sun_turned': 3200, 'camera_forward': 3200} px per state |
| `parity.c20.lit_s2r_orthofillshift_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 188575 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshift_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshift_deferred.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 9129 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_deferred.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshift_deferred.background_krom` | PASS | authored: 13783 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 248361 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0% world colour (limits 1.0%) \| sun_turned: 13783 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 248361 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshift_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofillshift_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1195, worst over-threshold 0.0%, lowest identical pixels 19.9506%; 9129 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshift_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 13783 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshift_deferred.background_goo` | PASS | authored: 13783 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 248361 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0% world colour (limits 1.0%) \| sun_turned: 13783 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 248361 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshift_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.1195, worst over-threshold 0.0%, lowest identical pixels 19.9506%; 9129 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 31.2695, 'sun_turned': 31.2695, 'camera_forward': 85.7246}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 51282 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 5852 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 51282 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5852 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, … |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.background_krom` | PASS | authored: 51282 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 210862 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world colour (limits 1.0%) \| sun_turned: 51282 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 210862 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world… |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1244, worst over-threshold 0.0%, lowest identical pixels 16.6856%; 9052 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 10660 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.background_goo` | PASS | authored: 10660 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 251484 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0% world colour (limits 1.0%) \| sun_turned: 10660 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 251484 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshiftonly_forward.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 27.8164, 'sun_turned': 27.8164, 'camera_forward': 84.5039}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 27.9689, worst over-threshold 87.5263%, lowest identical pixels 4.2119%; … |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 29.3243, 'sun_turned': 29.3243, 'camera_forward': 85.5156}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 59607 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 5929 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 59607 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, … |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.background_krom` | PASS | authored: 59607 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 202537 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world colour (limits 1.0%) \| sun_turned: 59607 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 202537 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world… |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1196, worst over-threshold 0.0%, lowest identical pixels 19.9101%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18309 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.background_goo` | PASS | authored: 18309 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 243835 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18309 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 243835 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofillshiftonly_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 25.7931, 'sun_turned': 25.7931, 'camera_forward': 84.2461}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 29.217, worst over-threshold 87.3299%, lowest identical pixels 7.24%; 925… |
| `parity.c20.lit_s2r_orthofilloff_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}, 'other box': {'authored': 46.6877, 'sun_turned': 46.6877, 'camera_forward': 52.4513}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilloff_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilloff_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilloff_forward.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 5929 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilloff_forward.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, … |
| `parity.c20.lit_s2r_orthofilloff_forward.background_krom` | PASS | authored: 64082 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 198062 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world colour (limits 1.0%) \| sun_turned: 64082 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 198062 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world… |
| `parity.c20.lit_s2r_orthofilloff_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofilloff_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1196, worst over-threshold 0.0%, lowest identical pixels 19.9101%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilloff_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18309 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilloff_forward.background_goo` | PASS | authored: 18309 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 243835 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18309 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 243835 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilloff_forward.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes and centred box; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 47.8107, 'sun_turned': 47.8107, 'camera_forward': 83.7597}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 29.0373, worst over-threshold 88.9103%, lowest identical … |
| `parity.c20.lit_s2r_orthofilloff_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}, 'other box': {'authored': 45.715, 'sun_turned': 45.715, 'camera_forward': 51.4591}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilloff_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 64082 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilloff_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C18_Roof, dE_OK 26.94; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilloff_deferred.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 5929 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilloff_deferred.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 64082 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted clipped (0 pixels drawn, 5929 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, … |
| `parity.c20.lit_s2r_orthofilloff_deferred.background_krom` | PASS | authored: 64082 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 198062 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world colour (limits 1.0%) \| sun_turned: 64082 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 198062 drawn px have it; panel at 0.999 x Clip End 0 px, 0.0% world… |
| `parity.c20.lit_s2r_orthofilloff_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofilloff_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1244, worst over-threshold 0.0%, lowest identical pixels 16.6856%; 9052 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilloff_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 10660 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5852 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilloff_deferred.background_goo` | PASS | authored: 10660 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 251484 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0% world colour (limits 1.0%) \| sun_turned: 10660 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 251484 drawn px have it; panel at 0.999 x Clip End 3200 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilloff_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine (a C18 setting is off, so Krom draws with stock Armory's clip planes and centred box; predicted to differ in ['authored', 'sun_turned', 'camera_forward'] at {'authored': 47.4319, 'sun_turned': 47.4319, 'camera_forward': 85.5499}% of the pixels both draw, and must; the same in the other states): 3 states; worst mean dE_OK 29.3783, worst over-threshold 90.4925%, lowest identical … |
| `parity.c20.lit_s2r_orthofilltransparent_forward.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofilltransparent_forward.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.background_krom` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofilltransparent_forward.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1169, worst over-threshold 0.0%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilltransparent_forward.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.background_goo` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilltransparent_forward.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.1169, worst over-threshold 0.0%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.scene_detects_wrong_export` | PASS | a wrong export changes the panel seen at {'other planes': {'authored': 38.4239, 'sun_turned': 38.4239, 'camera_forward': 83.7402}}% of pixels per state (must exceed 2.0% in a state) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.far_panel_in_view` | PASS | the stock-material panel at 0.999 x Clip End is drawn in {'authored': 3328, 'sun_turned': 3328, 'camera_forward': 3328} px per state |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.glsl_vs_analytic` | PASS | Armory-generated shaders, uniforms and camera from the compiled game: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 177101 pixels left out (nothing drawn, or the stock panel) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.empty_glsl` | PASS | authored: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| sun_turned: empty colour [255, 0, 255] (nearest panel colour: C20_Edge, dE_OK 15.33; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| camera_forward: empty colour [2… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.krom_vs_analytic` | PASS | Krom captures, the world colour where nothing is drawn included: 3 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.empty_krom` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.background_krom` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.goo_renders` | PASS | 3 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.goo_vs_analytic` | PASS | Goo Engine renders vs Blender's camera: 3 states; worst mean dE_OK 0.1169, worst over-threshold 0.0%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.empty_goo` | PASS | authored: empty colour [56, 63, 75] (nearest panel colour: C18_Ground, dE_OK 29.31; must be >= 10.0); 18130 pixels predicted empty, 0.0% of them over dE_OK 5.0 from it (limit 1.0%) \| authored: stock panel predicted drawn (5929 pixels drawn, 0 clipped in its rectangle): 0.0% of the drawn ones look empty, 0.0% of the clipped ones look drawn (limit 1.0% each) \| sun_turned: empty colour [56, 63, 75… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.background_goo` | PASS | authored: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0% world colour (limits 1.0%) \| sun_turned: 18130 px where nothing is drawn: 0.0% not the world colour [56, 63, 75] (+-1; largest difference 0); 0.0% of 244014 drawn px have it; panel at 0.999 x Clip End 3328 px, 0.0%… |
| `parity.c20.lit_s2r_orthofilltransparent_deferred.krom_vs_goo` | PASS | Krom vs Goo Engine: 3 states; worst mean dE_OK 0.1169, worst over-threshold 0.0%, lowest identical pixels 21.6796%; 9257 pixels left out (the stock panels) |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl, against lit_s2r_orthoshadowoff_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_forward.same_as_setting_off_krom` | PASS | D16 on vs off (krom, against lit_s2r_orthoshadowoff_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_glsl` | PASS | D16 on vs off (glsl, against lit_s2r_orthoshadowoff_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c18.lit_s2r_orthoshadow_deferred.same_as_setting_off_krom` | PASS | D16 on vs off (krom, against lit_s2r_orthoshadowoff_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_forward.same_as_setting_off_glsl` | PASS | C20 World pass on vs off (glsl, against lit_s2r_orthoshadow_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_forward.same_as_setting_off_krom` | PASS | C20 World pass on vs off (krom, against lit_s2r_orthoshadow_forward): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_deferred.same_as_setting_off_glsl` | PASS | C20 World pass on vs off (glsl, against lit_s2r_orthoshadow_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthofillshadow_deferred.same_as_setting_off_krom` | PASS | C20 World pass on vs off (krom, against lit_s2r_orthoshadow_deferred): 4 states; worst mean dE_OK 0.0, worst over-threshold 0.0%, lowest identical pixels 100.0% |
| `c20.lit_s2r_orthoworld_forward.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view and the forward path never clears colour \| authored: dome 1328 px (158 over panels), world colour 1328 px; sun_turned: dome 1328 px (158 over panels), world colour 1328 px, 20288 of 20288 other empty px hold the previous frame; camera_forward: dome 24655 px (3393 over panels), world colour 24655 p… |
| `c20.lit_s2r_orthoworld_deferred.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view \| authored: dome 1170 px (0 over panels), world colour 1170 px; sun_turned: dome 1170 px (0 over panels), world colour 1170 px; camera_forward: dome 21262 px (0 over panels), world colour 21262 px |
| `c20.lit_s2r_orthoworldshift_forward.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view and the forward path never clears colour \| authored: dome 196 px (0 over panels), world colour 196 px; sun_turned: dome 196 px (0 over panels), world colour 196 px, 14340 of 14340 other empty px hold the previous frame; camera_forward: dome 25682 px (656 over panels), world colour 25683 px, 173035… |
| `c20.lit_s2r_orthoworldshift_deferred.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view \| authored: dome 356 px (0 over panels), world colour 356 px; sun_turned: dome 356 px (0 over panels), world colour 356 px; camera_forward: dome 19706 px (0 over panels), world colour 19706 px |
| `c20.lit_s2r_orthoworldshiftonly_forward.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view and the forward path never clears colour \| authored: dome 1380 px (0 over panels), world colour 1380 px; sun_turned: dome 1380 px (0 over panels), world colour 1380 px, 49902 of 49902 other empty px hold the previous frame; camera_forward: dome 607 px (430 over panels), world colour 607 px, 13683 … |
| `c20.lit_s2r_orthoworldshiftonly_deferred.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view \| authored: dome 1377 px (0 over panels), world colour 1377 px; sun_turned: dome 1377 px (0 over panels), world colour 1377 px; camera_forward: dome 361 px (0 over panels), world colour 361 px |
| `c20.lit_s2r_orthoworldoff_forward.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view and the forward path never clears colour \| authored: dome 1550 px (0 over panels), world colour 1550 px; sun_turned: dome 1550 px (0 over panels), world colour 1550 px, 62532 of 62532 other empty px hold the previous frame; camera_forward: dome 782 px (428 over panels), world colour 782 px, 21104 … |
| `c20.lit_s2r_orthoworldoff_deferred.sky_dome_as_documented` | PASS | stock C20: the World background drawn as Iron's sky dome covers only a ring of an orthographic view \| authored: dome 1550 px (0 over panels), world colour 1550 px; sun_turned: dome 1550 px (0 over panels), world colour 1550 px; camera_forward: dome 354 px (0 over panels), world colour 354 px |
| `c20.lit_s2r_orthosky_forward.open_view` | PASS | the World pass: one colour along the forward axis; perspective: the stock dome \| authored: one colour [145, 185, 215] (spread 0); camera_moved: one colour [145, 185, 215] (spread 0); camera_turned: one colour [84, 119, 145] (spread 0); camera_perspective: stock sky dome at 262144 px; camera_perspective: centre [85, 121, 147] vs the turned orthographic view [84, 119, 145] (2 levels; limit 4) |
| `parity.c20.lit_s2r_orthosky_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthosky_forward.krom_vs_goo` | INFO | for information (Armory's own sky model): 4 states; worst mean dE_OK 43.7685, worst over-threshold 100.0%, lowest identical pixels 0.0% |
| `c20.lit_s2r_orthosky_deferred.open_view` | PASS | the World pass: one colour along the forward axis; perspective: the stock dome \| authored: one colour [145, 185, 215] (spread 0); camera_moved: one colour [145, 185, 215] (spread 0); camera_turned: one colour [84, 119, 145] (spread 0); camera_perspective: stock sky dome at 262144 px; camera_perspective: centre [85, 121, 147] vs the turned orthographic view [84, 119, 145] (2 levels; limit 4) |
| `parity.c20.lit_s2r_orthosky_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthosky_deferred.krom_vs_goo` | INFO | for information (Armory's own sky model): 4 states; worst mean dE_OK 43.7685, worst over-threshold 100.0%, lowest identical pixels 0.0% |
| `c20.lit_s2r_orthoenv_forward.open_view` | PASS | the World pass: one colour along the forward axis; perspective: the stock dome \| authored: one colour [193, 207, 177] (spread 0), cell (5, 3) along the forward axis [193, 207, 177] (+-1); camera_moved: one colour [193, 207, 177] (spread 0), cell (5, 3) along the forward axis [193, 207, 177] (+-1); camera_turned: one colour [71, 137, 165] (spread 0), cell (0, 1) along the forward axis [71, 137, 1… |
| `parity.c20.lit_s2r_orthoenv_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthoenv_forward.krom_vs_goo` | PASS | orthographic states ['authored', 'camera_moved', 'camera_turned'] (pass/fail), the others for information: 4 states; worst mean dE_OK 0.1525, worst over-threshold 3.8799%, lowest identical pixels 94.1715% |
| `c20.lit_s2r_orthoenv_deferred.open_view` | PASS | the World pass: one colour along the forward axis; perspective: the stock dome \| authored: one colour [193, 207, 177] (spread 0), cell (5, 3) along the forward axis [193, 207, 177] (+-1); camera_moved: one colour [193, 207, 177] (spread 0), cell (5, 3) along the forward axis [193, 207, 177] (+-1); camera_turned: one colour [71, 137, 165] (spread 0), cell (0, 1) along the forward axis [71, 137, 1… |
| `parity.c20.lit_s2r_orthoenv_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthoenv_deferred.krom_vs_goo` | PASS | orthographic states ['authored', 'camera_moved', 'camera_turned'] (pass/fail), the others for information: 4 states; worst mean dE_OK 0.1525, worst over-threshold 3.8799%, lowest identical pixels 94.1715% |
| `c20.lit_s2r_orthoenvoff_forward.open_view` | PASS | the setting off: stock C20 as documented \| authored: stock sky dome at 0 px, 0 cells; None% of 0 judged px show the predicted cell (limit 99.0%); authored: 0 px have the colour the World pass would draw; camera_moved: stock sky dome at 0 px, 0 cells; None% of 0 judged px show the predicted cell (limit 99.0%); camera_moved: 0 px have the colour the World pass would draw; camera_turned: stock sky … |
| `parity.c20.lit_s2r_orthoenvoff_forward.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthoenvoff_forward.krom_vs_goo` | INFO | for information (the setting off: C20 as documented): 4 states; worst mean dE_OK 83.6838, worst over-threshold 100.0%, lowest identical pixels 0.0% |
| `c20.lit_s2r_orthoenvoff_deferred.open_view` | PASS | the setting off: stock C20 as documented \| authored: stock sky dome at 0 px, 0 cells; None% of 0 judged px show the predicted cell (limit 99.0%); authored: 0 px have the colour the World pass would draw; camera_moved: stock sky dome at 0 px, 0 cells; None% of 0 judged px show the predicted cell (limit 99.0%); camera_moved: 0 px have the colour the World pass would draw; camera_turned: stock sky … |
| `parity.c20.lit_s2r_orthoenvoff_deferred.goo_renders` | PASS | 4 states rendered by Goo Engine |
| `parity.c20.lit_s2r_orthoenvoff_deferred.krom_vs_goo` | INFO | for information (the setting off: C20 as documented): 4 states; worst mean dE_OK 83.6838, worst over-threshold 100.0%, lowest identical pixels 0.0% |
| `c20.lit_s2r_orthoenv_forward.perspective_same_on_and_off` | PASS | lit_s2r_orthoenv_forward and lit_s2r_orthoenvoff_forward, camera switched to perspective: 0.0% of pixels differ by more than 1 level (limit 0.1%): the setting leaves perspective cameras to the stock dome |
| `c20.lit_s2r_orthoenv_deferred.perspective_same_on_and_off` | PASS | lit_s2r_orthoenv_deferred and lit_s2r_orthoenvoff_deferred, camera switched to perspective: 0.0% of pixels differ by more than 1 level (limit 0.1%): the setting leaves perspective cameras to the stock dome |
| `c20.lit_s2r_orthofillpost_forward.vignette_exported` | PASS | compositor: _CVignette, strength 0.7, Standard output (render path {'effect': 'vignette', 'strength': 0.699999988079071, 'compositor_nodes': True, 'render_to_texture': True}) |
| `parity.c20.lit_s2r_orthofillpost_forward.vignette_krom` | PASS | against lit_s2r_orthofill_forward: authored: 262144 px against the vignetted base (factor 0.3761-1.0): 0.0% over 2 levels (largest 1); background 18130 px, 0.0% over, 65.775% changed by the vignette; without the vignette 81.8707% over (must fail); limit 0.1% \| sun_turned: 262144 px against the vignetted base (factor 0.3761-1.0): 0.0% over 2 levels (largest 1); background 18130 px, 0.0% over, 65.… |
| `c20.lit_s2r_orthofillpost_deferred.vignette_exported` | PASS | compositor: _CVignette, strength 0.7, Standard output (render path {'effect': 'vignette', 'strength': 0.699999988079071, 'compositor_nodes': True, 'render_to_texture': True}) |
| `parity.c20.lit_s2r_orthofillpost_deferred.vignette_krom` | PASS | against lit_s2r_orthofill_deferred: authored: 252887 px against the vignetted base (factor 0.3761-1.0): 0.0% over 2 levels (largest 1); background 18130 px, 0.0% over, 65.775% changed by the vignette; without the vignette 81.3288% over (must fail); limit 0.1% \| sun_turned: 252887 px against the vignetted base (factor 0.3761-1.0): 0.0% over 2 levels (largest 1); background 18130 px, 0.0% over, 65… |
| `parity.goo_settings.lit_s2r_atlas_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_cull_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_cull_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_info_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_info_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infodim_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infodim_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infoenv_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared env world: Background Color from ShaderNodeTexEnvironment); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is… |
| `parity.goo_settings.lit_s2r_infogroups_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infogroups_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infomany_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infomany_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_inforig_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infospot_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.shadow_cascade_size, eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, light.shadow_cascade_count, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch tha… |
| `parity.goo_settings.lit_s2r_infospot_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.shadow_cascade_size, eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, light.shadow_cascade_count, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch tha… |
| `parity.goo_settings.lit_s2r_infowindow_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_infowindow_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_lights_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_lights_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_many_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_many_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_mix_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_mix_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoclip_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoclip_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthoenv_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared env world: Background Color from ShaderNodeTexEnvironment); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is… |
| `parity.goo_settings.lit_s2r_orthoenv_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared env world: Background Color from ShaderNodeTexEnvironment); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is… |
| `parity.goo_settings.lit_s2r_orthoenvoff_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared env world: Background Color from ShaderNodeTexEnvironment); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is… |
| `parity.goo_settings.lit_s2r_orthoenvoff_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared env world: Background Color from ShaderNodeTexEnvironment); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is… |
| `parity.goo_settings.lit_s2r_orthofill_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofill_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofilloff_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofilloff_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshadow_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshadow_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshift_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshift_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshiftonly_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofillshiftonly_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofilltransparent_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
| `parity.goo_settings.lit_s2r_orthofilltransparent_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: True; notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the motion-blur switch that Goo's legacy EEVEE reads, and it is pinned off |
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
| `parity.goo_settings.lit_s2r_orthosky_deferred` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared sky world: Background Color from ShaderNodeTexSky); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the mot… |
| `parity.goo_settings.lit_s2r_orthosky_forward` | PASS | pinned as documented; differs from Goo's defaults in: eevee.taa_render_samples, eevee.use_soft_shadows, eevee.use_volumetric_lights, render.dither_intensity, render.filter_size, view_settings.view_transform; world uniform: False (the scene's declared sky world: Background Color from ShaderNodeTexSky); notes: eevee.use_motion_blur does not exist since Blender 4.2; render.use_motion_blur is the mot… |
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
| `sdk.previous_fuzion_unchanged` | PASS | 15432 files: paths, sizes and mtimes unchanged; git status clean |
| `sdk.original_unchanged` | PASS | 14180 files: paths, sizes and mtimes unchanged |
