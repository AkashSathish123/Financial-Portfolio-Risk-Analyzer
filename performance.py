def total_return(prices):
    return prices.iloc[-1] / prices.iloc[0] - 1
def calculate_profit_loss(investment, return_rate):
    return investment * return_rate
