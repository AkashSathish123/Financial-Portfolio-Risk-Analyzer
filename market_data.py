import yfinance as yf

def fetch_stock_data(ticker, period="1y"):
    return yf.Ticker(ticker).history(period=period)


def calculate_returns(data):
    return data["Close"].pct_change().dropna()
