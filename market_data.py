import yfinance as yf

def fetch_stock_data(ticker, period="1y"):
    return yf.Ticker(ticker).history(period=period)
