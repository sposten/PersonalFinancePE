#!/usr/bin/env python3
"""Exact financial verification script for:
The "Pro Enough" Guide to Personal Finance & Wealth Building

Runs all worked examples, 2026 federal tax calculations, debt payoff simulations,
compound growth curves, fee-drag comparisons, car/mortgage math, and Alex's
10-year Smart Wealth Blueprint so every number in the guide and SVG figures
matches to the dollar.

Run:
    python3 code/verify_finance_math.py
"""
from __future__ import annotations

import math

# =============================================================================
# 1. 2026 US FEDERAL TAX BRACKETS & PAYCHECK CALCULATIONS
# =============================================================================

STD_DEDUCTION_2026 = {
    "single": 16_100,
    "mfj": 32_200,
    "hoh": 24_150,
}

BRACKETS_2026_SINGLE = [
    (12_400, 0.10),
    (50_400, 0.12),
    (105_700, 0.22),
    (201_775, 0.24),
    (256_225, 0.32),
    (640_600, 0.35),
    (float("inf"), 0.37),
]

BRACKETS_2026_MFJ = [
    (24_800, 0.10),
    (100_800, 0.12),
    (211_400, 0.22),
    (403_550, 0.24),
    (512_450, 0.32),
    (768_600, 0.35),
    (float("inf"), 0.37),
]

SS_WAGE_BASE_2026 = 184_500
SS_RATE = 0.062
MEDICARE_RATE = 0.0145


def federal_income_tax(gross: float, pre_tax: float = 0.0, status: str = "single") -> dict:
    """Compute 2026 federal income tax using standard deduction and brackets."""
    std = STD_DEDUCTION_2026[status]
    brackets = BRACKETS_2026_SINGLE if status == "single" else BRACKETS_2026_MFJ
    agi = max(0.0, gross - pre_tax)
    taxable = max(0.0, agi - std)

    tax = 0.0
    prev = 0.0
    marginal = 0.10
    slices = []
    for upper, rate in brackets:
        if taxable <= prev:
            break
        amt = min(taxable, upper) - prev
        slice_tax = amt * rate
        tax += slice_tax
        marginal = rate
        slices.append((prev, min(taxable, upper), rate, amt, slice_tax))
        prev = upper

    effective_gross = (tax / gross * 100.0) if gross > 0 else 0.0
    effective_taxable = (tax / taxable * 100.0) if taxable > 0 else 0.0
    return {
        "gross": gross,
        "pre_tax": pre_tax,
        "agi": agi,
        "std_deduction": std,
        "taxable": taxable,
        "tax": tax,
        "marginal_rate": marginal * 100.0,
        "effective_gross_pct": effective_gross,
        "effective_taxable_pct": effective_taxable,
        "slices": slices,
    }


def fica_tax(gross: float, status: str = "single") -> dict:
    ss = min(gross, SS_WAGE_BASE_2026) * SS_RATE
    med = gross * MEDICARE_RATE
    add_thresh = 200_000 if status == "single" else 250_000
    add_med = max(0.0, gross - add_thresh) * 0.009
    return {"ss": ss, "medicare": med + add_med, "total": ss + med + add_med}


# =============================================================================
# 2. LOAN / DEBT PAYOFF SIMULATIONS
# =============================================================================


def monthly_payment(principal: float, annual_rate: float, months: int) -> float:
    r = annual_rate / 12.0
    if r == 0:
        return principal / months
    return principal * (r * (1 + r) ** months) / ((1 + r) ** months - 1)


