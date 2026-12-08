# PersonalFinancePE — The "Pro Enough" Guide to Personal Finance & Wealth Building

A warm, zero-gatekeeping, deeply practical, anti-hype guide to cash flow, debt elimination, 2026 tax-advantaged accounts, low-cost index investing, and long-term wealth building for students, young adults, and families.

## Files in This Repository

- **[`pro-enough-personal-finance-guide.md`](pro-enough-personal-finance-guide.md)** — Full Markdown source (34 sections, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, verified 2026 US tax/account numbers, and hands-on exercises).
- **[`pro-enough-personal-finance-guide.html`](pro-enough-personal-finance-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-personal-finance-guide.pdf`](pro-enough-personal-finance-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/verify_finance_math.py`](code/verify_finance_math.py)** — Pure-Python verification script that computes every tax, debt, compound-growth, fee-drag, rent-vs-buy, and 10-year blueprint number in the guide.

## What's Inside

1. **Part 1: Money Foundations, Cash Flow & Breaking the Paycheck-to-Paycheck Cycle (§1–§6)** — Why boring systems beat high income alone, the three numbers that actually matter (Net Worth, Cash Flow, Savings Rate), budgeting without misery (50/30/20, Zero-Based, Reverse Budgeting), banking & HYSA/T-Bill/FDIC safety, automating payday, and the 8-step Wealth Waterfall.
2. **Part 2: Safety Nets, Credit & Smart Debt Elimination (§7–§12)** — Sizing and parking a 3–6 month emergency fund, credit scores & free credit freezes across Equifax/Experian/TransUnion, using credit cards without paying a cent of interest, Avalanche vs. Snowball payoff math, student loan ROI & federal repayment basics, and avoiding 72–84 month auto loans, BNPL, and predatory lending.
3. **Part 3: Taxes, Paychecks & Tax-Advantaged Accounts (§13–§18)** — Reading every line of a pay stub (FICA & 2026 \$184,500 Social Security wage base), 2026 marginal vs. effective tax brackets (busting the raise myth forever), 401(k)/403(b)/TSP match & \$24,500 limits, Traditional vs. Roth IRA (\$7,500 limit & 2026 phase-outs), the triple-tax-advantaged HSA (\$4,400/\$8,750), and taxable brokerage capital-gains brackets (0%/15%/20%) plus 529 plans.
4. **Part 4: Investing & Compound Wealth the Proven Way (§19–§24)** — Compound growth, inflation & real returns (starting at 25 vs. 35), plain-English asset classes, why low-cost broad index funds beat high-fee active management (SPIVA evidence & the 1% fee drag), Target-Date Funds vs. the Classic Three-Fund Portfolio, asset allocation, rebalancing, DCA & sequence-of-returns risk, and behavioral investing discipline.
5. **Part 5: Running Project — Alex's 10-Year Smart Wealth Blueprint (§25–§30)** — A complete, Python-verified 10-year walkthrough from Graduation Day (-\$21,300 net worth, \$52,000 salary, 24% credit card, 5.5% student loan) through emergency fund, debt freedom, honest rent-vs-buy math, mid-career acceleration, and Year 10 Coast FI analysis (\$317,572 net worth).
6. **Part 6: Big Decisions, Protection & Financial Triage (§31–§34)** — Essential insurance (health, term vs. whole life pitfalls, disability, renters/homeowners, auto liability & umbrella), estate basics, couples & money, career income negotiation, spotting conflicts of interest & finding a fee-only fiduciary, and a calm triage playbook for job loss, medical bills, debt collectors, market crashes, and late starters.
7. **Appendix A:** Personal Finance Cheat Sheet (2026 limits table, Order of Operations checklist, Annual 60-Minute Money Audit, Core Formulas).
8. **Appendix B:** Complete A–Z Glossary of personal finance, tax, debt, insurance, and investing terms.
9. **Appendix C:** Where to Learn More (classic evidence-based books, official IRS/CFPB/SEC/FDIC tools, and Bogleheads resources).
10. **Appendix D:** Worked Answers to the Try It Yourself Problems.

## Build

Verify the math, regenerate the SVG figures, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/verify_finance_math.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/PersonalFinancePE/pro-enough-personal-finance-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-personal-finance-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
