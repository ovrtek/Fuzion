// Fuzion Engine runtime shader library: Goo Engine light terms for one light.
// The per-light formulas of Goo Engine 4.4.3's legacy real-time engine
// (docs/phase3/PHASE3_PLAN.md, section 1.1), written from their mathematical
// description; requires fz_sphere_integral and, for fz_specular, Armory's
// std/brdf.glsl.
//   fz_point_diffuse   diffuse term of a point or spot light: a disk of radius
//                      r facing the point with soft falloff (form factor
//                      r^2 / (d^2 + r^2)), else a sphere (r^2 / d^2, and 1
//                      inside it); form factor * sphere integral
//   fz_sun_diffuse     same for a sun of angular radius atan(r)
//   fz_distance_window smooth cut-off at the influence radius R:
//                      saturate(1 - (d^2 / R^2)^2)^2
//   fz_spot_mask       smoothstep of the cone ellipse, 0 behind the light
//   fz_specular        approximate specular (D10): Armory's GGX times the
//                      light's solid angle, pi * form factor
// Provenance and license: see docs/PROVENANCE.md, entry "fz_lighting".
float fz_point_diffuse(const vec3 N, const vec3 L, const float dist, const float radius, const float soft) {
	float r2 = radius * radius;
	float ff;
	if (soft > 0.5) {
		ff = r2 / (dist * dist + r2);
	}
	else {
		if (dist < radius) return 1.0;
		ff = r2 / (dist * dist);
	}
	return ff * fz_sphere_integral(dot(N, L), ff);
}

float fz_sun_diffuse(const vec3 N, const vec3 L, const float radius) {
	float r2 = radius * radius;
	float ff = r2 / (1.0 + r2);
	return ff * fz_sphere_integral(dot(N, L), ff);
}

float fz_point_form_factor(const float dist, const float radius, const float soft) {
	float r2 = radius * radius;
	if (soft > 0.5) return r2 / (dist * dist + r2);
	return min(r2 / (dist * dist), 1.0);
}

float fz_distance_window(const float dist2, const float invSqrInfluence) {
	float x = dist2 * invSqrInfluence;
	float w = clamp(1.0 - x * x, 0.0, 1.0);
	return w * w;
}

float fz_spot_mask(const vec3 L, const vec3 spotDir, const vec3 right, const vec2 scale, const float spotSize, const float spotBlend) {
	// spotDir points from the light's cone back towards the light (Armory's
	// convention), L from the surface to the light
	float z = dot(spotDir, L);
	if (z <= 0.0) return 0.0;
	vec3 up = cross(spotDir, right);
	vec3 d = L / z;
	float x = dot(d, right) / scale.x;
	float y = dot(d, up) / scale.y;
	float ellipse = inversesqrt(1.0 + x * x + y * y);
	return smoothstep(0.0, 1.0, (ellipse - spotSize) / max(spotBlend, 1e-7));
}

vec3 fz_specular(const vec3 N, const vec3 V, const vec3 L, const vec3 f0, const float roughness, const float formFactor) {
	float NL = dot(N, L);
	if (NL <= 0.0) return vec3(0.0);
	vec3 H = normalize(V + L);
	return specularBRDF(f0, roughness, NL, max(dot(N, H), 0.0), max(dot(N, V), 0.0), max(dot(V, H), 0.0))
		* (3.14159265358979 * formFactor);
}
