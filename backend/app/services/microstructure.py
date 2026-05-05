"""Real-time market microstructure metric computations."""
import numpy as np
from datetime import datetime, timezone
from app.models.schemas import MicrostructureMetrics

async def compute_metrics(symbol: str) -> MicrostructureMetrics:
    # TODO: Connect to live data feed and compute real metrics
    return MicrostructureMetrics(
        symbol=symbol.upper(),
        timestamp=datetime.now(timezone.utc),
        bid_ask_spread=0.0,
        effective_spread=0.0,
        realized_spread=0.0,
        price_impact=0.0,
        order_imbalance=0.0,
        vwap=0.0,
    )

def calculate_kyle_lambda(prices: np.ndarray, volumes: np.ndarray) -> float:
    """Estimate Kyle's lambda (price impact coefficient)."""
    if len(prices) < 2:
        return 0.0
    delta_p = np.diff(prices)
    signed_volume = volumes[1:] * np.sign(delta_p)
    if np.var(signed_volume) == 0:
        return 0.0
    lambda_est = np.cov(delta_p, signed_volume)[0, 1] / np.var(signed_volume)
    return float(lambda_est)

def calculate_amihud_illiquidity(returns: np.ndarray, volumes: np.ndarray) -> float:
    """Amihud illiquidity ratio: avg(|return| / volume)."""
    mask = volumes > 0
    if not mask.any():
        return 0.0
    return float(np.mean(np.abs(returns[mask]) / volumes[mask]))

def calculate_roll_spread(prices: np.ndarray) -> float:
    """Roll's implied spread estimator."""
    if len(prices) < 3:
        return 0.0
    delta_p = np.diff(prices)
    cov = np.cov(delta_p[:-1], delta_p[1:])[0, 1]
    if cov >= 0:
        return 0.0
    return float(2 * np.sqrt(-cov))

def calculate_order_imbalance(bid_volume: float, ask_volume: float) -> float:
    """Order imbalance ratio."""
    total = bid_volume + ask_volume
    if total == 0:
        return 0.0
    return (bid_volume - ask_volume) / total
