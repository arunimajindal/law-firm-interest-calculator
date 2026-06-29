# ⚖️ Law Firm Interest Calculator

A Streamlit web app that calculates interest on outstanding client balances from an Excel ledger — broken down by financial year, with a full interest ledger and claim summary.

## ✨ Features

- Upload any Excel ledger file (`.xlsx`) exported from accounting software
- Set a custom interest rate (default: 18%)
- Instantly see:
  - **Outstanding Balance** — the final debit balance from the ledger
  - **Total Interest** — accrued across all periods
  - **Total Claim** — outstanding balance + interest
- **Year-wise interest breakdown** grouped by Indian financial year (Apr–Mar)
- **Full interest ledger** showing per-entry interest calculations with dates, days elapsed, debit/credit amounts, and running balance

## 🚀 Getting Started

### Prerequisites

- Python 3.8+

### Installation

```bash
git clone https://github.com/arunimajindal/law-firm-interest-calculator.git
cd law-firm-interest-calculator
pip install -r requirements.txt
```

### Run the App

```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## 📋 How to Use

1. Export your client ledger from Tally or similar accounting software as an `.xlsx` file
2. Upload the file using the file uploader
3. Set the desired **interest rate** (e.g. `18` for 18% per annum)
4. Click **Generate Report**
5. View the summary metrics and download/review the ledger and year-wise breakdown tables

## 📊 How Interest is Calculated

Interest is calculated on a **daily basis** using the formula:

```
Interest = (Balance × Rate × Days) / 36500
```

- Only **Dr (Debit)** balances accrue interest
- Days are calculated between consecutive ledger entries
- Results are grouped by **Indian Financial Year** (April to March)

## 📁 Project Structure

```
law-firm-interest-calculator/
├── app.py            # Streamlit UI
├── calculator.py     # Interest calculation logic
└── requirements.txt  # Dependencies
```

## 🛠️ Built With

- [Streamlit](https://streamlit.io/) — web app framework
- [Pandas](https://pandas.pydata.org/) — data processing
- [OpenPyXL](https://openpyxl.readthedocs.io/) — Excel file parsing

## 📄 Expected Ledger Format

The app expects an Excel file where:
- Column 0 — Date
- Column 2 — Voucher Number
- Column 4 — Debit Amount
- Column 5 — Credit Amount
- Column 6 — Balance (e.g. `15000.00 Dr` or `5000.00 Cr`)

This matches the standard export format from **Tally ERP**.
