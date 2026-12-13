// Fuzion Engine runtime shader library: Twirl.
// Rotates the XY components of `v` around `center` by an angle that grows
// linearly with the distance from the centre (angle = distance * amount).
// Z is passed through unchanged. Matches the behaviour of Goo Engine's
// Twirl node (ShaderNodeTwirl), written independently for Fuzion.
// Provenance and license: see docs/PROVENANCE.md, entry "fz_twirl".
vec3 fz_twirl(const vec3 v, const vec3 center, const float amount) {
	vec2 d = v.xy - center.xy;
	float a = length(d) * amount;
	float s = sin(a);
	float k = cos(a);
	return vec3(center.xy + vec2(k * d.x - s * d.y, s * d.x + k * d.y), v.z);
}
