import Foundation

// Minimal toolchain probe: value semantics + concurrency keyword presence.
struct Probe: Sendable { var value: Int }
func probe(_ p: Probe) -> Int { p.value + 1 }
print(probe(Probe(value: 41))) // expect 42
