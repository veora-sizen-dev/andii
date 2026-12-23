# Optional Android hybrid inference

**Status:** Architecture guidance only; no runtime dependency is selected or bundled. This domain is isolated from Compose UI, repositories, backend contracts, and the server-side AI gateway. Cloud inference through the existing authenticated backend remains the baseline and authoritative path. Local inference is an opt-in optimization for explicitly eligible tasks, never a silent replacement.

## Runtime research snapshot (2026-12-12)

| Candidate | Evidence and maturity | Fit / caveats | License |
|---|---|---|---|
| **LiteRT-LM** | Official docs label Kotlin API stable; Android/JVM API documents GPU/NPU, streaming, lifecycle, and Maven artifacts. LiteRT-LM repo describes production use and current Android Gallery sample. | Best candidate to prototype for supported local LLMs, subject to a pinned version/model/device matrix. Backend support, accelerator behavior and model compatibility still need device tests. Do not use `latest.release` in production; pin artifact and native components. | Apache-2.0 upstream; verify transitive/native notices and each model's separate license/terms. |
| **LiteRT (core)** | Official docs give Android API 24+ baseline for Kotlin/C++ CompiledModel and CPU/GPU/NPU paths. | Appropriate for supported non-LLM models; not by itself a general chat orchestration contract. Accelerator availability is not guaranteed by OS/API alone. | LiteRT upstream uses Apache-2.0; verify exact artifact and notices. |
| **Google AI Edge Gallery** | Official repository calls it an experimental beta; Android 12+ app demonstrates model management/benchmarking. | Reference for UX/model acquisition and experimentation, not a production SDK or dependency. | Apache-2.0 application license; individual models retain their own terms. |
| **ONNX Runtime Android** | Mature cross-platform repository with Android support and Java API; useful where required model is ONNX and execution-provider/device coverage is verified. | Not an interchangeable drop-in LLM runtime; Android package/provider/native binary footprint, delegate support and model operators need project-specific checks. | MIT upstream; third-party notices and model licenses remain separate. |

**Decision:** Keep the runtime behind an app-owned interface. For an LLM proof of concept start with LiteRT-LM because its current official Android Kotlin guide documents the needed LLM conversation/stream lifecycle and stable API. Do not make this an unconditional production adoption. Retain LiteRT core for supported non-LLM workloads; use ONNX Runtime only for an explicit ONNX use case after device/provider benchmarks. Revalidate docs, release status, API compatibility, security notices, license and model terms at dependency review and before each release. Maturity labels are upstream claims, not independent certification.

## Architecture and hard invariants

Recommended placement: `:feature:local-inference` (optional) depends on a small `:domain:inference` contract; both depend on neutral model metadata. The existing Compose layer calls a use case and renders state. The existing repository/backend remains cloud implementation and source of truth. Runtime adapters, model storage and eligibility code must not leak into Compose or the backend core. Keep the module excluded by default unless product owners explicitly enable its build/remote-config flag. No Android APK may include large model weights, provider credentials, model-hosting credentials, or private tokens.

For each request, the deterministic router evaluates in this order: app/remote feature flag and user opt-in; task and model license/privacy policy; runtime/API and ABI availability; model present, verified and compatible; memory headroom; accelerator/model support; thermal and battery policy; explicit local-use consent. Only if every required predicate is true does the router choose local. Otherwise route once to the configured cloud backend if network and user policy allow. Do not automatically retry the same prompt against cloud after local failure unless policy permits and the user was told that data may leave device. For tasks marked local-only, fail clearly/offline; never cloud-fallback. For cloud-only or unsupported tasks, use cloud. Preserve request idempotency/correlation and normal backend auth; do not invent a second provider path from Android.

## Minimal domain API

```kotlin
@JvmInline value class ModelId(val value: String)
data class InferenceRequest(
    val task: String,
    val prompt: String,
    val maxOutputTokens: Int,
    val privacy: PrivacyMode,
    val localConsent: Boolean,
    val requestId: String,
)
enum class PrivacyMode { CLOUD_ALLOWED, LOCAL_ONLY, CLOUD_ONLY }
data class InferenceChunk(val text: String, val final: Boolean)
interface InferenceRuntime {
    val runtimeId: String
    suspend fun inspect(): RuntimeCapabilities
    suspend fun open(model: ModelDescriptor): InferenceSession
}
interface InferenceSession : AutoCloseable {
    fun generate(request: InferenceRequest): kotlinx.coroutines.flow.Flow<InferenceChunk>
    fun cancel()
}
interface CloudInference { suspend fun generate(request: InferenceRequest): CloudResult }
```

