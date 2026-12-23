// Minimal toolchain probe: null-safety.
int probe(int? v) => (v ?? 0) + 1;
void main() { print(probe(41)); } // expect 42