def simulate_debt_payoff(debts: list[dict], extra_monthly: float, strategy: str = "avalanche") -> dict:
    """Simulate monthly payoff under 'avalanche' (highest APR first) or 'snowball' (smallest balance first).
    Each debt dict: {'name': str, 'balance': float, 'apr': float, 'min_pay': float}
    Total monthly budget stays fixed at sum(min_pay) + extra_monthly (rollover method).
    """
    state = [dict(d) for d in debts]
    total_budget = sum(d["min_pay"] for d in state) + extra_monthly
    month = 0
    total_interest = 0.0
    history = [(0, sum(d["balance"] for d in state))]
    payoff_months = {}

    while any(d["balance"] > 0.005 for d in state) and month < 600:
        month += 1
        # 1. Accrue monthly interest
        for d in state:
            if d["balance"] > 0.005:
                interest = d["balance"] * (d["apr"] / 12.0)
                d["balance"] += interest
                total_interest += interest

        # 2. Pay minimums on all active debts
        remaining_budget = total_budget
        for d in state:
            if d["balance"] > 0.005:
                pay = min(d["balance"], d["min_pay"])
                d["balance"] -= pay
                remaining_budget -= pay
                if d["balance"] <= 0.005 and d["name"] not in payoff_months:
                    d["balance"] = 0.0
                    payoff_months[d["name"]] = month

        # 3. Direct remaining budget to target debt(s)
        while remaining_budget > 0.005 and any(d["balance"] > 0.005 for d in state):
            active = [d for d in state if d["balance"] > 0.005]
            if strategy == "avalanche":
                active.sort(key=lambda x: (-x["apr"], x["balance"]))
            elif strategy == "snowball":
                active.sort(key=lambda x: (x["balance"], -x["apr"]))
            else:
                raise ValueError(f"Unknown strategy: {strategy}")
            target = active[0]
            pay = min(target["balance"], remaining_budget)
            target["balance"] -= pay
            remaining_budget -= pay
            if target["balance"] <= 0.005:
                target["balance"] = 0.0
                if target["name"] not in payoff_months:
                    payoff_months[target["name"]] = month

        history.append((month, sum(d["balance"] for d in state)))

    return {
        "strategy": strategy,
        "months": month,
        "total_interest": total_interest,
        "payoff_months": payoff_months,
        "history": history,
    }


# =============================================================================
# 3. COMPOUND GROWTH & FEE DRAG
# =============================================================================


def fv_monthly(pmt: float, annual_rate: float, years: int, pv: float = 0.0) -> float:
    """Future value with monthly compounding, contributions at end of each month."""
    r = annual_rate / 12.0
    n = years * 12
    if r == 0:
        return pv + pmt * n
    return pv * (1 + r) ** n + pmt * (((1 + r) ** n - 1) / r)


def growth_series(pmt: float, annual_rate: float, years: int, pv: float = 0.0) -> list[tuple[int, float, float]]:
    """Return list of (year, balance, total_contributed)."""
    r = annual_rate / 12.0
    bal = pv
    contrib = pv
    out = [(0, bal, contrib)]
    for yr in range(1, years + 1):
        for _ in range(12):
            bal = bal * (1 + r) + pmt
            contrib += pmt
        out.append((yr, bal, contrib))
    return out


# =============================================================================
# 4. ALEX'S 10-YEAR SMART WEALTH BLUEPRINT (PART 5)
# =============================================================================


