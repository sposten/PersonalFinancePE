#!/usr/bin/env python3
"""Generate 7 clean, print-ready SVG figures for:
The "Pro Enough" Guide to Personal Finance & Wealth Building

Pure Python (zero external dependencies). Imports exact math models from
code/verify_finance_math.py so every plotted point and label matches the guide.

Run:
    python3 figures/make_figures.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "code"))

from verify_finance_math import (  # noqa: E402
    federal_income_tax,
    fv_monthly,
    growth_series,
    simulate_alex_10yr,
    simulate_debt_payoff,
)

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#64748b"
LIGHT_BG = "#f8fafc"
BORDER = "#cbd5e1"
BLUE = "#2563eb"
BLUE_SOFT = "#dbeafe"
GREEN = "#16a34a"
GREEN_SOFT = "#dcfce7"
RED = "#dc2626"
RED_SOFT = "#fee2e2"
AMBER = "#d97706"
AMBER_SOFT = "#fef3c7"
PURPLE = "#7c3aed"
TEAL = "#0d9488"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" fill="{INK}">\n'
        f"  <defs>\n"
        f"    <style>\n"
        f"      text {{ font-family: {FONT}; }}\n"
        f"      .title {{ font-size: 14px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sub {{ font-size: 11px; font-weight: 600; fill: {SLATE}; }}\n"
        f"      .lbl {{ font-size: 11.5px; font-weight: 700; fill: {INK}; }}\n"
        f"      .sm {{ font-size: 10.5px; fill: {SLATE}; }}\n"
        f"      .xs {{ font-size: 10px; fill: {MUTED}; }}\n"
        f"      .axis {{ stroke: {SLATE}; stroke-width: 1.2; }}\n"
        f"      .grid {{ stroke: #e2e8f0; stroke-width: 1; }}\n"
        f"    </style>\n"
        f"{defs}\n"
        f"  </defs>\n"
        f'  <rect width="{w}" height="{h}" fill="#ffffff" rx="8" stroke="{BORDER}" stroke-width="1"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def fig01_wealth_waterfall() -> str:
    """The Smart Order of Operations for Every Dollar (8 prioritized buckets)."""
    w, h = 760, 445
    parts: list[str] = []
    parts.append('<text x="24" y="28" class="title">The Wealth Waterfall: Smart Order of Operations for Every Dollar</text>')
    parts.append('<text x="24" y="45" class="sm">Fill each bucket in order before overflowing into the next. Automate everything from Step 2 onward.</text>')

    steps = [
        ("1", "Core Essentials & Minimums", "Housing, utilities, groceries, transport, insurance, minimum debt payments", "SURVIVAL", SLATE, "#f1f5f9"),
        ("2", "Starter Emergency Buffer ($1,000–$2,000)", "Stops small surprises from landing on a 24% APR credit card", "STABILITY", BLUE, BLUE_SOFT),
        ("3", "Employer 401(k) Match", "Contribute enough to capture 100% of employer match (instant 50%–100% return)", "FREE MONEY", GREEN, GREEN_SOFT),
        ("4", "High-Interest Debt (> 7%–8% APR)", "Credit cards, payday/BNPL loans, high-APR auto or personal loans (Avalanche)", "STOP BLEEDING", RED, RED_SOFT),
        ("5", "Full Emergency Fund (3–6 Months)", "Essential monthly expenses parked in an FDIC/NCUA High-Yield Savings Account", "SAFETY NET", BLUE, BLUE_SOFT),
        ("6", "HSA & Roth / Traditional IRA", "2026 limits: $4,400 self / $8,750 family HSA; $7,500 IRA ($8,600 if 50+)", "TAX SHELTER", GREEN, GREEN_SOFT),
        ("7", "Max Employer 401(k) / 403(b) / TSP", "2026 employee limit: $24,500 (+$8,000 catch-up 50+; +$11,250 ages 60–63)", "ACCELERATE", GREEN, GREEN_SOFT),
        ("8", "Taxable Brokerage, 529 & Near-Term Goals", "Low-cost broad index ETFs, house down payment (HYSA/T-Bills), low-APR debt", "FLEXIBILITY", AMBER, AMBER_SOFT),
    ]

    y0 = 60
    row_h = 40
    gap = 7
    for idx, (num, title, desc, tag, accent, bg) in enumerate(steps):
        y = y0 + idx * (row_h + gap)
        indent = idx * 8
        box_x = 24 + indent
        box_w = 712 - indent

        # Connector arrow from previous step
        if idx > 0:
            ax = box_x + 14
            parts.append(f'<line x1="{ax}" y1="{y - gap}" x2="{ax}" y2="{y - 1}" stroke="{SLATE}" stroke-width="1.5"/>')
            parts.append(f'<polygon points="{ax},{y} {ax-4},{y-5} {ax+4},{y-5}" fill="{SLATE}"/>')

        parts.append(f'<rect x="{box_x}" y="{y}" width="{box_w}" height="{row_h}" rx="6" fill="{bg}" stroke="{accent}" stroke-width="1.3"/>')
        parts.append(f'<circle cx="{box_x + 20}" cy="{y + 20}" r="12" fill="{accent}"/>')
        parts.append(f'<text x="{box_x + 20}" y="{y + 24}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">{num}</text>')
        parts.append(f'<text x="{box_x + 40}" y="{y + 17}" class="lbl">{esc(title)}</text>')
        parts.append(f'<text x="{box_x + 40}" y="{y + 32}" class="xs">{esc(desc)}</text>')

        # Right-hand pill tag
        pill_w = 96
        pill_x = box_x + box_w - pill_w - 8
        parts.append(f'<rect x="{pill_x}" y="{y + 10}" width="{pill_w}" height="20" rx="10" fill="#ffffff" stroke="{accent}" stroke-width="1"/>')
        parts.append(f'<text x="{pill_x + pill_w/2}" y="{y + 23.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{accent}">{esc(tag)}</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig02_marginal_tax_brackets() -> str:
    """2026 Single-Filer Federal Marginal Tax Bracket Staircase for a $70,000 Gross Earner."""
    w, h = 760, 385
    parts: list[str] = []

    res65 = federal_income_tax(65_000, status="single")
    res70 = federal_income_tax(70_000, status="single")
    extra_tax = res70["tax"] - res65["tax"]

    parts.append('<text x="24" y="28" class="title">2026 Federal Tax Brackets (Single Filer): Why a Raise Never Shrinks Take-Home Pay</text>')
    parts.append(
        f'<text x="24" y="45" class="sm">Worked example: $70,000 gross salary (raising from $65,000 to $70,000 crosses into the 22% bracket—only on the top $3,500).</text>'
    )

    # Chart geometry: x = Gross income $0 to $75,000, y = Tax rate 0% to 25%
    x0, y0 = 72, 278
    cw, ch = 435, 195
    max_inc = 75_000
    max_rate = 26.0

    def gx(val: float) -> float:
        return x0 + (val / max_inc) * cw

    def gy(rate: float) -> float:
        return y0 - (rate / max_rate) * ch

    # Gridlines (y = 0, 5, 10, 15, 20, 25%)
    for r in [0, 5, 10, 15, 20, 25]:
        yy = gy(r)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + cw}" y2="{yy:.1f}" class="grid"/>')
        parts.append(f'<text x="{x0 - 8}" y="{yy + 4:.1f}" text-anchor="end" class="xs">{r}%</text>')

    # Slices of $70,000 gross income (in gross dollar coordinates):
    # 0 -> 16,100: 0% (Standard deduction)
    # 16,100 -> 28,500: 10% ($12,400 * 10% = $1,240)
    # 28,500 -> 66,500: 12% ($38,000 * 12% = $4,560)
    # 66,500 -> 70,000: 22% ($3,500 * 22% = $770)
    buckets = [
        (0, 16_100, 0.0, "#e2e8f0", SLATE, "0% Std Ded.", "$0 tax"),
        (16_100, 28_500, 10.0, "#bfdbfe", BLUE, "10% slice", "$1,240"),
        (28_500, 66_500, 12.0, "#93c5fd", BLUE, "12% slice", "$4,560"),
        (66_500, 70_000, 22.0, "#fca5a5", RED, "22%", "$770"),
    ]

    for lo, hi, rate, fill, stroke, lbl, tax_s in buckets:
        bx = gx(lo)
        bw = gx(hi) - bx
        if rate == 0:
            # Draw low hatched/tinted slab at baseline for Standard Deduction
            parts.append(f'<rect x="{bx:.1f}" y="{y0 - 24:.1f}" width="{bw:.1f}" height="24" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
            parts.append(f'<text x="{bx + bw/2:.1f}" y="{y0 - 9:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{SLATE}">0% Std. Ded.</text>')
        else:
            by = gy(rate)
            bh = y0 - by
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')
            if bw > 45:
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by + 18:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{INK}">{lbl}</text>')
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by + 33:.1f}" text-anchor="middle" class="xs" font-weight="600">{tax_s}</text>')
            else:
                # Narrow 22% slice label above bar
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by - 16:.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{RED}">22% ($770)</text>')
                parts.append(f'<text x="{bx + bw/2:.1f}" y="{by - 4:.1f}" text-anchor="middle" class="xs">top $3,500 only</text>')

    # Effective tax rate dashed line (9.39%)
    eff_y = gy(res70["effective_gross_pct"])
    parts.append(f'<line x1="{x0}" y1="{eff_y:.1f}" x2="{gx(70_000):.1f}" y2="{eff_y:.1f}" stroke="{GREEN}" stroke-width="2.2" stroke-dasharray="6,4"/>')
    parts.append(f'<rect x="{x0 + 8}" y="{eff_y - 20:.1f}" width="186" height="17" rx="3" fill="#ffffff" fill-opacity="0.92"/>')
    parts.append(f'<text x="{x0 + 12}" y="{eff_y - 8:.1f}" font-size="10.5" font-weight="700" fill="{GREEN}">Effective Rate: {res70["effective_gross_pct"]:.2f}% ($6,570 total)</text>')

    # Axes & x-axis ticks
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0 + cw}" y2="{y0}" class="axis"/>')
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{gy(25) - 6:.1f}" class="axis"/>')
    for tick, tlbl in [(0, "$0"), (16_100, "$16.1k"), (28_500, "$28.5k"), (50_000, "$50k"), (66_500, "$66.5k"), (70_000, "$70k")]:
        tx = gx(tick)
        parts.append(f'<line x1="{tx:.1f}" y1="{y0}" x2="{tx:.1f}" y2="{y0 + 5}" class="axis"/>')
        dy = 17 if tick != 66_500 else 30
        parts.append(f'<text x="{tx:.1f}" y="{y0 + dy}" text-anchor="middle" class="xs">{tlbl}</text>')
    parts.append(f'<text x="{x0 + cw/2}" y="{y0 + 46}" text-anchor="middle" class="sub">Gross Annual Income (Single Filer, 2026 Standard Deduction = $16,100)</text>')
    parts.append(f'<text x="20" y="{y0 - ch/2}" text-anchor="middle" class="sub" transform="rotate(-90 20 {y0 - ch/2})">Federal Tax Rate</text>')

    # Right-side summary card: The $5,000 Raise Math
    cx, cy, card_w, card_h = 526, 70, 212, 272
    parts.append(f'<rect x="{cx}" y="{cy}" width="{card_w}" height="{card_h}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="{cx + 14}" y="{cy + 24}" class="lbl" fill="{BLUE}">Myth-Buster: A $5,000 Raise</text>')
    parts.append(f'<text x="{cx + 14}" y="{cy + 40}" class="xs">Moving from $65,000 &#8594; $70,000</text>')
    parts.append(f'<line x1="{cx + 14}" y1="{cy + 50}" x2="{cx + card_w - 14}" y2="{cy + 50}" stroke="{BORDER}" stroke-width="1"/>')

    lines = [
        ("At $65,000 gross:", "12% marginal", INK, False),
        ("  Federal tax:", f"${res65['tax']:,.0f} (8.65% eff.)", SLATE, False),
        ("At $70,000 gross:", "22% marginal", RED, False),
        ("  Federal tax:", f"${res70['tax']:,.0f} (9.39% eff.)", SLATE, False),
        ("How the $5,000 raise is taxed:", "", INK, True),
        ("  First $1,500 @ 12%:", "$180", SLATE, False),
        ("  Top $3,500 @ 22%:", "$770", RED, False),
        ("  Total extra fed tax:", f"${extra_tax:,.0f}", INK, True),
    ]
    ly = cy + 69
    for left, right, col, bold in lines:
        fw = "700" if bold else "500"
        parts.append(f'<text x="{cx + 14}" y="{ly}" font-size="10.5" font-weight="{fw}" fill="{col}">{esc(left)}</text>')
        if right:
            parts.append(f'<text x="{cx + card_w - 14}" y="{ly}" text-anchor="end" font-size="10.5" font-weight="700" fill="{col}">{esc(right)}</text>')
        ly += 20

    parts.append(f'<rect x="{cx + 12}" y="{cy + 228}" width="{card_w - 24}" height="32" rx="6" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="1.2"/>')
    parts.append(f'<text x="{cx + card_w/2}" y="{cy + 248}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}">You KEEP +${5000 - extra_tax:,.0f} (pre-FICA)</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig03_avalanche_vs_snowball() -> str:
    """Debt Avalanche vs. Debt Snowball payoff curves & total interest on the 3-debt example."""
    w, h = 760, 385
    parts: list[str] = []

    debts = [
        {"name": "Personal Loan", "balance": 2_200.0, "apr": 0.06, "min_pay": 75.0},
        {"name": "Store Card", "balance": 4_000.0, "apr": 0.21, "min_pay": 100.0},
        {"name": "Main Credit Card", "balance": 7_800.0, "apr": 0.26, "min_pay": 200.0},
    ]
    av = simulate_debt_payoff(debts, 325.0, "avalanche")
    sn = simulate_debt_payoff(debts, 325.0, "snowball")
    saved = sn["total_interest"] - av["total_interest"]

    parts.append('<text x="24" y="28" class="title">Debt Avalanche vs. Debt Snowball: Total Balance &amp; Interest Paid ($14,000 Total Debt, $700/mo Budget)</text>')
    parts.append('<text x="24" y="45" class="sm">Debts: Personal Loan ($2,200 @ 6%), Store Card ($4,000 @ 21%), Main Credit Card ($7,800 @ 26%). Minimums = $375 + $325 extra.</text>')

    # Left chart: Balance over time (months 0 to 27)
    x0, y0, cw, ch = 74, 290, 425, 200
    max_m = 28
    max_b = 15_000.0

    def gx(m: float) -> float:
        return x0 + (m / max_m) * cw

    def gy(b: float) -> float:
        return y0 - (b / max_b) * ch

    for b in [0, 3000, 6000, 9000, 12000, 15000]:
        yy = gy(b)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + cw}" y2="{yy:.1f}" class="grid"/>')
        parts.append(f'<text x="{x0 - 8}" y="{yy + 4:.1f}" text-anchor="end" class="xs">${b//1000}k</text>')

    for m in [0, 6, 12, 18, 24, 28]:
        xx = gx(m)
        parts.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + 5}" class="axis"/>')
        parts.append(f'<text x="{xx:.1f}" y="{y0 + 18}" text-anchor="middle" class="xs">Mo {m}</text>')

    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0 + cw}" y2="{y0}" class="axis"/>')
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - ch}" class="axis"/>')

    sn_pts = " ".join(f"{gx(m):.1f},{gy(b):.1f}" for m, b in sn["history"])
    av_pts = " ".join(f"{gx(m):.1f},{gy(b):.1f}" for m, b in av["history"])
    parts.append(f'<polyline points="{sn_pts}" fill="none" stroke="{AMBER}" stroke-width="2.8" stroke-dasharray="6,3"/>')
    parts.append(f'<polyline points="{av_pts}" fill="none" stroke="{BLUE}" stroke-width="3"/>')

    # Milestone markers
    # Snowball first win at month 6
    m6_bal = sn["history"][6][1]
    parts.append(f'<circle cx="{gx(6):.1f}" cy="{gy(m6_bal):.1f}" r="4.5" fill="{AMBER}" stroke="#ffffff" stroke-width="1.5"/>')
    parts.append(f'<text x="{gx(6) + 8:.1f}" y="{gy(m6_bal) - 10:.1f}" font-size="10" font-weight="700" fill="{AMBER}">Snowball 1st win: Mo 6</text>')
    parts.append(f'<text x="{gx(6) + 8:.1f}" y="{gy(m6_bal) + 2:.1f}" class="xs">(Personal Loan paid)</text>')

    # Avalanche 26% card eliminated month 19
    m19_bal = av["history"][19][1]
    parts.append(f'<circle cx="{gx(19):.1f}" cy="{gy(m19_bal):.1f}" r="4.5" fill="{BLUE}" stroke="#ffffff" stroke-width="1.5"/>')
    parts.append(f'<text x="{gx(19) - 10:.1f}" y="{gy(m19_bal) + 18:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="{BLUE}">Avalanche kills 26% card (Mo 19)</text>')

    # Legend inside chart
    parts.append(f'<rect x="{x0 + 205}" y="{y0 - ch + 8}" width="212" height="44" rx="5" fill="#ffffff" stroke="{BORDER}"/>')
    parts.append(f'<line x1="{x0 + 215}" y1="{y0 - ch + 22}" x2="{x0 + 239}" y2="{y0 - ch + 22}" stroke="{BLUE}" stroke-width="3"/>')
    parts.append(f'<text x="{x0 + 246}" y="{y0 - ch + 26}" font-size="10.5" font-weight="700" fill="{BLUE}">Avalanche (Highest APR first)</text>')
    parts.append(f'<line x1="{x0 + 215}" y1="{y0 - ch + 39}" x2="{x0 + 239}" y2="{y0 - ch + 39}" stroke="{AMBER}" stroke-width="2.8" stroke-dasharray="6,3"/>')
    parts.append(f'<text x="{x0 + 246}" y="{y0 - ch + 43}" font-size="10.5" font-weight="700" fill="{AMBER}">Snowball (Smallest balance)</text>')

    parts.append(f'<text x="{x0 + cw/2}" y="{y0 + 38}" text-anchor="middle" class="sub">Months of Repayment</text>')
    parts.append(f'<text x="20" y="{y0 - ch/2}" text-anchor="middle" class="sub" transform="rotate(-90 20 {y0 - ch/2})">Remaining Total Debt</text>')

    # Right panel: Total Interest Bar Comparison + Takeaway
    rx, ry, rw, rh = 524, 72, 214, 276
    parts.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 24}" text-anchor="middle" class="lbl">Total Interest Paid</text>')

    bar_base = ry + 178
    bar_max_h = 120.0
    max_int = 4_500.0

    # Avalanche bar
    av_h = (av["total_interest"] / max_int) * bar_max_h
    parts.append(f'<rect x="{rx + 30}" y="{bar_base - av_h:.1f}" width="62" height="{av_h:.1f}" rx="4" fill="{BLUE}"/>')
    parts.append(f'<text x="{rx + 61}" y="{bar_base - av_h - 6:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">${av["total_interest"]:,.0f}</text>')
    parts.append(f'<text x="{rx + 61}" y="{bar_base + 16}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Avalanche</text>')
    parts.append(f'<text x="{rx + 61}" y="{bar_base + 29}" text-anchor="middle" class="xs">{av["months"]} months</text>')

    # Snowball bar
    sn_h = (sn["total_interest"] / max_int) * bar_max_h
    parts.append(f'<rect x="{rx + 120}" y="{bar_base - sn_h:.1f}" width="62" height="{sn_h:.1f}" rx="4" fill="{AMBER}"/>')
    parts.append(f'<text x="{rx + 151}" y="{bar_base - sn_h - 6:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{AMBER}">${sn["total_interest"]:,.0f}</text>')
    parts.append(f'<text x="{rx + 151}" y="{bar_base + 16}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Snowball</text>')
    parts.append(f'<text x="{rx + 151}" y="{bar_base + 29}" text-anchor="middle" class="xs">{sn["months"]} months</text>')

    parts.append(f'<line x1="{rx + 18}" y1="{bar_base}" x2="{rx + rw - 18}" y2="{bar_base}" class="axis"/>')

    # Bottom takeaway badge
    parts.append(f'<rect x="{rx + 12}" y="{ry + 220}" width="{rw - 24}" height="44" rx="6" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="1.2"/>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 238}" text-anchor="middle" font-size="11" font-weight="700" fill="{GREEN}">Avalanche saves ${saved:,.0f}</text>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 254}" text-anchor="middle" class="xs">Snowball wins 1st debt 13 mo sooner</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig04_compound_time_advantage() -> str:
    """Starting at Age 25 vs. Age 35 ($500/mo at 7% real return), showing contributions vs compound growth."""
    w, h = 760, 400
    parts: list[str] = []

    s25 = growth_series(500.0, 0.07, 40)  # ages 25..65
    s35 = growth_series(500.0, 0.07, 30)  # ages 35..65
    end25, c25 = s25[-1][1], s25[-1][2]
    end35, c35 = s35[-1][1], s35[-1][2]
    diff = end25 - end35

    parts.append('<text x="24" y="28" class="title">The Time Advantage: Starting at Age 25 vs. Age 35 ($500/month at 7% Real Return)</text>')
    parts.append('<text x="24" y="45" class="sm">All values in today\'s purchasing power (inflation-adjusted). Notice how compound growth dominates contributions after Year 15.</text>')

    # Left line chart (Ages 25 to 65)
    x0, y0, cw, ch = 78, 304, 435, 224
    min_age, max_age = 25, 65
    max_val = 1_400_000.0

    def gx(age: float) -> float:
        return x0 + ((age - min_age) / (max_age - min_age)) * cw

    def gy(val: float) -> float:
        return y0 - (val / max_val) * ch

    for v in [0, 200_000, 400_000, 600_000, 800_000, 1_000_000, 1_200_000, 1_400_000]:
        yy = gy(v)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + cw}" y2="{yy:.1f}" class="grid"/>')
        lbl = "$0" if v == 0 else (f"${v/1_000_000:.1f}M" if v >= 1_000_000 else f"${v//1000}k")
        parts.append(f'<text x="{x0 - 8}" y="{yy + 4:.1f}" text-anchor="end" class="xs">{lbl}</text>')

    for age in range(25, 66, 5):
        xx = gx(age)
        parts.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + 5}" class="axis"/>')
        parts.append(f'<text x="{xx:.1f}" y="{y0 + 18}" text-anchor="middle" class="xs">{age}</text>')

    # Shaded area under Age 25 contributions
    c25_poly = [(gx(25 + yr), gy(c)) for yr, _, c in s25] + [(gx(65), y0), (gx(25), y0)]
    parts.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in c25_poly)}" fill="#e2e8f0" fill-opacity="0.65"/>')

    # Curves
    pts25 = " ".join(f"{gx(25 + yr):.1f},{gy(val):.1f}" for yr, val, _ in s25)
    pts35 = " ".join(f"{gx(35 + yr):.1f},{gy(val):.1f}" for yr, val, _ in s35)
    pts_c25 = " ".join(f"{gx(25 + yr):.1f},{gy(c):.1f}" for yr, _, c in s25)

    parts.append(f'<polyline points="{pts_c25}" fill="none" stroke="{SLATE}" stroke-width="1.8" stroke-dasharray="4,3"/>')
    parts.append(f'<polyline points="{pts35}" fill="none" stroke="{AMBER}" stroke-width="2.8"/>')
    parts.append(f'<polyline points="{pts25}" fill="none" stroke="{GREEN}" stroke-width="3.2"/>')

    # Endpoints
    parts.append(f'<circle cx="{gx(65):.1f}" cy="{gy(end25):.1f}" r="4.5" fill="{GREEN}"/>')
    parts.append(f'<circle cx="{gx(65):.1f}" cy="{gy(end35):.1f}" r="4.5" fill="{AMBER}"/>')

    # Direct curve labels
    parts.append(f'<text x="{gx(53):.1f}" y="{gy(960_000):.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{GREEN}">Start at Age 25</text>')
    parts.append(f'<text x="{gx(53):.1f}" y="{gy(875_000):.1f}" text-anchor="end" class="xs">${end25:,.0f} at 65</text>')

    parts.append(f'<text x="{gx(63):.1f}" y="{gy(445_000):.1f}" text-anchor="end" font-size="11" font-weight="700" fill="{AMBER}">Start at Age 35</text>')
    parts.append(f'<text x="{gx(63):.1f}" y="{gy(360_000):.1f}" text-anchor="end" class="xs">${end35:,.0f} at 65</text>')

    parts.append(f'<text x="{gx(63):.1f}" y="{gy(140_000):.1f}" text-anchor="end" class="xs" font-weight="600">Total cash put in ($240k)</text>')

    # Gap bracket at age 65
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0 + cw}" y2="{y0}" class="axis"/>')
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - ch}" class="axis"/>')
    parts.append(f'<text x="{x0 + cw/2}" y="{y0 + 38}" text-anchor="middle" class="sub">Investor Age (Years)</text>')
    parts.append(f'<text x="20" y="{y0 - ch/2}" text-anchor="middle" class="sub" transform="rotate(-90 20 {y0 - ch/2})">Portfolio Value (Real $)</text>')

    # Right panel: Stacked Breakdown Bars (Contributions vs Compound Growth)
    rx, ry, rw, rh = 532, 74, 206, 294
    parts.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 22}" text-anchor="middle" class="lbl">At Age 65: Cash vs. Growth</text>')

    bbase = ry + 206
    bmax_h = 152.0
    bmax_v = 1_400_000.0

    # Bar 1: Start at 25
    h_c25 = (c25 / bmax_v) * bmax_h
    h_g25 = ((end25 - c25) / bmax_v) * bmax_h
    parts.append(f'<rect x="{rx + 28}" y="{bbase - h_c25:.1f}" width="58" height="{h_c25:.1f}" fill="{SLATE}"/>')
    parts.append(f'<rect x="{rx + 28}" y="{bbase - h_c25 - h_g25:.1f}" width="58" height="{h_g25:.1f}" fill="{GREEN}"/>')
    parts.append(f'<text x="{rx + 57}" y="{bbase - h_c25 - h_g25 - 6:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{GREEN}">${end25/1_000_000:.2f}M</text>')
    parts.append(f'<text x="{rx + 57}" y="{bbase + 15}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Age 25</text>')
    parts.append(f'<text x="{rx + 57}" y="{bbase + 27}" text-anchor="middle" class="xs">82% growth</text>')

    # Bar 2: Start at 35
    h_c35 = (c35 / bmax_v) * bmax_h
    h_g35 = ((end35 - c35) / bmax_v) * bmax_h
    parts.append(f'<rect x="{rx + 116}" y="{bbase - h_c35:.1f}" width="58" height="{h_c35:.1f}" fill="{SLATE}"/>')
    parts.append(f'<rect x="{rx + 116}" y="{bbase - h_c35 - h_g35:.1f}" width="58" height="{h_g35:.1f}" fill="{AMBER}"/>')
    parts.append(f'<text x="{rx + 145}" y="{bbase - h_c35 - h_g35 - 6:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{AMBER}">${end35/1000:.0f}k</text>')
    parts.append(f'<text x="{rx + 145}" y="{bbase + 15}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Age 35</text>')
    parts.append(f'<text x="{rx + 145}" y="{bbase + 27}" text-anchor="middle" class="xs">70% growth</text>')

    parts.append(f'<line x1="{rx + 16}" y1="{bbase}" x2="{rx + rw - 16}" y2="{bbase}" class="axis"/>')

    # Legend + punchline
    parts.append(f'<rect x="{rx + 14}" y="{ry + 242}" width="{rw - 28}" height="40" rx="6" fill="{GREEN_SOFT}" stroke="{GREEN}"/>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 258}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{GREEN}">+${diff:,.0f} more wealth</text>')
    parts.append(f'<text x="{rx + rw/2}" y="{ry + 273}" text-anchor="middle" class="xs">from only $60,000 extra saved</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig05_fee_drag_30yr() -> str:
    """The Silent Wealth Killer: 0.05% index fund vs. 1.00% active/advisor fee vs 1.50% layered fee over 30 years."""
    w, h = 760, 380
    parts: list[str] = []

    v05 = fv_monthly(500.0, 0.07 - 0.0005, 30)
    v10 = fv_monthly(500.0, 0.07 - 0.0100, 30)
    v15 = fv_monthly(500.0, 0.07 - 0.0150, 30)
    loss10 = v05 - v10
    loss15 = v05 - v15

    s05 = growth_series(500.0, 0.07 - 0.0005, 30)
    s10 = growth_series(500.0, 0.07 - 0.0100, 30)
    s15 = growth_series(500.0, 0.07 - 0.0150, 30)

    parts.append('<text x="24" y="28" class="title">The Silent Wealth Killer: How a "Small" 1% Annual Fee Compounds Against You</text>')
    parts.append('<text x="24" y="45" class="sm">$500/month invested for 30 years ($180,000 contributed) at 7.0% gross real return before annual fund/advisor fees.</text>')

    # Left: 30-year curves
    x0, y0, cw, ch = 74, 290, 415, 200
    max_v = 650_000.0

    def gx(yr: float) -> float:
        return x0 + (yr / 30.0) * cw

    def gy(val: float) -> float:
        return y0 - (val / max_v) * ch

    for v in [0, 150_000, 300_000, 450_000, 600_000]:
        yy = gy(v)
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + cw}" y2="{yy:.1f}" class="grid"/>')
        parts.append(f'<text x="{x0 - 8}" y="{yy + 4:.1f}" text-anchor="end" class="xs">${v//1000}k</text>')

    for yr in [0, 5, 10, 15, 20, 25, 30]:
        xx = gx(yr)
        parts.append(f'<line x1="{xx:.1f}" y1="{y0}" x2="{xx:.1f}" y2="{y0 + 5}" class="axis"/>')
        parts.append(f'<text x="{xx:.1f}" y="{y0 + 18}" text-anchor="middle" class="xs">Yr {yr}</text>')

    # Shaded fee-drag wedge between 0.05% and 1.00%
    wedge_pts = [(gx(yr), gy(val)) for yr, val, _ in s05] + [(gx(yr), gy(val)) for yr, val, _ in reversed(s10)]
    parts.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in wedge_pts)}" fill="{RED_SOFT}" fill-opacity="0.75"/>')

    pts05 = " ".join(f"{gx(yr):.1f},{gy(val):.1f}" for yr, val, _ in s05)
    pts10 = " ".join(f"{gx(yr):.1f},{gy(val):.1f}" for yr, val, _ in s10)
    pts15 = " ".join(f"{gx(yr):.1f},{gy(val):.1f}" for yr, val, _ in s15)

    parts.append(f'<polyline points="{pts15}" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="5,3"/>')
    parts.append(f'<polyline points="{pts10}" fill="none" stroke="{AMBER}" stroke-width="2.8"/>')
    parts.append(f'<polyline points="{pts05}" fill="none" stroke="{BLUE}" stroke-width="3.2"/>')

    parts.append(f'<circle cx="{gx(30):.1f}" cy="{gy(v05):.1f}" r="4.5" fill="{BLUE}"/>')
    parts.append(f'<circle cx="{gx(30):.1f}" cy="{gy(v10):.1f}" r="4.5" fill="{AMBER}"/>')
    parts.append(f'<circle cx="{gx(30):.1f}" cy="{gy(v15):.1f}" r="4" fill="{RED}"/>')

    # Label shaded lost wealth
    parts.append(f'<text x="{gx(26):.1f}" y="{gy(445_000):.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{RED}">Lost to 1% fee</text>')
    parts.append(f'<text x="{gx(26):.1f}" y="{gy(402_000):.1f}" text-anchor="end" font-size="10.5" font-weight="700" fill="{RED}">(-${loss10:,.0f})</text>')

    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0 + cw}" y2="{y0}" class="axis"/>')
    parts.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 - ch}" class="axis"/>')
    parts.append(f'<text x="{x0 + cw/2}" y="{y0 + 38}" text-anchor="middle" class="sub">Years Invested</text>')
    parts.append(f'<text x="20" y="{y0 - ch/2}" text-anchor="middle" class="sub" transform="rotate(-90 20 {y0 - ch/2})">Net Portfolio Value</text>')

    # Right panel: 30-Year Final Wealth Comparison Cards
    rx, ry, rw, rh = 510, 72, 228, 274
    parts.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="8" fill="{LIGHT_BG}" stroke="{BORDER}" stroke-width="1.2"/>')
    parts.append(f'<text x="{rx + 14}" y="{ry + 24}" class="lbl">Year-30 Final Portfolio</text>')

    cards = [
        ("0.05% Broad Index ETF", f"${v05:,.0f}", "Net 6.95%/yr — baseline", BLUE, BLUE_SOFT),
        ("1.00% Active / AUM Fee", f"${v10:,.0f}", f"-${loss10:,.0f} lost (-{loss10/v05*100:.1f}%)", AMBER, AMBER_SOFT),
        ("1.50% Layered Fees", f"${v15:,.0f}", f"-${loss15:,.0f} lost (-{loss15/v05*100:.1f}%)", RED, RED_SOFT),
    ]
    cy = ry + 38
    for title, amt, note, col, bg in cards:
        parts.append(f'<rect x="{rx + 12}" y="{cy}" width="{rw - 24}" height="64" rx="6" fill="{bg}" stroke="{col}" stroke-width="1.2"/>')
        parts.append(f'<text x="{rx + 22}" y="{cy + 20}" font-size="10.5" font-weight="700" fill="{col}">{esc(title)}</text>')
        parts.append(f'<text x="{rx + 22}" y="{cy + 40}" font-size="16" font-weight="700" fill="{INK}">{amt}</text>')
        parts.append(f'<text x="{rx + 22}" y="{cy + 55}" class="xs" font-weight="600">{esc(note)}</text>')
        cy += 74

    return svg_wrap(w, h, "\n".join(parts))


def fig06_asset_allocation_spectrum() -> str:
    """Risk/Return & Time-Horizon Glidepath (Cash/HYSA -> Bonds -> Three-Fund / Target-Date -> Equities)."""
    w, h = 760, 390
    parts: list[str] = []

    parts.append('<text x="24" y="28" class="title">Matching Your Money to Your Time Horizon: The Asset Allocation Spectrum</text>')
    parts.append('<text x="24" y="45" class="sm">Short-term cash needs safety; multi-decade goals need stock ownership to beat inflation. Never invest next year\'s rent in stocks.</text>')

    # Top: Horizontal stacked allocation bars for 4 time-horizon buckets
    buckets = [
        ("0–3 Years", "Emergency Fund, Car, Near-Term Down Payment", 100, 0, 0, "HYSA / T-Bills / Money Market"),
        ("3–7 Years", "Medium-Term Goal (Home / Career Sabbatical)", 30, 50, 20, "Conservative Mix (Bonds + Cash)"),
        ("10–20 Years", "Mid-Career Retirement / College (Early)", 0, 30, 70, "70% Stocks / 30% Bonds"),
        ("20–40+ Years", "Young Investor Retirement / Long-Term Wealth", 0, 10, 90, "90% Stocks / 10% Bonds (or TDF)"),
    ]

    # Color key
    kx = 24
    for lbl, col in [("Cash / HYSA / T-Bills", SLATE), ("High-Grade Bonds", BLUE), ("Broad Index Stocks (US + Intl)", GREEN)]:
        parts.append(f'<rect x="{kx}" y="60" width="14" height="12" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{kx + 20}" y="70" class="sm" font-weight="600">{esc(lbl)}</text>')
        kx += 185 if "Stocks" not in lbl else 220

    y0 = 90
    bar_x = 248
    bar_w = 488
    bar_h = 34
    row_gap = 64

    for idx, (horizon, goal, p_cash, p_bond, p_stock, rec) in enumerate(buckets):
        y = y0 + idx * row_gap
        # Left description
        parts.append(f'<text x="24" y="{y + 14}" class="lbl">{esc(horizon)}</text>')
        parts.append(f'<text x="24" y="{y + 29}" class="xs">{esc(goal)}</text>')

        # Stacked bar
        cx = bar_x
        segments = [(p_cash, SLATE, "Cash"), (p_bond, BLUE, "Bonds"), (p_stock, GREEN, "Stocks")]
        for pct, col, name in segments:
            if pct <= 0:
                continue
            sw = (pct / 100.0) * bar_w
            parts.append(f'<rect x="{cx:.1f}" y="{y}" width="{sw:.1f}" height="{bar_h}" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>')
            if sw >= 54:
                parts.append(f'<text x="{cx + sw/2:.1f}" y="{y + 21}" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{pct}% {name}</text>')
            cx += sw

        # Recommendation caption under bar
        parts.append(f'<text x="{bar_x}" y="{y + bar_h + 15}" class="xs" font-weight="600">Typical vehicle: {esc(rec)}</text>')

    # Bottom Risk/Volatility Arrow
    ay = 356
    parts.append(f'<line x1="36" y1="{ay}" x2="720" y2="{ay}" stroke="{SLATE}" stroke-width="2"/>')
    parts.append(f'<polygon points="726,{ay} 714,{ay-5} 714,{ay+5}" fill="{SLATE}"/>')
    parts.append(f'<polygon points="30,{ay} 42,{ay-5} 42,{ay+5}" fill="{SLATE}"/>')
    parts.append(f'<text x="36" y="{ay + 18}" class="xs" font-weight="700" fill="{BLUE}">LOWER VOLATILITY, LOWER LONG-TERM GROWTH (PRINCIPAL PROTECTION)</text>')
    parts.append(f'<text x="724" y="{ay + 18}" text-anchor="end" class="xs" font-weight="700" fill="{GREEN}">HIGHER SHORT-TERM SWINGS, HIGHER COMPOUNDING</text>')

    return svg_wrap(w, h, "\n".join(parts))


def fig07_alex_10yr_blueprint() -> str:
    """Alex's 10-Year Net Worth Trajectory: Stacked Assets, Debt below zero, and Net Worth Line."""
    w, h = 760, 410
    parts: list[str] = []

    rows = simulate_alex_10yr()
    yr10 = rows[-1]

    parts.append('<text x="24" y="28" class="title">Running Project: Alex\'s 10-Year Smart Wealth Blueprint (Age 22 &#8594; Age 32)</text>')
    parts.append(
        f'<text x="24" y="45" class="sm">Starting at -$21,300 net worth on Graduation Day &#8594; reaching ${yr10["net_worth"]:,.0f} net worth (${yr10["invested"]:,.0f} invested) in 10 years.</text>'
    )

    # Chart area: x = Years 0..10, y = -$40,000 to +$340,000
    x0, cw = 76, 650
    y_top, y_bot = 78, 336
    min_y, max_y = -40_000.0, 340_000.0

    def gy(val: float) -> float:
        return y_bot - ((val - min_y) / (max_y - min_y)) * (y_bot - y_top)

    y_zero = gy(0.0)
    col_step = cw / 11.0
    bar_w = 34.0

    # Gridlines
    for v in [-40_000, 0, 50_000, 100_000, 150_000, 200_000, 250_000, 300_000]:
        yy = gy(v)
        cls = "axis" if v == 0 else "grid"
        parts.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x0 + cw}" y2="{yy:.1f}" class="{cls}"/>')
        lbl = "$0" if v == 0 else (f"-${abs(v)//1000}k" if v < 0 else f"${v//1000}k")
        parts.append(f'<text x="{x0 - 8}" y="{yy + 4:.1f}" text-anchor="end" class="xs">{lbl}</text>')

    nw_pts = []
    for i, r in enumerate(rows):
        cx = x0 + (i + 0.5) * col_step
        bx = cx - bar_w / 2.0

        # Positive stack: Cash (bottom) + Invested (top)
        cash_h = y_zero - gy(r["cash"])
        inv_h = y_zero - gy(r["invested"])
        parts.append(f'<rect x="{bx:.1f}" y="{y_zero - cash_h:.1f}" width="{bar_w:.1f}" height="{cash_h:.1f}" fill="{BLUE}"/>')
        if inv_h > 0.5:
            parts.append(f'<rect x="{bx:.1f}" y="{y_zero - cash_h - inv_h:.1f}" width="{bar_w:.1f}" height="{inv_h:.1f}" fill="{GREEN}"/>')

        # Negative bar: Debt below zero
        if r["debt"] > 0.5:
            debt_h = gy(-r["debt"]) - y_zero
            parts.append(f'<rect x="{bx:.1f}" y="{y_zero:.1f}" width="{bar_w:.1f}" height="{debt_h:.1f}" fill="{RED}"/>')

        nw_pts.append((cx, gy(r["net_worth"])))

        # X-axis year/age labels
        parts.append(f'<text x="{cx:.1f}" y="{y_bot + 16}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{INK}">Yr {r["year"]}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{y_bot + 29}" text-anchor="middle" class="xs">Age {r["age"]}</text>')

    # Net Worth Trend Line
    parts.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in nw_pts)}" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    for i, (x, y) in enumerate(nw_pts):
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')

    # Key Callouts along the timeline
    # Year 0 callout
    parts.append(f'<text x="{nw_pts[0][0] + 22:.1f}" y="{nw_pts[0][1] + 4:.1f}" font-size="10" font-weight="700" fill="{RED}">-$21.3k start</text>')
    # Year 2 positive net worth
    parts.append(f'<text x="{nw_pts[2][0]:.1f}" y="{gy(34_000):.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{BLUE}">Yr 2: +$5.3k</text>')
    parts.append(f'<text x="{nw_pts[2][0]:.1f}" y="{gy(21_000):.1f}" text-anchor="middle" class="xs">(Passed $0!)</text>')
    # Year 6 passes $100k
    parts.append(f'<text x="{nw_pts[6][0] - 8:.1f}" y="{nw_pts[6][1] - 18:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="{INK}">Yr 6: $117k</text>')
    # Year 7 debt free
    parts.append(f'<text x="{nw_pts[7][0]:.1f}" y="{y_zero + 15:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="{GREEN}">Debt-free!</text>')
    # Year 10 peak
    parts.append(f'<rect x="{nw_pts[10][0] - 92:.1f}" y="{nw_pts[10][1] - 32:.1f}" width="112" height="22" rx="5" fill="{GREEN_SOFT}" stroke="{GREEN}"/>')
    parts.append(f'<text x="{nw_pts[10][0] - 36:.1f}" y="{nw_pts[10][1] - 17:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="{GREEN}">Yr 10: ${yr10["net_worth"]:,.0f}</text>')

    # Legend box top-left
    lx, ly = x0 + 14, y_top + 4
    parts.append(f'<rect x="{lx}" y="{ly}" width="256" height="72" rx="6" fill="#ffffff" stroke="{BORDER}"/>')
    legend_items = [
        (GREEN, "Invested Assets (401k + Roth + HSA + Tax)", "rect"),
        (BLUE, "Emergency Cash / HYSA", "rect"),
        (RED, "Total Debt (CC + Student Loan)", "rect"),
        (INK, "Net Worth (Assets minus Debt)", "line"),
    ]
    for idx, (col, lbl, kind) in enumerate(legend_items):
        iy = ly + 15 + idx * 16
        if kind == "rect":
            parts.append(f'<rect x="{lx + 10}" y="{iy - 8}" width="12" height="10" rx="2" fill="{col}"/>')
        else:
            parts.append(f'<line x1="{lx + 10}" y1="{iy - 3}" x2="{lx + 22}" y2="{iy - 3}" stroke="{col}" stroke-width="2.5"/>')
        parts.append(f'<text x="{lx + 28}" y="{iy}" class="xs" font-weight="600">{esc(lbl)}</text>')

    parts.append(f'<text x="20" y="{(y_top + y_bot)/2}" text-anchor="middle" class="sub" transform="rotate(-90 20 {(y_top + y_bot)/2})">Real 2026 Dollars</text>')
    parts.append(f'<text x="{x0 + cw/2}" y="{y_bot + 48}" text-anchor="middle" class="xs">Assumes 7.0% real annual investment return, steady career raises ($52k &#8594; $96k), and zero windfalls.</text>')

    return svg_wrap(w, h, "\n".join(parts))


def main() -> None:
    figs = [
        ("fig01_wealth_waterfall.svg", fig01_wealth_waterfall),
        ("fig02_marginal_tax_brackets.svg", fig02_marginal_tax_brackets),
        ("fig03_avalanche_vs_snowball.svg", fig03_avalanche_vs_snowball),
        ("fig04_compound_time_advantage.svg", fig04_compound_time_advantage),
        ("fig05_fee_drag_30yr.svg", fig05_fee_drag_30yr),
        ("fig06_asset_allocation_spectrum.svg", fig06_asset_allocation_spectrum),
        ("fig07_alex_10yr_blueprint.svg", fig07_alex_10yr_blueprint),
    ]
    for fname, fn in figs:
        svg = fn()
        out_path = HERE / fname
        out_path.write_text(svg, encoding="utf-8")
        print(f"Wrote {out_path.name} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
