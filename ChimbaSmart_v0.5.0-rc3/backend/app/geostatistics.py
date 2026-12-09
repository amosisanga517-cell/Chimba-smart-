"""Reusable exploratory geostatistical diagnostics.

This module intentionally reports software diagnostics only. It does not
certify geological continuity or Mineral Resource classification.
"""
from __future__ import annotations

import math
from typing import Iterable

import numpy as np
from scipy.optimize import curve_fit


def descriptive_statistics(values: Iterable[float]) -> dict:
    data = np.asarray([float(v) for v in values if math.isfinite(float(v))], dtype=float)
    if not data.size:
        return {"count": 0}
    qs = np.percentile(data, [25, 50, 75])
    mean = float(data.mean())
    variance = float(data.var(ddof=1)) if len(data) > 1 else 0.0
    return {
        "count": int(data.size),
        "minimum": float(data.min()),
        "maximum": float(data.max()),
        "mean": mean,
        "median": float(qs[1]),
        "q1": float(qs[0]),
        "q3": float(qs[2]),
        "variance": variance,
        "standard_deviation": math.sqrt(max(variance, 0.0)),
        "coefficient_of_variation": math.sqrt(max(variance, 0.0)) / mean if mean != 0 else None,
        "skewness": float(np.mean(((data - mean) / math.sqrt(variance)) ** 3)) if variance > 0 else 0.0,
    }


def histogram(values: Iterable[float], bins: int = 10) -> dict:
    data = np.asarray([float(v) for v in values if math.isfinite(float(v))], dtype=float)
    if not data.size:
        return {"counts": [], "edges": []}
    bins = min(max(int(bins), 1), 100)
    counts, edges = np.histogram(data, bins=bins)
    return {"counts": counts.astype(int).tolist(), "edges": edges.astype(float).tolist()}


def cell_declustering(points: np.ndarray, values: np.ndarray, cell_size: float) -> dict:
    """Approximate two-dimensional rectangular cell declustering weights."""
    points = np.asarray(points, dtype=float)
    values = np.asarray(values, dtype=float)
    if points.ndim != 2 or points.shape[1] < 2 or len(points) != len(values) or len(points) < 2:
        raise ValueError("Declustering requires at least 2 XY points and matching values")
    if not math.isfinite(cell_size) or cell_size <= 0:
        raise ValueError("Declustering cell_size_m lazima iwe > 0")
    indices = np.floor((points[:, :2] - points[:, :2].min(axis=0)) / cell_size).astype(int)
    _, inverse, counts = np.unique(indices, axis=0, return_inverse=True, return_counts=True)
    weights = 1.0 / counts[inverse]
    weights *= len(weights) / weights.sum()
    return {
        "cell_size_m": float(cell_size),
        "occupied_cells": int(len(counts)),
        "declustering_weight_mean": float(weights.mean()),
        "declustering_weight_sum": float(weights.sum()),
        "weights": weights.tolist(),
        "declustered_mean": float(np.sum(weights * values) / np.sum(weights)),
    }


def experimental_variogram(points: np.ndarray, values: np.ndarray, max_lag: float | None = None,
                           lag_count: int = 10, azimuth_deg: float | None = None,
                           tolerance_deg: float = 22.5) -> dict:
    points = np.asarray(points, dtype=float)
    values = np.asarray(values, dtype=float)
    if points.ndim != 2 or points.shape[1] < 2 or len(points) != len(values) or len(points) < 3:
        raise ValueError("Variography requires at least 3 XY points and matching values")
    xy = points[:, :2]
    n = len(xy)
    lags = []
    gammas = []
    pair_counts = []
    pair_x = []
    pair_y = []
    if max_lag is None:
        max_lag = float(np.max(np.linalg.norm(xy[:, None, :] - xy[None, :, :], axis=2)) * 0.5)
    max_lag = float(max_lag)
    if not math.isfinite(max_lag) or max_lag <= 0:
        raise ValueError("max_lag_m lazima iwe > 0")
    lag_count = min(max(int(lag_count), 2), 50)
    edges = np.linspace(0.0, max_lag, lag_count + 1)
    direction = None if azimuth_deg is None else math.radians(float(azimuth_deg) % 360.0)
    tolerance = math.radians(max(float(tolerance_deg), 0.0))
    for low, high in zip(edges[:-1], edges[1:]):
        gamma_values = []
        selected_lag = []
        for i in range(n):
            for j in range(i + 1, n):
                delta = xy[j] - xy[i]
                distance = float(np.linalg.norm(delta))
                if distance <= low or distance > high:
                    continue
                if direction is not None:
                    if distance <= 1e-12:
                        continue
                    angle = math.atan2(delta[0], delta[1]) % (2 * math.pi)
                    angular_delta = abs((angle - direction + math.pi) % (2 * math.pi) - math.pi)
                    if angular_delta > tolerance:
                        continue
                gamma_values.append((float(values[i]) - float(values[j])) ** 2 / 2.0)
                selected_lag.append(distance)
        if gamma_values:
            lags.append(float(np.mean(selected_lag)))
            gammas.append(float(np.mean(gamma_values)))
            pair_counts.append(len(gamma_values))
            pair_x.append(float(np.mean([p for p in selected_lag])))
            pair_y.append(float(gammas[-1]))
    if len(lags) < 2:
        raise ValueError("Variogram bins hazina jozi mbili; punguza/ongeza lag_count au upe max_lag")
    return {
        "lags_m": lags,
        "semivariance": gammas,
        "pair_counts": pair_counts,
        "azimuth_deg": azimuth_deg,
        "tolerance_deg": tolerance_deg,
        "model": "experimental",
        "limitations": ["Experimental variogram diagnostics are exploratory.", "No anisotropy or geological-domain approval is assumed."],
    }


