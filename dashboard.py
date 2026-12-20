import streamlit as st

st.set_page_config(page_title="Portfolio Risk Analyzer")

st.title("Financial Portfolio Risk Analyzer")
st.write("Interactive portfolio performance and risk dashboard.")

st.sidebar.header("Portfolio Settings")

ticker = st.sidebar.text_input("Stock Symbol", "AAPL")
investment = st.sidebar.number_input(
    "Investment Amount ($)", min_value=100, value=10000
)

st.write("Selected Stock:", ticker)
st.write("Investment Amount:", investment)

st.sidebar.subheader("Analysis Settings")
period = st.sidebar.selectbox(
    "Time Period", ["1mo", "3mo", "6mo", "1y", "5y"], index=3
)
