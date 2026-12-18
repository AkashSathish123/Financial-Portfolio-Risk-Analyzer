"""Portfolio risk analyzer: equal-weight, daily-rebalanced historical portfolio."""
import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

TICKERS = ['SPY', 'QQQ', 'GLD', 'BND']

def main():
    prices = yf.download(TICKERS, period='3y', auto_adjust=True, progress=False)['Close'].dropna()
    if prices.empty or len(prices) < 30:
        raise ValueError('Insufficient historical price data')
    returns = prices.pct_change().dropna()
    portfolio = returns.mean(axis=1)
    wealth = (1 + portfolio).cumprod()
    drawdown = wealth / wealth.cummax().clip(lower=1) - 1
    volatility = portfolio.std() * np.sqrt(252)
    metrics = pd.Series({'Annualized return': wealth.iloc[-1] ** (252 / len(portfolio)) - 1,
                         'Annualized volatility': volatility,
                         'Sharpe ratio (zero risk-free rate)': portfolio.mean()*252/volatility if volatility else np.nan,
                         'Maximum drawdown': drawdown.min(),
                         'Daily historical 95% VaR (loss)': -portfolio.quantile(.05)})
    print(metrics.to_string())
    metrics.to_csv('risk_metrics.csv', header=['value'])
    returns.corr().to_csv('asset_correlations.csv')
    wealth.plot(title='Equal-weight portfolio growth', ylabel='Growth of $1')
    plt.tight_layout()
    plt.savefig('portfolio_growth.png', dpi=150)
    plt.close()
    drawdown.plot(title='Portfolio drawdown', ylabel='Drawdown')
    plt.tight_layout()
    plt.savefig('portfolio_drawdown.png', dpi=150)
    plt.close()

if __name__ == '__main__':
    main()
