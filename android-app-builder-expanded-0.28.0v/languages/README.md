# Language Packs (0.24.0)

One pack per language: swift, kotlin, dart, typescript, objective-c (maintenance), csharp (optional/deferred).
Each pack: `versions.json` (pinned manifest), `README.md` (style/pitfalls/concurrency/memory/null-safety),
`configs/` (lint/format), `scripts/bootstrap.*` (print-only guidance; no bundled compilers/SDKs/IDEs),
`scripts/verify-env.py` (checks versions, prints PASS/FAIL), `samples/probe.*` (minimal compile-and-test probe, expected output 42).

Rules: never bundle compilers/SDKs/IDEs · iOS builds require macOS + Xcode (stated in every pack) ·
verify-env FAILs honestly when a toolchain is absent · lint/format enforcement via skill D-06.
