# CLAUDE.md

Guidance for AI assistants (Claude Code and others) working in this repository.

## What this repository is

This is **not a software codebase** — there is no application, no build system, no
dependencies, and no tests. It is a **fact-checking / rebuttal data-analysis
project** (written in Traditional Chinese, 繁體中文) that examines 台灣中油
(CPC Corporation Taiwan, Taiwan's state-owned petroleum company) and its **2024 ESG
Sustainability Report**, specifically the air-pollution penalty disclosures on p.102.

The work was produced for **GCAA (綠色公民行動聯盟 / Green Citizens' Action Alliance)**,
an environmental advocacy organization. The core finding:

> CPC's ESG report claims **18 "major" air-pollution penalty cases totaling
> NT$22,435,000**, but the government penalty database (透明足跡 / Transparency
> Footprint) shows **88 valid penalty documents totaling NT$24,085,000** — i.e. CPC
> disclosed only ~20% of its actual air-pollution violations.

Your job here is normally to **analyze data and edit/extend Markdown and tabular
documents**, not to write production code. Treat numbers and citations as the
deliverable: accuracy and internal consistency matter more than anything else.

## Repository layout

The repo is flat (no subdirectories). All nine working files live at the root.

### Analysis outputs (the deliverables — edit these carefully)

| File | What it is |
|------|------------|
| `中油_空污裁罰宣稱_查核報告.md` | **Main rebuttal report** — the canonical narrative, 7 sections (claim → actual data → 3-layer filtering → 5 problems → conclusion → data appendix → citation page index). |
| `中油_空污裁罰宣稱_查核.csv` | Summary table: the 18 PDF cases mapped to actual penalty counts (`PDF 案件`, `設施`, `合併後金額`, `實際包含裁處書筆數`). |
| `中油_2024空污裁罰_完整對比表.csv` | Detailed master table: all 89 penalty documents (88 valid + 1 voided) with full metadata and case mapping. |
| `中油_2024空污裁罰_完整對比表.xlsx` | Excel version of the master table, with **3 sheets**: (1) all 89 documents, (2) PDF-18-cases vs documents mapping, (3) statistics by facility/month/law/threshold. |

### Source data (inputs — read, do not modify or reformat)

| File | What it is | Note |
|------|------------|------|
| `2024_1328_塑膠工業_台灣中油股份有限公司_中油_永續報告書.pdf` | CPC's full 2024 ESG report being fact-checked. | **~18 MB, 162 pages** — read specific pages only. |
| `中油宣稱.jpg` | Screenshot of ESG report p.102 (the exact "18 cases / NT$22,435,000" claim). | Image. |
| `列管事業污染源裁處資料_2024_39925_20260211.csv` | **Full government penalty database** — every regulated manufacturer's 2024 environmental penalties (透明足跡). The authoritative source for verification. | **~33 MB, 44,053 rows** — never read whole; filter/grep first. |
| `永續獎與環境相關資料拼接-20260213.xlsx` | Sustainability-award + environmental data cross-reference. | Used for industry-comparison context. |

**Large files:** the ESG PDF and the government CSV are big. Always read selectively
(specific PDF pages, `grep`/column-filtered CSV slices) rather than loading them
whole.

## Key facts & canonical numbers

These figures are the **source of truth** established by the analysis. Cite them;
do not silently re-derive or contradict them. If new analysis changes a number,
update **all** documents that mention it (see workflows below).

| Metric | CPC ESG report | Actual (透明足跡) |
|--------|---------------|---------------|
| Air-pollution penalty count | 18 cases | **88 valid documents** (89 raw, 1 voided) |
| Total fines | NT$22,435,000 (2,243.5 萬) | NT$24,085,000 (2,408.5 萬) |
| Violation frequency | not shown | ~1 penalty every 4.1 days |
| Industry rank (of 148 manufacturers) | not disclosed | **#1 in both count and amount** (~18× the #2) |

How 88 → 18 is reached (the "three-layer filtering" the report reconstructs):
1. **Consolidation** — many independent penalty documents merged into single
   "cases" (e.g. 林園石化廠 case 14 = **20 documents → 1 case**). 78 of the 88 valid
   documents are folded into the 18 cases.
2. **Threshold** — only fines ≥ **NT$300,000** ("major" per S&P CSA definition,
   per the p.102 footnote) are disclosed; the remaining **10** documents (all
   < NT$300K) are excluded entirely. 78 + 10 = 88.
3. **Category** — only air-pollution-law violations appear in the headline; water
   pollution (5 cases) and EIA violations (1 case) are reported elsewhere.

Other constants worth knowing:
- **89 raw rows, 1 voided:** document `20-113-120057` (NT$150,000) was procedurally
  voided by the regulator (an indexing error, *not* a CPC appeal win) → 88 valid.
- Of the 88, 9 went to administrative appeal (8 dismissed, 1 withdrawn); all valid
  penalties are final.
- 23 individual documents are ≥ NT$300K (all already inside the 18 cases).
- April 2024 alone: 30 violations, NT$6.03M (by violation date).

## Data conventions

- **Encoding:** UTF-8. The government dataset (`列管…20260211.csv`) is **UTF-8 with
  BOM**. Preserve encodings on save.
- **Currency units — watch this carefully:** the detailed CSVs store **raw NT$**
  (`penalty_money` e.g. `150000`), but the report and summary CSV use **萬元**
  (1 萬 = NT$10,000), e.g. `170 萬` = NT$1,700,000. Convert deliberately and label units.
- **Dates:** ISO `YYYY-MM-DD`.
- **Facility names:** fully qualified, e.g.
  `台灣中油股份有限公司煉製事業部大林煉油廠` — keep them intact to distinguish
  divisions/sites.
- **Filename versioning:** date suffixes (`YYYYMMDD`, e.g. `-20260213`,
  `_20260211`) act as version stamps in lieu of git tags. The government filename
  encodes `資料_2024_39925_20260211` = "2024 data, 39,925 records, downloaded 2026-02-11".
- **Key columns** in `中油_2024空污裁罰_完整對比表.csv`: `document_no`, `fac_name`,
  `transgress_date`, `penalty_date`, `penalty_money`, `transgress_law`, `openinfor`,
  `ispetition`, `appeal_or_rescind`, `is_major` (individual fine ≥ NT$300K?),
  `possible_pdf_case`. The `possible_pdf_case` value maps a document to one of the 18
  PDF cases, or flags it as `未列入PDF18案` (not in the 18 cases) / `未達PDF重大門檻`
  (below the major threshold).

## Working conventions

- **Keep numbers consistent everywhere.** The same figures appear in the report
  `.md`, the summary CSV, the master `.csv`/`.xlsx`, and `onboarding.md`. If you
  change a count or amount, propagate it to every file that states it, and re-check
  the totals (78 + 10 = 88; 18 cases sum to 2,243.5 萬). The **`.md` report is the
  canonical narrative**; the `.xlsx` is the canonical detailed dataset.
- **Write in Traditional Chinese** for analysis content (matching existing docs).
  This `CLAUDE.md` and `onboarding.md` are in English; the substantive deliverables
  are in 繁體中文.
- **Cite ESG page numbers** using the report's citation index (§七) — e.g. p.102
  (claim + "major" footnote), p.158 (water), p.159-160 (air appendix / EIA), p.155
  (SASB EM-RM-530a.1). Keep page references accurate to the PDF.
- **Inspect tabular data column-aware** (e.g. load CSVs into a dataframe or use
  filtered queries); do not dump the 44k-row government file into context.
- **Do not reformat or re-encode the large source files** (PDF, government CSV) —
  they are evidence.

## Git workflow

- History is minimal (a single commit). Develop on the designated feature branch
  (currently `claude/claude-md-docs-G45ah`); create it locally if missing.
- Commit messages follow a light conventional style with Chinese subjects, e.g.
  `docs: 台灣中油 2024 ESG 空污裁罰宣稱查核`.
- Push with `git push -u origin <branch-name>`.
- **Do not open a pull request unless explicitly asked.**

## Where to look for more

- **`onboarding.md`** — fuller project background, full file inventory, key
  facilities, the five core problems, and suggested next steps (visualizations,
  slides, dashboard, industry comparison).
- **`中油_空污裁罰宣稱_查核報告.md`** — the complete 7-section argument, the
  88→18 mapping table, and the ESG page citation index.
