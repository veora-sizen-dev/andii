package example.localinference

import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertEquals

private class FakeSession : InferenceSession {
    var closed = false
    var cancelled = false
    override fun generate(request: InferenceRequest): Flow<InferenceChunk> =
        flowOf(InferenceChunk("fake", true))
    override fun cancel() { cancelled = true }
    override fun close() { closed = true }
}
private class FakeRuntime(private val session: FakeSession = FakeSession()) : InferenceRuntime {
    var opens = 0
    override val runtimeId = "fake"
    override suspend fun inspect() = RuntimeCapabilities(35, "arm64-v8a", 4_000_000_000,
        setOf("cpu"), true, true, "test")
    override suspend fun open(model: ModelDescriptor): InferenceSession { opens++; return session }
}

class InferenceRouterTest {
    private val model = ModelDescriptor(ModelId("m"), "r1", "a".repeat(64), "license-test", 24,
        setOf("arm64-v8a"), 1_000_000)
    private val allEligible = Eligibility(true, true, true, true, true, true, true, true, true, true)
    private val request = InferenceRequest("chat", "fixture", 32, PrivacyMode.CLOUD_ALLOWED,
        true, "req-1")

    @Test fun eligibleChoosesLocalDeterministically() {
        assertEquals(Route.Local(model), chooseRoute(request, model, true, allEligible))
    }

    @Test fun failedGateFallsBackToCloudOnlyWhenAllowedAndOnline() {
        val blocked = allEligible.copy(thermalOkay = false)
        assertEquals(Route.Cloud, chooseRoute(request, model, true, blocked))
    }

    @Test fun localOnlyNeverFallsBackToCloud() {
        val localOnly = request.copy(privacy = PrivacyMode.LOCAL_ONLY)
        assertEquals(Route.Unavailable("local_inference_unavailable"),
            chooseRoute(localOnly, model, true, allEligible.copy(consentGranted = false)))
    }

    @Test fun cloudOnlyNeverChoosesLocal() {
        assertEquals(Route.Cloud, chooseRoute(request.copy(privacy = PrivacyMode.CLOUD_ONLY),
            model, true, allEligible))
    }

    @Test fun offlineCloudAllowedReturnsStableNetworkFailureIfLocalCannotRun() {
        assertEquals(Route.Unavailable("network_unavailable"),
            chooseRoute(request, model, false, allEligible.copy(modelPresent = false)))
    }

    @Test fun eachIndependentEligibilityGateFailsClosedForLocalOnly() {
        val localOnly = request.copy(privacy = PrivacyMode.LOCAL_ONLY)
        val failures = listOf<Eligibility.() -> Eligibility>(
            { copy(featureEnabled = false) }, { copy(consentGranted = false) },
            { copy(licenseAllowed = false) }, { copy(modelVerified = false) },
            { copy(modelPresent = false) }, { copy(compatible = false) },
            { copy(enoughMemory = false) }, { copy(acceleratorSupported = false) },
            { copy(thermalOkay = false) }, { copy(batteryOkay = false) },
        )
        failures.forEach { mutate ->
            assertEquals(Route.Unavailable("local_inference_unavailable"),
                chooseRoute(localOnly, model, true, mutate(allEligible)))
        }
    }

    @Test fun fakeRuntimeHasNoNativeOrNetworkDependency() = runTest {
        val runtime = FakeRuntime()
        runtime.inspect()
        runtime.open(model)
        assertEquals(1, runtime.opens)
    }
}
