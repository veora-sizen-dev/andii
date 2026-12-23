# Runtime assessment — 2026-12-12

Selective review of the five scoped references; no dependency added.

| Source | Observed evidence | Assessment |
|---|---|---|
| LiteRT-LM Android guide | Google’s Android page documents Kotlin/JVM APIs, Gradle Maven artifact, Engine/Conversation lifecycle, background initialization, GPU/NPU setup, cancellation, and exceptions. | Current LLM candidate. The upstream README explicitly labels Kotlin API Stable and the repo Apache-2.0, but “stable”/“production-ready” are vendor statements, not independent audit results. Pin versions, inspect transitive notices and test supported devices. |
| LiteRT docs | Official overview describes Android API 24+ Kotlin/C++, CPU/GPU/NPU and model-based accelerator execution; dependency example includes core LiteRT and optional GPU. | Suitable for model formats/tasks it supports, especially non-LLM ML; do not equate with LiteRT-LM’s higher-level conversation API. Device accelerator support is model/runtime-specific. |
| AI Edge Gallery | Upstream README says Android 12+, offers model management/benchmarking, but explicitly calls itself an experimental Beta release; Apache-2.0. | Useful sample/reference only, not production maturity evidence for app adoption. |
| LiteRT-LM upstream | GitHub metadata reports Apache-2.0; README labels Kotlin Stable and documents releases and Android support. Current page read during research referenced v0.20.x. | Promising upstream; verify exact current Maven version, changelog, security issues and native dependency matrix at implementation time. No claim of independent support SLA. |
| ONNX Runtime | Official upstream GitHub reports MIT and cross-platform runtime. Android Java docs are linked by project. | Mature alternative for specific ONNX model/provider needs; no assumption it supplies equivalent LLM/chat features or equivalent Android footprint. Verify execution provider, operators, ABI splits and third-party notices for selected build. |

Official source pages and documentation were fetched on 2026-12-12. Date-stamped assessment can age; re-fetch before implementation. Licenses listed describe upstream projects only. Model weights/tokenizers/datasets are separately licensed, and published binaries include third-party components whose notices must be audited. Do not infer redistribution/commercial permission without inspecting each exact license/terms.

No app source, APK, device, Gradle build, signed model manifest or runtime was tested. The recommendation is an architecture choice for a prototype, not proof of device coverage or production readiness. AI Edge Gallery’s own implementation is not treated as proof of guarantees for another app.

Sources:
- https://developers.google.com/edge/litert-lm/android
- https://developers.google.com/edge/litert-lm
- https://developers.google.com/edge/litert/overview
- https://github.com/google-ai-edge/LiteRT-LM
- https://github.com/google-ai-edge/gallery
- https://github.com/microsoft/onnxruntime
- https://onnxruntime.ai/docs/get-started/with-java.html
