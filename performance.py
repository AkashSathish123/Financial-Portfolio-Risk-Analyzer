def total_return(prices):
    return prices.iloc[-1] / prices.iloc[0] - 1