Keep exceptions normalized (`Unavailable`, `Unsupported`, `IntegrityFailure`, `LicenseDenied`, `ResourcePressure`, `Cancelled`, `InferenceFailure`) and preserve coroutine cancellation. Route using a pure decision function over an immutable eligibility snapshot; no hidden runtime probing or network attempt from that function. Once local generation starts, cancellation should cancel native generation and close/release the session. Cloud fallback is a router decision before generation, not an uncontrolled catch-all retry.

## Capability registry and eligibility

Registry entries are signed/curated app metadata, not downloaded executable configuration. Require fields: stable model ID/revision; task/modality; supported runtime and minimum runtime version; file format; compatible Android API/ABIs; memory estimate and tested ceiling; accelerator requirements/fallback; context/output limits; quantization; download URL allowlist; byte size; SHA-256; publisher/signature provenance; model license identifier and terms URL; consent disclosure; expiry/revocation state; quality/benchmark evidence; supported app versions. Never infer a model license from its runtime license. Block unknown, revoked, incompatible, unverified, expired, or disallowed license entries.

Eligibility checks should include all these dimensions, with conservative failure behavior:

- Android API level, ABI, runtime version/native library availability and verified operation/model compatibility.
- Available memory measured immediately before load, safety margin for KV cache/context, process memory class and model-specific tested limits; do not treat total RAM as usable free memory.
- Accelerator discovered and supported for that exact model/runtime build; CPU fallback only if measured and permitted. Avoid assuming GPU/NPU from chipset name or API level.
- Thermal status and sustained load policy; defer/stop under severe thermal status and re-evaluate before next run.
- Battery percentage, charging/power-save policy and user setting; default conservative on low battery.
- Model license/terms accepted where required and permitted for intended use/distribution; separate runtime, model, tokenizer and dataset terms.
- User has opted into local processing and downloaded model; provide clear choice and indicate cloud data transfer before cloud fallback.

Use a registry selection policy with deterministic ordering and tie-breaks (policy priority, compatibility rank, explicit user choice, stable model ID). Never select based on fluctuating benchmark alone during an active request.

## Model acquisition, integrity and cache lifecycle

Use explicit user action for model download, with model name, publisher, license/terms, size, Wi-Fi/mobile-data choice, storage estimate and delete action visible. Download only from allowlisted HTTPS endpoints, using resumable partial files in app-private storage. Enforce declared maximum size and exact expected length; stream SHA-256 while downloading and verify before atomic rename into immutable content-addressed storage. If signatures/manifests are supplied, verify trusted signer and signature in addition to hash. A hash received from the same compromised channel is not authenticity proof. Reject and delete partial/corrupt files, path traversal, symlinks, unexpected archive members and unsupported formats. Never load before verification.

Maintain explicit states: `NotPresent → Queued → Downloading → Verifying → Ready → InUse → EvictionPending/Deleted`, with `Failed(reason)` transitions. Persist version, size, checksum, source, terms-acceptance version, last-use time and compatibility status; never store prompts or credentials in model metadata. Handle low storage, process death, interrupted download, model revocation and runtime upgrade. Keep active files pinned until session closes; eviction is LRU among unpinned models subject to a user-configurable storage cap, and ask before deleting user-selected models. Delete cache on opt-out and expose a clear local-data reset. WorkManager may perform user-requested resumable download with network constraints, never background inference without consent.

## Privacy and offline behavior

Before first local run, explain that prompts are processed on-device by the selected model/runtime, model limitations, storage implications and optional diagnostics. Record only consent version/time and model ID, not prompts. Make local/cloud mode visible per request and in settings; allow revocation. Do not send prompts, generated text, model path, or local telemetry by default. For diagnostics, aggregate opt-in performance data and redact content.

Offline: if an eligible verified local model exists and user has allowed local processing, run locally; else for `LOCAL_ONLY`, return an actionable offline/unavailable state without network; for `CLOUD_ALLOWED` or `CLOUD_ONLY`, return stable network-unavailable error and preserve draft/input without silently changing privacy mode. When local runtime errors, no silent cloud retry: return local error unless the request policy permits cloud transfer and a fresh explicit/previously-scoped consent covers fallback. Retry rules must be idempotent and bounded.

