"""Technical analysis indicator utilities."""
import numpy as np

def ema(data: np.ndarray, period: int) -> np.ndarray:
    alpha = 2 / (period + 1)
    result = np.zeros_like(data)
    result[0] = data[0]
    for i in range(1, len(data)):
        result[i] = alpha * data[i] + (1 - alpha) * result[i - 1]
    return result

def bollinger_bands(data: np.ndarray, period: int = 20, std_dev: float = 2.0):
    sma = np.convolve(data, np.ones(period) / period, mode='valid')
    rolling_std = np.array([np.std(data[i:i+period]) for i in range(len(data) - period + 1)])
    upper = sma + std_dev * rolling_std
    lower = sma - std_dev * rolling_std
    return sma, upper, lower

def vwap(prices: np.ndarray, volumes: np.ndarray) -> np.ndarray:
    cumulative_pv = np.cumsum(prices * volumes)
    cumulative_v = np.cumsum(volumes)
    return np.where(cumulative_v > 0, cumulative_pv / cumulative_v, 0)
