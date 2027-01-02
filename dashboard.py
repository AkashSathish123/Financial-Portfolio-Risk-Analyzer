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


from market_data import fetch_stock_data

data = fetch_stock_data(ticker, period)
st.subheader("Historical Stock Prices")
st.dataframe(data.tail())

if not data.empty:
    st.subheader("Stock Price Performance")
    st.line_chart(data["Close"])
else:
    st.warning("No market data available.")



from market_data import calculate_returns
from risk_metrics import annualized_volatility

if not data.empty:
    returns = calculate_returns(data)
    if len(returns) >= 2:
        st.metric("Annualized Volatility",
                  f"{annualized_volatility(returns):.2%}")

from risk_metrics import sharpe_ratio, value_at_risk

if not data.empty and len(returns) >= 2:
    st.metric("Sharpe Ratio", f"{sharpe_ratio(returns):.2f}")
    st.metric("Value at Risk", f"{value_at_risk(returns):.2%}")



if not data.empty:
    st.metric("Latest Stock Price", f"${data['Close'].iloc[-1]:.2f}")

from performance import total_return, calculate_profit_loss

if not data.empty:
    growth = total_return(data["Close"])
    profit = calculate_profit_loss(investment, growth)

    st.metric("Total Return", f"{growth:.2%}")
    st.metric("Estimated Profit/Loss", f"${profit:,.2f}")


from performance import final_investment_value

if not data.empty:
    st.metric("Final Investment Value",
              f"${final_investment_value(investment, growth):,.2f}")


from risk_metrics import maximum_drawdown

if not data.empty:
    st.metric("Maximum Drawdown",
              f"{maximum_drawdown(data['Close']):.2%}")


from performance import win_rate, best_worst_day

if not data.empty and not returns.empty:
    best, worst = best_worst_day(returns)
    st.metric("Positive Trading Days", f"{win_rate(returns):.2%}")
    st.metric("Best Day", f"{best:.2%}")
    st.metric("Worst Day", f"{worst:.2%}")

from market_data import fetch_benchmark
from performance import excess_return

benchmark = fetch_benchmark(period)

if not data.empty and not benchmark.empty:
    benchmark_return = total_return(benchmark["Close"])
    st.metric("S&P 500 Return", f"{benchmark_return:.2%}")
    st.metric("Excess Return",
              f"{excess_return(growth, benchmark_return):.2%}")

from performance import average_daily_return

if not data.empty and not returns.empty:
    st.metric("Average Daily Return",
              f"{average_daily_return(returns):.2%}")

from performance import normalized_prices
import pandas as pd

if not data.empty and not benchmark.empty:
    comparison = pd.DataFrame({
        ticker: normalized_prices(data["Close"]),
        "S&P 500": normalized_prices(benchmark["Close"])
    })
    st.subheader("Benchmark Performance Comparison")
    st.line_chart(comparison)

from risk_metrics import benchmark_correlation

if not data.empty and not benchmark.empty:
    benchmark_returns = calculate_returns(benchmark)
    correlation = benchmark_correlation(returns, benchmark_returns)
    st.metric("Benchmark Correlation", f"{correlation:.2f}")
from risk_metrics import portfolio_beta

if not data.empty and not benchmark.empty:
    aligned = pd.concat([returns, benchmark_returns], axis=1).dropna()
    if len(aligned) >= 2 and aligned.iloc[:, 1].var() > 0:
        beta = portfolio_beta(aligned.iloc[:, 0], aligned.iloc[:, 1])
        st.metric("Portfolio Beta", f"{beta:.2f}")


from risk_metrics import downside_deviation

if not data.empty and not returns.empty:
    st.metric("Downside Deviation",
              f"{downside_deviation(returns):.2%}")

from risk_metrics import sortino_ratio

if not data.empty and not returns.empty:
    st.metric("Sortino Ratio", f"{sortino_ratio(returns):.2f}")

from risk_metrics import annualized_return

if not data.empty and not returns.empty:
    st.metric("Annualized Return",
              f"{annualized_return(returns):.2%}")

if not data.empty:
    st.download_button(
        "Download Historical Data",
        data.to_csv(),
        file_name="market_data.csv",
        mime="text/csv"
    )

from risk_metrics import classify_risk

if not data.empty and len(returns) >= 2:
    risk = classify_risk(annualized_volatility(returns))
    st.metric("Risk Classification", risk)


if not data.empty and not returns.empty:
    st.subheader("Daily Return Distribution")
    st.bar_chart(returns.value_counts(bins=20, sort=False).rename_axis("Return range").rename("Frequency").reset_index().assign(**{"Return range": lambda df: df["Return range"].astype(str)}), x="Return range", y="Frequency")

from risk_metrics import rolling_volatility

if not data.empty and len(returns) >= 30:
    st.subheader("Historical Volatility Trends")
    st.line_chart(rolling_volatility(returns).dropna())

from performance import moving_average

if not data.empty:
    st.subheader("20-Day Moving Average")
    st.line_chart(moving_average(data["Close"]))
from performance import exponential_moving_average

if not data.empty:
    st.subheader("Price Trend Comparison")
    st.line_chart(pd.DataFrame({
        "Stock Price": data["Close"],
        "20-Day EMA": exponential_moving_average(data["Close"])
    }))