## Feature flags and rollout

Separate flags: `local_inference_available` (global/app), `local_inference_enabled` (user opt-in), `local_model_download_enabled`, runtime-specific adapter flag, model allowlist, task allowlist, and emergency kill switch. Default every flag off in production until review. Flags may disable local mode but must not override user privacy restrictions or turn local-only requests into cloud requests. Remote config is signed/validated, bounded by app policy and cached safely; fail closed to cloud only where privacy policy permits, otherwise unavailable. Canary by app version/device capability cohort and monitor crash/ANR, load failures and aggregate resource metrics. Roll back adapter/model independently without removing cloud functionality.

## Benchmark methodology and release gate

Use reproducible fixed prompt/response fixtures and identical task settings; pin app, runtime, model revision, quantization, tokenizer, device build, thermal state, power state and accelerator. Test at least low/mid/high-memory devices and each claimed ABI/API/accelerator combination, including CPU-only. Run airplane/offline and repeated sustained sessions. Warm/cold start separately. Report median and p90/p95 plus sample count, variance/confidence interval; do not compare incomparable hardware or claim universal performance.

Measure: time to first token, prefill and decode tokens/sec, end-to-end latency at fixed output tokens; peak RSS/PSS and Java/native heap, load memory and OOM rate; battery energy/current over controlled repeated runs (and ambient/device temperature) with idle baseline; task quality using a fixed blinded rubric/task suite and exact model/tokenizer revisions, factuality/safety checks and cloud baseline; APK/AAB download/install size and installed footprint with/without feature module, split ABI, native libraries and model weights explicitly excluded. Record network bytes for model download and cloud fallback separately. Use Android Macrobenchmark/Benchmark, Perfetto/Android Studio profiler and Battery Historian or equivalent device instrumentation as available. Avoid fake precision from emulator power measurements. A release requires quality/privacy non-regression, no critical crash/ANR/OOM, acceptable model load and battery budgets set by product, verified package-size delta, and passing device matrix; otherwise keep flag off. Keep benchmark artifacts and raw conditions with reports.

## Tests with fake runtimes (required)

Unit-test pure eligibility/router with injected `DeviceSnapshot`, `ModelRegistry`, `ConsentStore`, `FeatureFlags`, `ModelStore`, `InferenceRuntime` and `CloudInference`. Fake implementations must be deterministic, no network/native runtime/real model required. Cover: every gate independently fails closed (API, ABI, memory, accelerator, thermal, battery, license, privacy, consent, flag); all gates eligible selects local; unsupported/local-load/integrity failure follows deterministic policy; local-only never calls cloud; cloud-only never calls local; cloud-allowed chooses cloud when any eligibility predicate fails; offline with cached eligible model works; offline without model is stable error; consent revoked mid-request prevents new local generation; bounded fallback occurs at most once only under permitted policy; cancellation closes session; stream errors and native crash normalization; downloader size/hash/signature mismatch deletes partial and never opens model; interrupted/resumed download; cache eviction skips in-use files; model revocation blocks next request; no prompt/credential in telemetry or persistence. Use property/table-driven tests for ordering and verify exact call counts, not implementation internals.

Instrumented tests on real representative devices verify runtime loading, accelerator path, thermal/battery behavior and package size. Fake-runtime JVM tests do not prove hardware compatibility. Keep local-inference module and dependencies optional; existing Compose/backend tests must pass with module disabled.

## Sources

- LiteRT-LM Android Kotlin API: https://developers.google.com/edge/litert-lm/android
- LiteRT-LM overview, status and release notes: https://developers.google.com/edge/litert-lm
- LiteRT overview / Android API and supported accelerators: https://developers.google.com/edge/litert/overview
- LiteRT-LM upstream repository/license: https://github.com/google-ai-edge/LiteRT-LM
- AI Edge Gallery beta/sample repository/license: https://github.com/google-ai-edge/gallery
- ONNX Runtime upstream/license: https://github.com/microsoft/onnxruntime
- ONNX Runtime Android docs: https://onnxruntime.ai/docs/get-started/with-java.html

Re-check official sources because releases, supported APIs, platform constraints and model terms change. See `evidence/runtime-assessment-2026-12-12.md` for the scoped findings and uncertainty boundary.
