import pytest

from loanpricing import LoanAssumptions, breakeven_rate, expected_loss, raroc, required_rate, sensitivity

A = LoanAssumptions(0.065, 0.03, 0.45, 0.012, 0.10, 0.16, 0.004)


def test_expected_loss():
    assert expected_loss(A) == pytest.approx(0.0135)


def test_breakeven():
    assert breakeven_rate(A) == pytest.approx(0.065 + 0.0135 + 0.012 - 0.004)


def test_raroc_equals_cost_of_equity_at_required_rate():
    assert raroc(A, required_rate(A)) == pytest.approx(A.cost_of_equity, abs=1e-12)


def test_rate_increases_with_pd():
    rates = [r for _, r in sensitivity(A, [0.01, 0.03, 0.06])]
    assert rates == sorted(rates)