def simulate_alex_10yr() -> list[dict]:
    """Deterministic year-by-year model for Alex (Years 0 to 10).
    Assumptions:
    - Real (inflation-adjusted) market return on invested accounts: 7.0% / yr
      (monthly compounding ~0.5833%/mo) for clean, purchasing-power-consistent numbers.
    - HYSA interest on emergency cash: ~4.0% nominal / ~1.5% real; to keep emergency cash
      clean and conservative, we hold emergency fund at target real balances and sweep excess.
    - Year 0 (Graduation Day):
        Salary: $52,000 (just hired)
        Checking/Cash: $900
        Credit Card: $4,200 at 24.0% APR
        Student Loan: $18,000 at 5.5% APR (10-yr std payment ~$195/mo)
        Investments: $0
        Net Worth: -$21,300
    """
    # Exact annual schedule of Alex's career & savings decisions:
    # (year, salary, 401k_emp, 401k_match, roth_ira, hsa, taxable, ef_target, cc_extra_note, sl_pay_annual)
    # All returns computed with monthly contributions at 7.0% real annual return (compounded monthly).
    r_inv = 0.07 / 12.0
    r_cc = 0.24 / 12.0
    r_sl = 0.055 / 12.0

    cash = 900.0
    cc = 4_200.0
    sl = 18_000.0
    inv_401k = 0.0
    inv_roth = 0.0
    inv_hsa = 0.0
    inv_tax = 0.0

    rows = [
        {
            "year": 0,
            "age": 22,
            "salary": 52_000,
            "cash": cash,
            "inv_401k": inv_401k,
            "inv_roth": inv_roth,
            "inv_hsa": inv_hsa,
            "inv_tax": inv_tax,
            "invested": 0.0,
            "cc": cc,
            "sl": sl,
            "debt": cc + sl,
            "net_worth": cash - (cc + sl),
            "milestone": "Graduation Day (starting balance sheet)",
        }
    ]

    # Year-by-year plan (monthly cash flows in real 2026 dollars)
    plan = [
        # yr, age, salary, cash_add_mo, cc_pay_mo, sl_pay_mo, k401_emp_mo, k401_match_mo, roth_mo, hsa_mo, tax_mo, milestone
        (1, 23, 52_000, 125.0, 410.0, 195.0, 173.33, 173.33, 0.0, 0.0, 0.0, "Starter buffer ($2,400), full 4% 401(k) match, CC crushed in 12 mo"),
        (2, 24, 56_000, 400.0, 0.0, 220.0, 233.33, 186.67, 250.0, 0.0, 0.0, "Build HYSA toward 4-mo EF ($7,200), open Roth IRA"),
        (3, 25, 62_000, 300.0, 0.0, 250.0, 310.00, 206.67, 450.0, 150.0, 0.0, "Full 4-mo EF ($10,800), open HSA, capture raise"),
        (4, 26, 68_000, 100.0, 0.0, 300.0, 453.33, 226.67, 550.0, 200.0, 0.0, "Rent vs. Buy analysis: keeps renting, invests difference"),
        (5, 27, 74_000, 100.0, 0.0, 350.0, 555.00, 246.67, 625.0, 250.0, 150.0, "Maxes Roth IRA ($7,500/yr), starts taxable brokerage"),
        (6, 28, 78_000, 0.0, 0.0, 400.0, 650.00, 260.00, 625.0, 300.0, 250.0, "Student loan balance drops under $4k, net worth passes $100k"),
        (7, 29, 84_000, 100.0, 0.0, 350.0, 840.00, 280.00, 625.0, 366.67, 350.0, "Student loan PAID OFF mid-year; HSA maxed ($4,400/yr)"),
        (8, 30, 88_000, 100.0, 0.0, 0.0, 1026.67, 293.33, 625.0, 366.67, 500.0, "Debt-free! 14% 401(k) + Roth + HSA + taxable acceleration"),
        (9, 31, 92_000, 100.0, 0.0, 0.0, 1226.67, 306.67, 625.0, 366.67, 550.0, "Annual rebalance, term-life/disability & beneficiary checkup"),
        (10, 32, 96_000, 100.0, 0.0, 0.0, 1440.00, 320.00, 625.0, 366.67, 600.0, "Year 10 milestone: strong 6-figure portfolio & Coast FI check"),
    ]

    for (yr, age, sal, cash_add_mo, cc_pay_mo, sl_pay_mo, k401_emp_mo, k401_match_mo, roth_mo, hsa_mo, tax_mo, milestone) in plan:
        for _ in range(12):
            # Cash grows slightly or receives monthly deposits (real return ~1.0%/yr on HYSA after inflation)
            cash = cash * (1 + 0.01 / 12.0) + cash_add_mo

            # Credit card
            if cc > 0.005:
                cc = cc * (1 + r_cc)
                pay = min(cc, cc_pay_mo)
                cc -= pay
                if cc < 0.01:
                    cc = 0.0

            # Student loan
            if sl > 0.005:
                sl = sl * (1 + r_sl)
                pay = min(sl, sl_pay_mo)
                sl -= pay
                if sl < 0.01:
                    sl = 0.0

            # Invested accounts grow at 7.0% real annual return (compounded monthly)
            inv_401k = inv_401k * (1 + r_inv) + k401_emp_mo + k401_match_mo
            inv_roth = inv_roth * (1 + r_inv) + roth_mo
            inv_hsa = inv_hsa * (1 + r_inv) + hsa_mo
            inv_tax = inv_tax * (1 + r_inv) + tax_mo

        invested = inv_401k + inv_roth + inv_hsa + inv_tax
        debt = cc + sl
        nw = cash + invested - debt
        rows.append(
            {
                "year": yr,
                "age": age,
                "salary": sal,
                "cash": cash,
                "inv_401k": inv_401k,
                "inv_roth": inv_roth,
                "inv_hsa": inv_hsa,
                "inv_tax": inv_tax,
                "invested": invested,
                "cc": cc,
                "sl": sl,
                "debt": debt,
                "net_worth": nw,
                "milestone": milestone,
            }
        )

    return rows


