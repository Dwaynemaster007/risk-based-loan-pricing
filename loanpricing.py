"""Risk-based loan pricing: the minimum rate needed to cover funding, expected loss,
operating cost and a required return on capital. All inputs are assumptions you supply."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LoanAssumptions:
    funding_cost: float       # annual cost of funds, e.g. 0.065
    pd: float                 # 1-year probability of default, e.g. 0.03
    lgd: float                # loss given default, e.g. 0.45
    opex: float               # annual operating cost as % of balance, e.g. 0.012
    capital_ratio: float      # equity held as % of balance, e.g. 0.10
    cost_of_equity: float     # required return on that equity, e.g. 0.16
    fee_income: float = 0.0   # annual fee income as % of balance


def expected_loss(a: LoanAssumptions) -> float:
    return a.pd * a.lgd


def breakeven_rate(a: LoanAssumptions) -> float:
    """Rate that covers funding, expected loss and opex, net of fees (zero economic profit before capital charge)."""
    return a.funding_cost + expected_loss(a) + a.opex - a.fee_income


def required_rate(a: LoanAssumptions) -> float:
    """Rate that also earns the cost of equity on the capital held.

    Capital is treated as funding itself: the equity share earns cost_of_equity instead of funding_cost.
    """
    equity_premium = a.capital_ratio * (a.cost_of_equity - a.funding_cost)
    return breakeven_rate(a) + equity_premium


def raroc(a: LoanAssumptions, rate: float) -> float:
    """Risk-adjusted return on capital at a given customer rate."""
    income = rate + a.fee_income
    debt_share = 1 - a.capital_ratio
    profit = income - a.funding_cost * debt_share - expected_loss(a) - a.opex
    return profit / a.capital_ratio


def sensitivity(a: LoanAssumptions, pds):
    """Required rate for a range of default probabilities (list of (pd, rate))."""
    out = []
    for p in pds:
        b = LoanAssumptions(**{**a.__dict__, "pd": p})
        out.append((p, required_rate(b)))
    return out
