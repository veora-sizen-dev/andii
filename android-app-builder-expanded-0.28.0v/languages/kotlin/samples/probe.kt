// Minimal toolchain probe: null-safety + data class.
data class Probe(val value: Int)
fun probe(p: Probe?): Int = (p?.value ?: 0) + 1
fun main() { println(probe(Probe(41))) } // expect 42