def _model(x, nugget, sill, range_m, model):
    x = np.asarray(x, dtype=float)
    nugget = float(nugget)
    partial_sill = max(float(sill) - nugget, 0.0)
    range_m = max(float(range_m), 1e-12)
    h = x / range_m
    if model == "spherical":
        y = np.where(h <= 1.0, nugget + partial_sill * (1.5 * h - 0.5 * h ** 3), nugget + partial_sill)
    elif model == "exponential":
        y = nugget + partial_sill * (1.0 - np.exp(-3.0 * h))
    elif model == "gaussian":
        y = nugget + partial_sill * (1.0 - np.exp(-3.0 * h ** 2))
    else:
        raise ValueError("Variogram model must be spherical, exponential or gaussian")
    return y


def fit_variogram(lags: Iterable[float], semivariance: Iterable[float],
                  model: str = "spherical") -> dict:
    lags = np.asarray([float(v) for v in lags], dtype=float)
    gamma = np.asarray([float(v) for v in semivariance], dtype=float)
    model = str(model).lower()
    if model not in ("spherical", "exponential", "gaussian"):
        raise ValueError("Variogram model must be spherical, exponential or gaussian")
    if len(lags) != len(gamma) or len(lags) < 2:
        raise ValueError("Variogram fit requires at least 2 matching lag/semivariance values")
    if len(lags) == 2:
        gamma_max=max(float(gamma.max()),1e-6)
        range_max=max(float(lags.max())*2.0,1e-6)
        candidates=[]
        for nugget in (0.0,min(float(gamma.min()),gamma_max*0.5)):
            for sill in (gamma_max,gamma_max*1.25,max(float(gamma.mean()),gamma_max)):
                for range_m in (float(lags.max()),range_max,max(float(lags.max())*0.5,1e-6)):
                    predicted=_model(lags,nugget,sill,range_m,model)
                    rmse=float(np.sqrt(np.mean((gamma-predicted)**2)))
                    candidates.append((rmse,nugget,sill,range_m,predicted))
        rmse,nugget,sill,range_m,predicted=min(candidates,key=lambda row:row[0])
        residual=gamma-predicted
        return {
            'model':model,'nugget':float(nugget),'sill':float(sill),
            'partial_sill':float(sill-nugget),'range_m':float(range_m),
            'fitted_parameters':[float(nugget),float(sill),float(range_m)],
            'sse':float(np.sum(residual**2)),'rmse':float(rmse),
            'mean_error':float(residual.mean()),'covariance_trace':None,
            'predicted_semivariance':predicted.tolist(),
            'fit_confidence':'insufficient_variogram_lags','fit_warning':'Only 2 experimental variogram lags were available; fitted parameters are not robust.',
        }
    initial_sill = max(float(gamma.max()), float(np.mean(gamma)), 1e-6)
    bounds = ([0.0, 0.0, max(float(lags.max()) * 0.01, 1e-6)],
              [initial_sill * 10.0, initial_sill * 10.0, float(lags.max()) * 10.0])
    try:
        params, covariance = curve_fit(
            lambda x, nugget, sill, range_m: _model(x, nugget, sill, range_m, model),
            lags, gamma, p0=[0.0, initial_sill, max(float(lags.max()), 1e-6)],
            bounds=bounds, maxfev=20_000,
        )
    except Exception as exc:
        raise ValueError("Variogram model could not be fitted from these diagnostics") from exc
    predicted = _model(lags, *params, model)
    residual = gamma - predicted
    sse = float(np.sum(residual ** 2))
    rmse = float(np.sqrt(np.mean(residual ** 2)))
    mean_error = float(residual.mean())
    return {
        "model": model,
        "nugget": float(params[0]),
        "sill": float(params[1]),
        "partial_sill": float(params[1] - params[0]),
        "range_m": float(params[2]),
        "fitted_parameters": [float(params[0]), float(params[1]), float(params[2])],
        "sse": sse,
        "rmse": rmse,
        "mean_error": mean_error,
        "covariance_trace": float(np.trace(covariance)) if covariance is not None else None,
        "predicted_semivariance": predicted.tolist(),
    }
