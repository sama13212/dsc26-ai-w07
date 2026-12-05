
from __future__ import annotations

import numpy as np
import pandas as pd


def psi(reference, current, n_bins: int = 10, eps: float = 1e-4) -> float:
    ref = np.asarray(reference, dtype=float)
    cur = np.asarray(current, dtype=float)

    ref = ref[~np.isnan(ref)]
    cur = cur[~np.isnan(cur)]

    if len(ref) == 0 or len(cur) == 0:
        raise ValueError("Reference and current must not be empty.")

    if n_bins < 1:
        raise ValueError("n_bins must be positive.")

    edges = np.unique(
        np.quantile(ref, np.linspace(0, 1, n_bins + 1))[1:-1]
    )

    ref_bins = np.searchsorted(edges, ref, side="right")
    cur_bins = np.searchsorted(edges, cur, side="right")

    n = len(edges) + 1

    ref_counts = np.bincount(ref_bins, minlength=n)
    cur_counts = np.bincount(cur_bins, minlength=n)

    r = np.maximum(ref_counts / len(ref), eps)
    c = np.maximum(cur_counts / len(cur), eps)

    return float(np.sum((c - r) * np.log(c / r)))


def categorical_psi(reference, current, eps: float = 1e-4) -> float:
    ref = pd.Series(reference).dropna().astype(str)
    cur = pd.Series(current).dropna().astype(str)

    if len(ref) == 0 or len(cur) == 0:
        raise ValueError("Reference and current must not be empty.")

    categories = sorted(set(ref) | set(cur))

    ref_counts = ref.value_counts().reindex(categories, fill_value=0)
    cur_counts = cur.value_counts().reindex(categories, fill_value=0)

    r = np.maximum(ref_counts.to_numpy() / len(ref), eps)
    c = np.maximum(cur_counts.to_numpy() / len(cur), eps)

    return float(np.sum((c - r) * np.log(c / r)))


def drift_report(
    ref_df,
    cur_df,
    numeric: list[str],
    categorical: list[str],
    threshold: float = 0.2
) -> dict:

    columns = {}

    for col in numeric + categorical:
        ref = ref_df[col]
        cur = cur_df[col]

        missing_rate_ref = float(ref.isna().mean())
        missing_rate_cur = float(cur.isna().mean())

        if col in numeric:
            score = psi(ref, cur)
        else:
            score = categorical_psi(ref, cur)

        drifted = (
            score >= threshold
            or abs(missing_rate_cur - missing_rate_ref) >= 0.1
        )

        columns[col] = {
            "psi": score,
            "missing_rate_ref": missing_rate_ref,
            "missing_rate_cur": missing_rate_cur,
            "drifted": bool(drifted)
        }

    drifted_columns = sorted(
        col for col, values in columns.items()
        if values["drifted"]
    )

    return {
        "columns": columns,
        "drifted_columns": drifted_columns
    }
