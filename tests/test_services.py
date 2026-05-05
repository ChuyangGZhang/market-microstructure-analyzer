import numpy as np
from backend.app.services.microstructure import (
    calculate_kyle_lambda, calculate_amihud_illiquidity,
    calculate_roll_spread, calculate_order_imbalance,
)
from backend.app.utils.indicators import ema, vwap, bollinger_bands

def test_kyle_lambda():
    prices = np.array([100, 100.5, 101, 100.8, 101.2])
    volumes = np.array([1000, 1500, 2000, 800, 1200])
    lam = calculate_kyle_lambda(prices, volumes)
    assert isinstance(lam, float)

def test_amihud():
    returns = np.array([0.01, -0.005, 0.008, -0.002, 0.003])
    volumes = np.array([1e6, 1.2e6, 0.8e6, 1e6, 1.1e6])
    illiq = calculate_amihud_illiquidity(returns, volumes)
    assert illiq >= 0

def test_roll_spread():
    np.random.seed(42)
    prices = 100 + np.cumsum(np.random.randn(100) * 0.1)
    spread = calculate_roll_spread(prices)
    assert isinstance(spread, float)
    assert spread >= 0

def test_order_imbalance():
    assert calculate_order_imbalance(100, 100) == 0.0
    assert calculate_order_imbalance(150, 50) == 0.5
    assert calculate_order_imbalance(0, 0) == 0.0

def test_ema():
    data = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    result = ema(data, 3)
    assert len(result) == 5
    assert result[-1] > result[0]

def test_vwap_calculation():
    prices = np.array([100, 101, 102, 101, 100])
    volumes = np.array([1000, 2000, 1500, 1000, 500])
    result = vwap(prices, volumes)
    assert len(result) == 5
    assert result[-1] > 0
