"""Provider-neutral, deterministic policy helpers; no provider/network dependencies."""
from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_CEILING

RETRYABLE = frozenset({"connect_timeout", "rate_limited", "selected_5xx"})
NON_RETRYABLE = frozenset({"invalid_request", "unauthenticated", "forbidden", "quota_exceeded", "spend_limit_exceeded", "content_policy", "cancelled"})


def should_retry(*, failure_class: str, attempts_used: int, max_attempts: int, deadline_remaining_ms: int, response_committed: bool, cancelled: bool) -> bool:
    """Return whether one more try is allowed; max_attempts includes first dispatch."""
    if cancelled or response_committed or failure_class in NON_RETRYABLE:
        return False
    return failure_class in RETRYABLE and attempts_used < max_attempts and deadline_remaining_ms > 0


def may_fallback(*, failure_class: str, fallbacks_used: int, max_fallbacks: int, response_committed: bool, policy_check_passed: bool, reservation_available: bool) -> bool:
    """Fallback requires a transient fault and must pass the same policy/budget checks."""
    return (
        failure_class in RETRYABLE
        and fallbacks_used < max_fallbacks
        and not response_committed
        and policy_check_passed
        and reservation_available
    )


def worst_case_reservation_usd(*, attempts: int, input_tokens: int, output_tokens_per_attempt: int,
                                input_usd_per_million: str, output_usd_per_million: str,
                                safety_margin: str = "1.20") -> Decimal:
    """Reserve every permitted attempt at its ceiling plus margin; caller uses max across candidate deployments.

    Prices must be known, nonnegative decimal strings. This is a reservation bound only if provider pricing
    and token limits are authoritative; otherwise the caller must fail closed or use provider hard caps.
    """
    if not isinstance(attempts, int) or attempts < 1 or attempts > 3:
        raise ValueError("attempts must be between 1 and 3")
    if input_tokens < 0 or output_tokens_per_attempt < 0:
        raise ValueError("token ceilings must be nonnegative")
    try:
        inp, out, margin = map(Decimal, (input_usd_per_million, output_usd_per_million, safety_margin))
    except InvalidOperation as exc:
        raise ValueError("prices and safety margin must be valid decimal strings") from exc
    if not all(value.is_finite() for value in (inp, out, margin)):
        raise ValueError("prices and safety margin must be finite")
    if inp < 0 or out < 0 or margin < 1:
        raise ValueError("prices must be nonnegative and safety_margin >= 1")
    per_attempt = (Decimal(input_tokens) * inp + Decimal(output_tokens_per_attempt) * out) / Decimal(1_000_000)
    amount = per_attempt * attempts * margin
    return amount.quantize(Decimal("0.000001"), rounding=ROUND_CEILING)
