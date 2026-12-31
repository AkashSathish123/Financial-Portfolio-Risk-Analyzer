import numpy as np

def annualized_volatility(returns):
    return np.std(returns, ddof=1) * np.sqrt(252)

def sharpe_ratio(returns, risk_free_rate=0.02):
    annual_return = np.mean(returns) * 252
    volatility = annualized_volatility(returns)
    return (annual_return - risk_free_rate) / volatility if volatility > 0 else 0

def value_at_risk(returns, confidence=0.95):
    return -np.percentile(returns, (1 - confidence) * 100)


def maximum_drawdown(prices):
    peaks = prices.cummax()
    drawdowns = prices / peaks - 1
    return abs(drawdowns.min())
def benchmark_correlation(returns, benchmark_returns):
    return returns.corr(benchmark_returns)

def downside_deviation(returns):
    return np.sqrt(np.mean(np.minimum(returns, 0)**2) * 252)
def portfolio_beta(returns, benchmark_returns):
    return returns.cov(benchmark_returns) / benchmark_returns.var()
def sortino_ratio(returns, risk_free_rate=0.02):
    downside = downside_deviation(returns)
    if downside == 0:
        return np.nan
    return (returns.mean() * 252 - risk_free_rate) / downside

def annualized_return(returns):
    return returns.mean() * 252

def classify_risk(volatility):
    if volatility < 0.15:
        return "Low"
    elif volatility < 0.30:
        return "Moderate"
    return "High"

def rolling_volatility(returns, window=30):
    return returns.rolling(window).std() * np.sqrt(252)
