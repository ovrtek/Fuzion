// Fuzion Engine runtime shader library: Goo Engine's shadow bias, applied to
// Armory's own shadow maps (docs/phase3/PHASE3_PLAN.md section 9.4, docs/phase3/M2_STATUS.md section 2).
//   fz_light_local        a world-space vector in a light's own axes: the
//                         inverse rotation of the light's unit quaternion
//   fz_cube_shadow_scale  Goo compares a point or spot light's shadow at the
//                         surface's axis distance (its largest coordinate in
//                         the light's axes) minus the bias, no nearer than the
//                         shadow clip start. Returns the factor that moves the
//                         light-to-surface vector v to that axis distance along
//                         the same ray, so that Armory's map (whose depth also
//                         grows along the ray) can be compared at that point.
// A sun's shadow needs no function: Goo compares it bias world units towards
// the sun, i.e. at P + L * bias.
// Provenance and license: see docs/PROVENANCE.md, entry "fz_shadows".
vec3 fz_light_local(const vec4 q, const vec3 v) {
	vec3 u = -q.xyz;
	vec3 t = 2.0 * cross(u, v);
	return v + q.w * t + cross(u, t);
}

float fz_cube_shadow_scale(const vec3 v, const vec4 q, const float bias, const float near) {
	vec3 a = abs(fz_light_local(q, v));
	float axis = max(a.x, max(a.y, a.z));
	if (axis <= 0.0) return 1.0;
	return max(near, axis - bias) / axis;
}
