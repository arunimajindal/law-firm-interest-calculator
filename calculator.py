import pandas as pd

def calculate_interest(uploaded_file, interest_rate):

    df = pd.read_excel(uploaded_file, header=None)

    clean_df = df[
        pd.to_datetime(df[0], errors="coerce").notna()
    ].copy()

    clean_df = clean_df[[0, 2, 4, 5, 6]]

    clean_df.columns = [
        "Date",
        "Voucher_No",
        "Debit Amount",
        "Credit Amount",
        "Balance"
    ]

    clean_df["Date"] = pd.to_datetime(clean_df["Date"])

    clean_df["Voucher_No"] = clean_df["Voucher_No"].fillna("")

    clean_df["Debit Amount"] = pd.to_numeric(
        clean_df["Debit Amount"],
        errors="coerce"
    ).fillna(0)

    clean_df["Credit Amount"] = pd.to_numeric(
        clean_df["Credit Amount"],
        errors="coerce"
    ).fillna(0)

    clean_df["Balance_Type"] = (
        clean_df["Balance"]
        .astype(str)
        .str.extract(r"(Dr|Cr)")
    )

    clean_df["Balance_Amount"] = (
        clean_df["Balance"]
        .astype(str)
        .str.replace("Dr", "", regex=False)
        .str.replace("Cr", "", regex=False)
        .str.strip()
        .astype(float)
    )

    clean_df = clean_df.sort_values("Date")

    clean_df["Next_Date"] = (
        clean_df["Date"].shift(-1)
    )

    clean_df["Days"] = (
        clean_df["Next_Date"]
        - clean_df["Date"]
    ).dt.days

    clean_df["Days"] = (
        clean_df["Days"].fillna(0)
    )

    clean_df["Interest"] = 0.0

    mask = (
        clean_df["Balance_Type"] == "Dr"
    )

    clean_df.loc[mask, "Interest"] = (
        clean_df.loc[mask, "Balance_Amount"]
        * interest_rate
        * clean_df.loc[mask, "Days"]
        / 36500
    )

    clean_df["Interest"] = (
        clean_df["Interest"].round(2)
    )

    def get_financial_year(date):
        if date.month >= 4:
            return f"{date.year}-{str(date.year + 1)[-2:]}"
        else:
            return f"{date.year - 1}-{str(date.year)[-2:]}"

    clean_df["FY"] = (
        clean_df["Date"]
        .apply(get_financial_year)
    )

    fy_summary = (
        clean_df
        .groupby("FY")["Interest"]
        .sum()
        .reset_index()
    )

    fy_summary["Interest"] = (
        fy_summary["Interest"].round(2)
    )

    total_interest = round(
        fy_summary["Interest"].sum(),
        2
    )

    last_row = clean_df.iloc[-1]

    outstanding_balance = round(
        last_row["Balance_Amount"],
        2
    )

    total_claim = round(
        outstanding_balance + total_interest,
        2
    )

    interest_ledger = clean_df[
        [
            "Date",
            "Voucher_No",
            "Next_Date",
            "Debit Amount",
            "Credit Amount",
            "Balance_Amount",
            "Days",
            "Interest"
        ]
    ].copy()

    interest_ledger.rename(
        columns={
            "Voucher_No": "Voucher No",
            "Balance_Amount": "Balance"
        },
        inplace=True
    )

    interest_ledger["Date"] = (
        pd.to_datetime(
            interest_ledger["Date"]
        ).dt.strftime("%d/%m/%Y")
    )

    interest_ledger["Next_Date"] = (
        pd.to_datetime(
            interest_ledger["Next_Date"]
        ).dt.strftime("%d/%m/%Y")
    )

    return (
        interest_ledger,
        fy_summary,
        outstanding_balance,
        total_interest,
        total_claim
    )