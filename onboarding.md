# Onboarding: CPC Corporation (中油) ESG Claim Rebuttal

## Project Overview

This project is a **fact-checking / rebuttal analysis** of CPC Corporation Taiwan's (台灣中油) 2024 ESG Sustainability Report, specifically targeting their air pollution penalty disclosures. It was created on 2025-02-26 for GCAA (綠色公民行動聯盟 / Green Citizens' Action Alliance), a civic tech / environmental advocacy organization.

The core finding: CPC claimed **18 cases and NT$22,435,000 in air pollution penalties** in their ESG report, but government records show **88 valid penalty documents totaling NT$24,085,000** — meaning CPC only disclosed ~20% of their actual violations.

## Context & Significance

- **Who**: CPC Corporation Taiwan (台灣中油) — Taiwan's state-owned petroleum company
- **What**: Their 2024 ESG Report (published 2025) understates air pollution penalties
- **Why it matters**: CPC is **#1 in both count and amount** among 148 monitored manufacturers for air pollution penalties in 2024, with ~18x more violations than #2 (中國石油化學). The ESG report conceals this.
- **Audience**: Environmental advocacy, ESG watchdog reporting, possibly media

## Key Claim vs Reality

| Metric | CPC ESG Report | Actual (透明足跡) | Gap |
|--------|---------------|---------------|-----|
| Air pollution penalty count | 18 cases | 88 valid documents | Under-reported by 70 (only 20% disclosed) |
| Total fines | NT$22,435,000 | NT$24,085,000 | Under-reported by NT$1,650,000 |
| Violation frequency | Not shown | 1 penalty every 4.1 days | Hidden |
| Industry ranking | Not disclosed | #1 of 148 manufacturers | Hidden |

## How CPC Reduced 88 → 18: Three-Layer Filtering

1. **Consolidation**: Multiple independent penalty documents merged into single "cases" (e.g., 20 penalties → 1 "case" for 林園石化廠)
2. **Threshold**: Only "major penalties" (≥NT$300,000) per S&P CSA definition disclosed
3. **Category**: Only air pollution law violations on p.102; water pollution (5 cases) and EIA violations (1 case) reported elsewhere

The mapping: 78 of 88 valid penalties are accounted for in the 18 cases. The remaining 10 (all <NT$300,000) are excluded entirely.

## File Inventory

### Primary Analysis (Already Completed)
| File | Description |
|------|-------------|
| `中油_空污裁罰宣稱_查核報告.md` | **Main rebuttal report** — comprehensive analysis with 7 sections |
| `中油_空污裁罰宣稱_查核.csv` | Summary CSV: 18 PDF cases mapped to actual penalty counts |
| `中油_2024空污裁罰_完整對比表.csv` | Detailed CSV: all 89 penalty documents (incl. 1 voided) with case mapping |
| `中油_2024空污裁罰_完整對比表.xlsx` | Same data as above in Excel format (likely has multiple sheets) |

### Source Data
| File | Description |
|------|-------------|
| `2024_1328_塑膠工業_台灣中油股份有限公司_中油_永續報告書.pdf` | CPC's full 2024 ESG Report (162 pages, 17.9MB) |
| `中油宣稱.jpg` | Screenshot of ESG Report p.102 — the specific claim being rebutted |
| `列管事業污染源裁處資料_2024_39925_20260211.csv` | **Full government penalty database** — 39,925 records of all companies, from 透明足跡 (Transparency Footprint) |
| `永續獎與環境相關資料拼接-20260213.xlsx` | Cross-referenced sustainability award + environmental data |

## Key ESG Report Pages

| Content | Page |
|---------|------|
| Air pollution penalty claim ("18 cases, NT$22,435,000") | **p.102** |
| "Major penalty" definition footnote (≥NT$300K per S&P CSA) | **p.102 bottom** |
| Air pollution case details (Appendix 5) | **p.159-160** |
| Water pollution case details (Appendix 5) | **p.158** |
| EIA violation (Appendix 5) | **p.160** |
| SASB indicator EM-RM-530a.1 | **p.155** |
| Environmental expenditure data | **p.157** |

