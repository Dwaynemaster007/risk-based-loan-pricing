"""Illustrative run. Every number here is a made-up assumption, not real bank data."""
from loanpricing import LoanAssumptions, breakeven_rate, raroc, required_rate, sensitivity

a = LoanAssumptions(funding_cost=0.065, pd=0.03, lgd=0.45, opex=0.012,
                    capital_ratio=0.10, cost_of_equity=0.16, fee_income=0.004)
print(f"Break-even rate : {breakeven_rate(a):.2%}")
print(f"Required rate   : {required_rate(a):.2%}")
print(f"RAROC at 11.5%  : {raroc(a, 0.115):.1%}")
print("\nRequired rate by probability of default")
for pd_, rate in sensitivity(a, [0.01, 0.02, 0.03, 0.05, 0.08]):
    print(f"  PD {pd_:>5.1%} -> {rate:.2%}")
