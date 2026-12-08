# Contributing to The "Pro Enough" Guide to Personal Finance & Wealth Building

Thanks for helping make this guide better! It's written for students, young adults, and families, so every fix you send helps someone build a calmer, stronger financial foundation.

## The quickest ways to help

- **Spotted a mistake or outdated annual limit but don't want to edit?** [Open an issue](../../issues/new/choose) and pick **Fact check**, **Typo or broken example**, or **Suggestion**. Quote the section number and the sentence.
- **Want to fix it yourself?** Send a pull request (below). Small, focused PRs get merged fastest.

## How to send a pull request

1. **Fork** this repository (the **Fork** button at the top right), or click the pencil icon on `pro-enough-personal-finance-guide.md` to edit it right in your browser; GitHub makes the fork for you.
2. **Edit only `pro-enough-personal-finance-guide.md`** (plus `code/verify_finance_math.py` and `figures/make_figures.py` if a calculation or chart changes). The `.html` and `.pdf` are generated from it, and the maintainer rebuilds them after merging, so please don't edit or commit them.
3. **One topic per PR.** "Update 2027 IRS IRA contribution limit in §16" is easy to review; "assorted changes" isn't.
4. **Explain the why** in the PR description. For a factual correction, link a primary source (IRS Revenue Procedure, CFPB guidance, SEC/Investor.gov, FDIC/NCUA, or SSA).
5. Open the pull request against `main`. The maintainer reviews every change; nothing reaches `main` without a pull request.

## What makes a great change

- **Accuracy first.** All tax brackets, contribution limits, and worked examples must match official IRS, CFPB, SEC/Investor.gov, and FDIC/NCUA rules. Run `python3 code/verify_finance_math.py` after updating any calculation.
- **Educational scope.** Never add personalized financial advice, stock tips, or promotional product links. Keep all examples neutral and educational.
- **Keep the voice.** Friendly, practical, zero gatekeeping, anti-hype, a little playful. Plain-English explanations beat Wall Street jargon.
- **Keep the structure.** One `#` title; `## Part N:` and `## Appendix X:` headings; sections numbered `### N.` straight through the guide. Escape every literal dollar sign in prose and tables as `\$` so the math renderer never misreads dollar amounts as LaTeX. If you add a term, add it to the glossary (Appendix B) too.
- **Original words only.** Don't paste text from books, docs, or blogs. Paraphrase in your own words and link the source in the PR.
- **Placeholder data only:** Use fictional names (`Alex`, `Sam`, `example.com`) and realistic sample numbers. Never real account numbers, emails, or personal financial records.

Markdown features you can use: tables, fenced code with a language tag, callouts (`> [!TIP]`, `> [!NOTE]`, `> [!IMPORTANT]`, `> [!CAUTION]`, `> [!WARNING]`), `> **Try It Yourself (N mins):**` exercise boxes, and ` ```mermaid ` diagrams.

## License of contributions

This guide is licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). By submitting a pull request you agree that your contribution is licensed under CC BY-SA 4.0 as part of the guide, and that you have the right to contribute it.

## Code of conduct

Be kind and assume good intent. Critique the text, not the person. The maintainer may close or lock discussions that aren't respectful.

The latest edition of every guide in the series is at [proenough.com/guides](https://proenough.com/guides/).
