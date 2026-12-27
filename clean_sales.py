import pandas as pd

try:
    # 1. Extract: load the messy CSV
    df = pd.read_csv("raw_sales.csv")

    # 2. Transform: clean text, remove duplicates, fix nulls & dates
    df["vendor"] = df["vendor"].str.strip().str.title()
    df["status"] = df["status"].str.strip().str.title()
    df["amount"] = df["amount"].fillna(0)
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], format="mixed", dayfirst=True)

    # Remove duplicate vendor + amount + date rows (even if invoice_id differs)
    df = df.drop_duplicates(subset=["vendor", "amount", "invoice_date"])

    # 3. Load: save the cleaned output
    df.to_csv("clean_sales.csv", index=False)
    print("Done! Saved clean_sales.csv with", len(df), "rows.")

except FileNotFoundError:
    print("Error: raw_sales.csv not found in this folder.")
except Exception as e:
    print("Something went wrong:", e)