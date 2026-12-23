// Minimal toolchain probe: nullable reference types.
using System;
var probe = (int? v) => (v ?? 0) + 1;
Console.WriteLine(probe(41)); // expect 42
