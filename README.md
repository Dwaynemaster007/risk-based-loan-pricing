# Risk-Based Loan Pricing

A small model for the minimum customer rate on a loan: funding cost, expected loss (PD x LGD), operating cost and a required return on the equity held against it. Includes RAROC and a PD sensitivity table.

I'm Thubelihle Dlamini, a Pricing Analyst and MSc Financial Engineering student. This is a generic teaching model built from textbook ideas.

> **Every number in `example.py` is a made-up assumption.** Nothing here is based on any bank's real data, rates or policies.

## Quick start

```python
from loanpricing import LoanAssumptions, breakeven_rate, required_rate, raroc, sensitivity

a = LoanAssumptions(funding_cost=0.065, pd=0.03, lgd=0.45, opex=0.012,
                    capital_ratio=0.10, cost_of_equity=0.16, fee_income=0.004)

breakeven_rate(a)      # covers funding, expected loss and opex, net of fees
required_rate(a)       # also earns the cost of equity on the capital held
raroc(a, 0.115)        # return on capital at a given customer rate
sensitivity(a, [0.01, 0.03, 0.08])
```

Run `python example.py` for a worked example.

## How it works

- Break-even rate = funding cost + PD x LGD + opex - fee income
- Required rate = break-even + capital ratio x (cost of equity - funding cost)
- RAROC = (rate + fees - funding cost on the debt share - expected loss - opex) / capital ratio

At the required rate, RAROC equals the cost of equity, which the tests verify.

## Tests

```bash
pytest
```

## Limits

One-year horizon, a single flat PD and LGD, no prepayment, no term structure of funding and no tax. A starting point for thinking about pricing, not a production tool.

## Licence

MIT
