// Fuzion Engine runtime shader library: Goo Engine's light groups (Shader
// Info gate 2b; docs/phase3/SHADER_INFO_PLAN.md section 14).
// A set is four 32-bit words in Fuzion's canonical numbering
// (engine/fuzion_armory/groups.py). A light's set arrives as eight exact
// 16-bit halves in two vec4 (a = word0 low, word0 high, word1 low, word1
// high; b = the same for words 2 and 3); a Shader Info node's light or shadow
// set is a pair of ivec4 constants in the same layout (g0, g1).
//   fz_in_groups  true when the two sets share a bit, Goo's test for whether
//                 a light lights (light set) or shadows (shadow set) there
// Provenance: original Fuzion code; see docs/PROVENANCE.md.
bool fz_in_groups(const vec4 a, const vec4 b, const ivec4 g0, const ivec4 g1) {
	return any(notEqual(ivec4(a) & g0, ivec4(0))) || any(notEqual(ivec4(b) & g1, ivec4(0)));
}
