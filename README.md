# Sales Data ETL Pipeline

A lightweight Python and Pandas pipeline that cleans messy invoice/sales CSV exports into analysis-ready data.

## What It Does
- **Extract:** Reads raw invoice data from `raw_sales.csv` with error handling (`try/except`).
- **Transform:** Strips whitespace, standardizes text casing (`vendor`, `status`), fills missing `amount` values with `0`, parses mixed date formats to `YYYY-MM-DD`, and removes duplicate vendor + amount + date records.
- **Load:** Outputs the cleaned dataset to `clean_sales.csv`.

## How to Run
```bash
pip install pandas
python clean_sales.py