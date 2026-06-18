import streamlit as st
from calculator import calculate_interest

st.title("⚖️ Law Firm Interest Calculator")

uploaded_file = st.file_uploader(
    "Upload Ledger Excel File",
    type=["xlsx"]
)

interest_rate = st.number_input(
    "Interest Rate (%)",
    min_value=0.0,
    max_value=100.0,
    value=18.0,
    step=0.5
)

if uploaded_file:

    if st.button("Generate Report"):

        (
            interest_ledger,
            fy_summary,
            outstanding_balance,
            total_interest,
            total_claim
        ) = calculate_interest(
            uploaded_file,
            interest_rate
        )

        st.success("Report Generated Successfully")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Outstanding Balance",
            f"₹ {outstanding_balance:,.2f}"
        )

        col2.metric(
            "Total Interest",
            f"₹ {total_interest:,.2f}"
        )

        col3.metric(
            "Total Claim",
            f"₹ {total_claim:,.2f}"
        )

        st.subheader("Year-wise Interest")

        st.dataframe(
            fy_summary,
            use_container_width=True
        )

        st.subheader("Interest Ledger")

        st.dataframe(
            interest_ledger,
            use_container_width=True
        )