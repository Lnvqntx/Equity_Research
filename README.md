# Equity Research — Lnv Lochan Ch

Independent, student-led equity research on Indian listed companies. These reports are not investment advice.

| Company | Date | Rating | Target (12m) | Files |
|---|---|---|---|---|
| **BCL Industries Ltd** (NSE: BCLIND) | 19 Dec 2026 | **BUY** | ₹38 (+42% from ₹26.84) | [Report](BCL_Industries/report/BCL_Industries_Equity_Research.pdf) · [Tearsheet](BCL_Industries/report/BCL_Industries_Tearsheet.pdf) · [Model](BCL_Industries/model/BCL_Industries_Model.xlsx) |
| Hindustan Aeronautics (HAL) | — | — | — | [Pitch Me a Stock entry, 3rd prize](Past_Work/RedDevils_HAL_Pitch_Me_a_Stock.pdf) |

## BCL Industries: summary

| Horizon | Call | Level |
|---|---|---|
| Next few weeks | Accumulate on dips | Buy zone ₹25.5–27.5 · stop on a daily close below ₹24.9 · first hurdle ₹28.6 |
| 12 months | **BUY** | ₹38 target · bear ₹18 / bull ₹62 · probability-weighted ₹39 |
| 3–5 years | Long-term hold | DCF fair value ₹49 (band ₹42–58) |

**Thesis.** BCL is a 900 KLPD grain distillery. 400 KLPD of that capacity can switch between ethanol and ENA. At ₹26.84 the stock trades at 6.8x trailing P/E, 4.6x EV/EBITDA and 0.83x book. A reverse DCF shows the price implies about ₹5.9 of distillery EBITDA per litre forever. The actual figure was ₹8.4–11.3 in every year from FY22 to H1 FY27. We cut margins for the ESY 2026-27 maize price reduction and still reach a ₹38 target: 60% sum-of-the-parts, 40% 9x FY28E EPS.

## Repository layout

```
BCL_Industries/
├── report/        18-page initiation report (PDF) + one-page tearsheet
├── model/         Excel model: scenario switch, segment build, P&L, net debt,
│                  SOTP, P/E, DCF (WACC build, reverse DCF), sensitivity,
│                  history, peers, 5 years of split-adjusted prices
├── canvas/        Source of the designed report (Design canvas .dc.html artboards)
├── code/          Python used to build the numbers, charts, pages, Excel and PDF
├── data/          NSE price file, Screener export, model output (model.json)
└── sources/       Company filings used: annual reports FY22–FY26, investor
                   presentations, concall transcripts, Q2 FY27 results, credit rating
Past_Work/         Earlier research (HAL)
```

## Rebuilding

The scripts were run in a scratch workspace with absolute paths (`/home/claude/bcl/...`). To re-run them, point those paths at this repo's folders first:

1. `code/model.py`: forecasts, valuation and technicals → `data/model.json`
2. `code/build_pages.py`: report pages (uses `charts.py`, `tearsheet.py`) → `canvas/`
3. `code/build_xlsx.py`: Excel model (formulas; recalculate in Excel or LibreOffice)
4. `code/make_pdf.py`: PDFs from the pages (needs Playwright + pypdf)
5. `code/ocr26.py`: OCR for the image-only pages of the FY26 annual report (needs tesseract)

Requirements: Python 3.11+, `openpyxl`, `playwright`, `pypdf`, `poppler-utils`, `tesseract`.

## Data and method notes

- All ₹ figures are in crore unless stated. Historical figures are company-reported consolidated numbers, including excise. Screener nets out excise, so its revenue is about 4% lower.
- The price is frozen at the NSE close of 18 Dec 2026. The price file has gaps: 4 Jan – 28 Mar 2022 and 8 Apr – 10 Jul 2022.
- No transcript was found for the Q1 FY27 concall, so the report draws on a third-party summary for that quarter.
- Peer P/E ratios differ between websites and are indicative only.
- Company filings in `sources/` are public documents published by BCL Industries Ltd and are included here for reference.

## Disclosure

This is independent student research by Lnv Lochan Ch. It is not investment advice. The author is not a SEBI-registered research analyst or investment adviser. The author previously worked with BCL Industries on research and investor-roadshow material. This report uses only publicly available information. Do your own research before investing.
