// Fuzion Engine runtime shader library: horizon-clipped sphere integral.
// fz_sphere_integral(z, f) is the diffuse illuminance received from a
// uniformly bright sphere (or the disk that covers the same solid angle) of
// form factor f = sin^2(angular radius) whose centre lies at cos(theta) = z
// from the surface normal, divided by pi * f, so that f -> 0 gives max(z, 0).
// fz_sphere_clipped is the closed-form solution (Snyder 1996; Lagarde and
// de Rousiers 2014, "Moving Frostbite to PBR", section 4.7), written here from
// those publications. Goo Engine reads the same function from a 64 x 64 table
// with bilinear filtering; fz_sphere_integral evaluates the closed form at
// the same 64 x 64 nodes and interpolates the same way, so that it follows
// Goo's sampling (within 2.4e-4) rather than the exact curve (up to 2e-2
// away between the nodes). No table values are copied.
// Provenance and license: see docs/PROVENANCE.md, entry "fz_sphere_integral".
float fz_sphere_clipped(const float z, const float f) {
	if (f <= 0.0 || z * z > f) return max(z, 0.0);
	float sinT = sqrt(max(1.0 - z * z, 1e-30));
	float x = sqrt(max(1.0 / f - 1.0, 0.0));
	float y = clamp(-x * z / sinT, -1.0, 1.0);
	float s = sinT * sqrt(1.0 - y * y);
	float illum = (z * acos(y) - x * s) * f + atan(s, x);
	return max(illum, 0.0) / (3.14159265358979 * f);
}

float fz_sphere_integral(const float z, const float f) {
	// Node grid: column j at z = 2 j / 63 - 1, row i at f = i / 63.
	vec2 c = clamp(vec2(z * 0.5 + 0.5, f), 0.0, 1.0) * 63.0;
	vec2 c0 = min(floor(c), vec2(62.0));
	vec2 w = c - c0;
	vec2 z01 = c0.x / 63.0 * 2.0 - 1.0 + vec2(0.0, 2.0 / 63.0);
	vec2 f01 = vec2(c0.y, c0.y + 1.0) / 63.0;
	float a = mix(fz_sphere_clipped(z01.x, f01.x), fz_sphere_clipped(z01.y, f01.x), w.x);
	float b = mix(fz_sphere_clipped(z01.x, f01.y), fz_sphere_clipped(z01.y, f01.y), w.x);
	return mix(a, b, w.y);
}
