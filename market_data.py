import yfinance as yf

def fetch_stock_data(ticker, period="1y"):
    return yf.Ticker(ticker).history(period=period)


def calculate_returns(data):
    return data["Close"].pct_change().dropna()


def fetch_benchmark(period="1y"):
    return fetch_stock_data("^GSPC", period)