## Data Structure

### `中油_2024空污裁罰_完整對比表.csv` (Core Analysis File)
Columns: `document_no`, `fac_name`, `transgress_date`, `penalty_date`, `penalty_money`, `transgress_law`, `openinfor`, `ispetition`, `appeal_or_rescind`, `is_major`, `possible_pdf_case`

- 89 rows total (88 valid + 1 voided: 20-113-120057)
- `possible_pdf_case` maps each penalty to one of the 18 PDF cases, or marks as "未列入PDF18案" (not in 18 cases) or "未達PDF重大門檻" (below major threshold)
- `is_major` indicates if individual fine ≥ NT$300,000

### `列管事業污染源裁處資料_2024_39925_20260211.csv` (Government Database)
39,925 rows covering ALL companies' environmental penalties in 2024. Columns include: `ems_no`, `fac_name`, `county_name`, `document_no`, `transgress_date`, `transgress_law`, `penalty_money`, `penalty_date`, `ispetition`, `transgress_type`, etc. Note: `document_no` is **not globally unique** in this dataset (county-issued numbers collide across companies), so always filter by `fac_name` + `transgress_type` when isolating CPC records.

## Key Facilities Mentioned

| Facility | Location | Notable |
|----------|----------|---------|
| 大林煉油廠 (Dalin Refinery) | 高雄市小港區 | Cases 1-5: heavy consolidation (9+7+9+1+12 penalties → 5 cases) |
| 桃園煉油廠 (Taoyuan Refinery) | 桃園市 | Cases 6-9 |
| 林園石化廠 (Linyuan Petrochemical) | 高雄市林園區 | Cases 10-16; Case 14 alone = 20 penalties merged into 1 |
| 油品行銷事業部 (Marketing Division) | Various | Case 17 |
| 土水中心 / 高雄煉油廠整治事業 | 高雄市楠梓區 | Case 18 |

## Five Core Problems Identified in Rebuttal

1. **Opaque consolidation rules** — No explanation of how "cases" are defined; 20 penalties → 1 case
2. **Self-defined "major" threshold** — CPC uses S&P CSA's NT$300K standard, acting as judge of own violations
3. **Severe undercount of violation frequency** — 18 vs 88 gives completely different impression (monthly vs every 4 days)
4. **Hidden #1 ranking** — CPC is the worst air polluter among all 148 monitored manufacturers
5. **Repeated violations undermine "improvement" claims** — Same types (black smoke from flares, VOC leaks) recur throughout 2024; April alone had 30 violations

## Current Status

The main analysis appears **complete**. The rebuttal report (`查核報告.md`) is thorough and well-structured. Possible next steps could include:

- Data visualization (charts comparing claimed vs actual)
- Presentation slides for advocacy/media
- Additional cross-referencing with the sustainability award dataset
- Deeper analysis of the full government penalty database (44K records) for industry comparison
- Translation or summary for different audiences
- Web-based interactive dashboard

## Technical Notes

- CSV files use UTF-8 encoding (with BOM for the government dataset)
- Penalty amounts in the detailed CSV are in NT$ (raw numbers, e.g., 150000)
- In the summary CSV and report, amounts are in 萬元 (10,000 NT$)
- Date format: YYYY-MM-DD
- The government dataset filename indicates: `列管事業污染源裁處資料_2024_39925_20260211` = "Regulated business pollution source penalty data, 2024, 39,925 records, downloaded 2026-02-11"
- This IS a git repository
- `audit_verify.py` re-derives and asserts every figure in the rebuttal report directly from the two source CSVs; run `python3 audit_verify.py` after any data update to re-validate
- `中油_資料完整性查核_audit.md` is the data-integrity audit report (full check log + provenance notes)
