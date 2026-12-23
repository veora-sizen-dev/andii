// Minimal toolchain probe: strict null checks.
type Probe = { value: number };
const probe = (p: Probe | null): number => (p?.value ?? 0) + 1;
console.log(probe({ value: 41 })); // expect 42
