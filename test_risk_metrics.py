import numpy as np
from risk_metrics import annualized_volatility

def test_volatility():
    returns = np.array([0.01, -0.02, 0.03])
    expected = np.std(returns, ddof=1) * np.sqrt(252)
    assert np.isclose(annualized_volatility(returns), expected)
