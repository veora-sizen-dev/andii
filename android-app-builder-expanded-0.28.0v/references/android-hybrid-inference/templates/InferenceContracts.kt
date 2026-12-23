package example.localinference

import kotlinx.coroutines.flow.Flow

@JvmInline value class ModelId(val value: String)
enum class PrivacyMode { CLOUD_ALLOWED, LOCAL_ONLY, CLOUD_ONLY }
data class InferenceRequest(
    val task: String,
    val prompt: String,
    val maxOutputTokens: Int,
    val privacy: PrivacyMode,
    val localConsent: Boolean,
    val requestId: String,
)
data class ModelDescriptor(
    val id: ModelId,
    val revision: String,
    val sha256: String,
    val licenseId: String,
    val minApi: Int,
    val testedAbis: Set<String>,
    val estimatedMemoryBytes: Long,
)
data class RuntimeCapabilities(
    val api: Int,
    val abi: String,
    val availableMemoryBytes: Long,
    val supportedAccelerators: Set<String>,
    val thermalOkay: Boolean,
    val batteryOkay: Boolean,
    val runtimeVersion: String,
)
data class InferenceChunk(val text: String, val final: Boolean)
data class CloudResult(val text: String)

interface InferenceRuntime {
    val runtimeId: String
    suspend fun inspect(): RuntimeCapabilities
    suspend fun open(model: ModelDescriptor): InferenceSession
}
interface InferenceSession : AutoCloseable {
    fun generate(request: InferenceRequest): Flow<InferenceChunk>
    fun cancel()
}
fun interface CloudInference { suspend fun generate(request: InferenceRequest): CloudResult }

sealed interface Route {
    data class Local(val model: ModelDescriptor) : Route
    data object Cloud : Route
    data class Unavailable(val reason: String) : Route
}

data class Eligibility(
    val featureEnabled: Boolean,
    val consentGranted: Boolean,
    val licenseAllowed: Boolean,
    val modelVerified: Boolean,
    val modelPresent: Boolean,
    val compatible: Boolean,
    val enoughMemory: Boolean,
    val acceleratorSupported: Boolean,
    val thermalOkay: Boolean,
    val batteryOkay: Boolean,
)

/** Pure deterministic decision: no I/O, probing, downloads or fallback side effects. */
fun chooseRoute(
    request: InferenceRequest,
    model: ModelDescriptor?,
    online: Boolean,
    e: Eligibility,
): Route {
    if (request.privacy == PrivacyMode.CLOUD_ONLY) {
        return if (online) Route.Cloud else Route.Unavailable("network_unavailable")
    }
    val localOkay = model != null && request.localConsent && e.featureEnabled && e.consentGranted &&
        e.licenseAllowed && e.modelVerified && e.modelPresent && e.compatible && e.enoughMemory &&
        e.acceleratorSupported && e.thermalOkay && e.batteryOkay
    if (localOkay) return Route.Local(requireNotNull(model))
    if (request.privacy == PrivacyMode.LOCAL_ONLY) return Route.Unavailable("local_inference_unavailable")
    return if (online) Route.Cloud else Route.Unavailable("network_unavailable")
}
