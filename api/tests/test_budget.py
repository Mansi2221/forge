import pytest

from app.core.budget import PRICING, BudgetExceededError, TokenBudget


def test_record_tracks_tokens_and_cost():
    b = TokenBudget(max_cost_usd=10.0, max_tokens=1_000_000)
    b.record("claude-sonnet-5-5", input_tokens=1000, output_tokens=500)

    expected_cost = 1000 * PRICING["claude-sonnet-5-5"]["input"] + 500 * PRICING["claude-sonnet-5-5"]["output"]
    assert b.total_input_tokens == 1000
    assert b.total_output_tokens == 500
    assert b.call_count == 1
    assert abs(b.total_cost_usd - expected_cost) < 1e-9


def test_record_unknown_model_uses_fallback_pricing():
    b = TokenBudget()
    b.record("not-a-real-model", input_tokens=1_000_000, output_tokens=0)
    # Fallback matches sonnet input pricing: $3 / 1M tokens
    assert abs(b.total_cost_usd - 3.0) < 1e-9


def test_check_budget_raises_on_cost_cap():
    b = TokenBudget(max_cost_usd=0.01, max_tokens=1_000_000)
    b.record("claude-sonnet-5-5", input_tokens=100_000, output_tokens=0)
    with pytest.raises(BudgetExceededError, match="Cost cap exceeded"):
        b.check_budget()


def test_check_budget_raises_on_token_cap():
    b = TokenBudget(max_cost_usd=1_000.0, max_tokens=1000)
    b.record("claude-haiku-5-5", input_tokens=600, output_tokens=500)
    with pytest.raises(BudgetExceededError, match="Token cap exceeded"):
        b.check_budget()


def test_stats_reports_remaining_budget():
    b = TokenBudget(max_cost_usd=5.0, max_tokens=1_000_000)
    b.record("claude-haiku-5-5", input_tokens=1_000_000, output_tokens=0)
    stats = b.stats()
    assert stats["total_tokens"] == 1_000_000
    assert stats["call_count"] == 1
    assert stats["budget_remaining_usd"] == round(5.0 - 0.25, 4)


def test_check_budget_passes_under_caps():
    b = TokenBudget(max_cost_usd=100.0, max_tokens=1_000_000)
    b.record("claude-haiku-5-5", input_tokens=100, output_tokens=100)
    b.check_budget()  # should not raise
