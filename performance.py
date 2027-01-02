def total_return(prices):
    return prices.iloc[-1] / prices.iloc[0] - 1
def calculate_profit_loss(investment, return_rate):
    return investment * return_rate
def final_investment_value(investment, return_rate):
    return investment * (1 + return_rate)
def win_rate(returns):
    return (returns > 0).mean()
def best_worst_day(returns):
    return returns.max(), returns.min()
def average_daily_return(returns):
    return returns.mean()
def excess_return(stock_return, benchmark_return):
    return stock_return - benchmark_return
def normalized_prices(prices):
    return prices / prices.iloc[0] * 100



def moving_average(prices, window=20):
    return prices.rolling(window).mean()
def exponential_moving_average(prices, window=20):
    return prices.ewm(span=window, adjust=False).mean()