def main() -> None:
    print("=" * 76)
    print("1. 2026 FEDERAL INCOME TAX & RAISE MYTH VERIFICATION (SINGLE FILER)")
    print("=" * 76)
    for gross in [52_000, 65_000, 68_000, 70_000, 80_000, 100_000]:
        res = federal_income_tax(gross, status="single")
        f = fica_tax(gross, status="single")
        net_fed_fica = gross - res["tax"] - f["total"]
        print(
            f"Gross ${gross:>7,} | Taxable ${res['taxable']:>7,.0f} | Fed Tax ${res['tax']:>8,.2f} "
            f"| Marginal {res['marginal_rate']:4.0f}% | Eff {res['effective_gross_pct']:5.2f}% "
            f"| FICA ${f['total']:>7,.2f} | Post-Fed/FICA ${net_fed_fica:>8,.2f}"
        )

    # Specifically illustrate crossing from 12% to 22% bracket:
    # 12% bracket tops out at taxable = $50,400 -> Gross = $50,400 + $16,100 = $66,500
    t_before = federal_income_tax(65_000, status="single")
    t_after = federal_income_tax(70_000, status="single")
    print(f"\nRaise example ($65,000 -> $70,000, crossing $66,500 gross threshold into 22%):")
    print(f"  Tax at $65,000: ${t_before['tax']:,.2f} (marginal {t_before['marginal_rate']:.0f}%, eff {t_before['effective_gross_pct']:.2f}%)")
    print(f"  Tax at $70,000: ${t_after['tax']:,.2f} (marginal {t_after['marginal_rate']:.0f}%, eff {t_after['effective_gross_pct']:.2f}%)")
    extra_tax = t_after["tax"] - t_before["tax"]
    print(f"  Extra federal tax on $5,000 raise: ${extra_tax:,.2f} -> You KEEP ${5000 - extra_tax:,.2f} (before FICA/state)!")

    # Sample pay stub: $62,000 gross, biweekly (26 paychecks), 6% pre-tax 401(k), $75/paycheck health, $50/paycheck HSA
    gross_yr = 62_000
    gross_bw = gross_yr / 26
    k401_bw = gross_bw * 0.06
    health_bw = 75.0
    hsa_bw = 50.0
    pretax_yr = (k401_bw + health_bw + hsa_bw) * 26
    fed_res = federal_income_tax(gross_yr, pre_tax=pretax_yr, status="single")
    fed_bw = fed_res["tax"] / 26
    # Note: Section 125 health + HSA are also FICA-exempt; 401(k) is subject to FICA
    fica_wages_bw = gross_bw - health_bw - hsa_bw
    ss_bw = fica_wages_bw * 0.062
    med_bw = fica_wages_bw * 0.0145
    state_bw = (gross_yr - pretax_yr) * 0.045 / 26
    net_bw = gross_bw - k401_bw - health_bw - hsa_bw - fed_bw - ss_bw - med_bw - state_bw
    print(f"\nSample Biweekly Pay Stub ($62,000/yr, 6% 401k, $75 health, $50 HSA, ~4.5% state):")
    print(f"  Gross: ${gross_bw:,.2f} | 401k: -${k401_bw:,.2f} | Health: -${health_bw:,.2f} | HSA: -${hsa_bw:,.2f}")
    print(f"  Fed: -${fed_bw:,.2f} | SS: -${ss_bw:,.2f} | Med: -${med_bw:,.2f} | State: -${state_bw:,.2f} | Net: ${net_bw:,.2f}")

    print("\n" + "=" * 76)
    print("2. DEBT AVALANCHE VS. SNOWBALL (3-DEBT EXAMPLE)")
    print("=" * 76)
    debts = [
        {"name": "Personal Loan", "balance": 2_200.0, "apr": 0.06, "min_pay": 75.0},
        {"name": "Store Card", "balance": 4_000.0, "apr": 0.21, "min_pay": 100.0},
        {"name": "Main Credit Card", "balance": 7_800.0, "apr": 0.26, "min_pay": 200.0},
    ]
    extra = 325.0  # Total budget = 375 + 325 = $700/mo
    av = simulate_debt_payoff(debts, extra, "avalanche")
    sn = simulate_debt_payoff(debts, extra, "snowball")
    print(f"Total starting debt: ${sum(d['balance'] for d in debts):,.2f} | Total monthly payment: $700")
    print(f"Avalanche: {av['months']} months | Total interest: ${av['total_interest']:,.2f} | Payoffs: {av['payoff_months']}")
    print(f"Snowball:  {sn['months']} months | Total interest: ${sn['total_interest']:,.2f} | Payoffs: {sn['payoff_months']}")
    print(f"Avalanche saves: ${sn['total_interest'] - av['total_interest']:,.2f} in interest")

    # Credit card minimum payment trap: $4,200 at 24% APR
    # Compare paying $105/mo (2.5% fixed) vs $410/mo
    cc_min_res = simulate_debt_payoff([{"name": "CC", "balance": 4_200.0, "apr": 0.24, "min_pay": 105.0}], 0.0)
    cc_fast_res = simulate_debt_payoff([{"name": "CC", "balance": 4_200.0, "apr": 0.24, "min_pay": 410.0}], 0.0)
    print(f"\nCredit Card Trap ($4,200 at 24% APR):")
    print(f"  Paying $105/mo: {cc_min_res['months']} months ({cc_min_res['months']/12:.1f} yrs), interest = ${cc_min_res['total_interest']:,.2f}")
    print(f"  Paying $410/mo: {cc_fast_res['months']} months, interest = ${cc_fast_res['total_interest']:,.2f}")

    print("\n" + "=" * 76)
    print("3. CAR LOAN MATH ($30,000 FINANCED AT 7.5% APR)")
    print("=" * 76)
    for term in [36, 60, 72, 84]:
        p = monthly_payment(30_000, 0.075, term)
        tot = p * term
        print(f"  {term} mo: ${p:,.2f}/mo | Total paid ${tot:,.2f} | Interest ${tot - 30_000:,.2f}")
    # Compare $16,000 reliable used car (36 mo @ 7.5%) vs $35,000 new car (72 mo @ 7.5%)
    p_used = monthly_payment(16_000, 0.075, 36)
    p_new = monthly_payment(35_000, 0.075, 72)
    print(f"  Used $16k (36 mo): ${p_used:,.2f}/mo, interest ${p_used*36 - 16_000:,.2f}")
    print(f"  New  $35k (72 mo): ${p_new:,.2f}/mo, interest ${p_new*72 - 35_000:,.2f}")

    print("\n" + "=" * 76)
    print("4. COMPOUND GROWTH: AGE 25 VS AGE 35 ($500/MO AT 7% REAL RETURN)")
    print("=" * 76)
    early = growth_series(500.0, 0.07, 40)  # Age 25 -> 65
    late = growth_series(500.0, 0.07, 30)   # Age 35 -> 65
    print(f"  Start at 25 (40 yrs): Contributed ${early[-1][2]:,.0f} -> Final ${early[-1][1]:,.0f} (Growth: ${early[-1][1]-early[-1][2]:,.0f})")
    print(f"  Start at 35 (30 yrs): Contributed ${late[-1][2]:,.0f} -> Final ${late[-1][1]:,.0f} (Growth: ${late[-1][1]-late[-1][2]:,.0f})")
    print(f"  10-year head start advantage: ${early[-1][1] - late[-1][1]:,.0f} for only $60,000 more contributed!")
    # What if 25-year-old stops contributing at 35 (only 10 years, $60k total) and lets it compound 30 more years?
    stop_at_35 = early[10][1] * ((1 + 0.07 / 12.0) ** (30 * 12))
    print(f"  Start at 25, STOP at 35 ($60k contributed, 0 after): at 65 = ${stop_at_35:,.0f}!")

    print("\n" + "=" * 76)
    print("5. FEE DRAG OVER 30 YEARS ($500/MO, 7.0% GROSS REAL RETURN)")
    print("=" * 76)
    low_fee = fv_monthly(500.0, 0.07 - 0.0005, 30)   # 6.95% net
    high_fee = fv_monthly(500.0, 0.07 - 0.0100, 30)  # 6.00% net
    very_high = fv_monthly(500.0, 0.07 - 0.0150, 30) # 5.50% net
    print(f"  0.05% index fund (6.95% net): ${low_fee:,.0f}")
    print(f"  1.00% active/AUM (6.00% net): ${high_fee:,.0f} (Lost to 0.95% extra fee: ${low_fee - high_fee:,.0f}, {(low_fee-high_fee)/low_fee*100:.1f}% of final wealth!)")
    print(f"  1.50% layered fee (5.50% net): ${very_high:,.0f} (Lost vs 0.05%: ${low_fee - very_high:,.0f})")

    print("\n" + "=" * 76)
    print("6. RENT VS. BUY EXAMPLE ($380,000 HOME, 10% DOWN vs $2,000/MO RENT)")
    print("=" * 76)
    home_price = 380_000
    down = 38_000
    loan = home_price - down
    pi = monthly_payment(loan, 0.065, 360)
    prop_tax = home_price * 0.012 / 12.0
    ins = 165.0
    pmi = loan * 0.007 / 12.0
    maint = home_price * 0.01 / 12.0
    total_own = pi + prop_tax + ins + pmi + maint
    print(f"  Loan: ${loan:,} @ 6.5% (30yr) -> P&I: ${pi:,.2f}/mo")
    print(f"  Prop tax (1.2%): ${prop_tax:,.2f} | Ins: ${ins:,.2f} | PMI (0.7%): ${pmi:,.2f} | Maint (1%): ${maint:,.2f}")
    print(f"  True monthly owning cost: ${total_own:,.2f}/mo vs Rent $2,000/mo (Difference: ${total_own - 2000:,.2f}/mo)")
    closing_buy = home_price * 0.03
    print(f"  Upfront cash needed (10% down + 3% closing): ${down + closing_buy:,.0f}")

    print("\n" + "=" * 76)
    print("7. ALEX'S 10-YEAR SMART WEALTH BLUEPRINT")
    print("=" * 76)
    rows = simulate_alex_10yr()
    print(f"{'Yr':>2} {'Age':>3} {'Salary':>8} {'Cash':>8} {'401(k)':>9} {'Roth':>8} {'HSA':>8} {'Taxable':>8} {'Invested':>9} {'Debt':>8} {'Net Worth':>10}")
    for r in rows:
        print(
            f"{r['year']:>2} {r['age']:>3} ${r['salary']:>7,} ${r['cash']:>7,.0f} "
            f"${r['inv_401k']:>8,.0f} ${r['inv_roth']:>7,.0f} ${r['inv_hsa']:>7,.0f} "
            f"${r['inv_tax']:>7,.0f} ${r['invested']:>8,.0f} ${r['debt']:>7,.0f} ${r['net_worth']:>9,.0f}"
        )

    yr10_inv = rows[-1]["invested"]
    coast_65 = yr10_inv * ((1 + 0.07 / 12.0) ** ((65 - 32) * 12))
    print(f"\nAlex Year 10 Invested Assets (age 32): ${yr10_inv:,.0f}")
    print(f"  If Alex NEVER invests another dollar, at 7% real return to age 65 (33 yrs): ${coast_65:,.0f}")
    print(f"  4% safe withdrawal rate on Coast FI portfolio: ${coast_65 * 0.04:,.0f}/year (${coast_65 * 0.04 / 12:,.0f}/mo) in today's dollars!")


if __name__ == "__main__":
    main()
