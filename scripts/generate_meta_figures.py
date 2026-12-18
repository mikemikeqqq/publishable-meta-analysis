#!/usr/bin/env python3
"""Generate forest, funnel, or predicted-effect figures from tidy CSV data."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
                     "font.size": 12, "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.dpi": 320})


def require(df: pd.DataFrame, cols: set[str]) -> None:
    missing = cols - set(df.columns)
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))

    if df.empty or df[list(cols)].isna().any().any():
        raise ValueError("Required plotting data are empty or missing.")
    numeric = list(cols & {"estimate", "ci_low", "ci_high", "se"})
    if not np.isfinite(df[numeric].to_numpy(dtype=float)).all():
        raise ValueError("Check nonfinite values.")
    if "ci_low" in cols:
        point = df["estimate"].astype(float)
        if ((point < df["ci_low"].astype(float)) | (point > df["ci_high"].astype(float))).any():
            raise ValueError("This plotting format assumes the point lies inside the interval.")


def forest(df: pd.DataFrame, out: Path, title: str | None, null: float = 0) -> None:
    require(df, {"label", "estimate", "ci_low", "ci_high"})
    data = df.copy().reset_index(drop=True)
    y = np.arange(len(data))[::-1]
    est = data["estimate"].astype(float).to_numpy()
    lo = data["ci_low"].astype(float).to_numpy()
    hi = data["ci_high"].astype(float).to_numpy()
    fig_h = max(4.5, 0.34 * len(data) + 1.8)
    fig, ax = plt.subplots(figsize=(8.2, fig_h))
    ax.errorbar(est, y, xerr=[est - lo, hi - est], fmt="o", color="black", capsize=3, linewidth=1)
    ax.axvline(null, color="black", linewidth=0.9, linestyle="--")
    ax.set_yticks(y)
    ax.set_yticklabels(data["label"].astype(str))
    ax.set_xlabel("Effect size")
    ax.set_title(title or "Forest Plot")
    ax.grid(axis="x", linewidth=0.4, alpha=0.5)
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def funnel(df: pd.DataFrame, out: Path, title: str | None) -> None:
    require(df, {"estimate", "se"})
    est = df["estimate"].astype(float).to_numpy()
    se = df["se"].astype(float).to_numpy()
    if (se <= 0).any():
        raise ValueError("Standard errors must be positive.")
    centers = df["pooled"].dropna().astype(float).unique() if "pooled" in df.columns else []
    if len(centers) != 1 or not np.isfinite(centers[0]):
        raise ValueError("Supply one verified model center in the pooled column on the plotting scale.")
    pooled = float(centers[0])
    se_grid = np.linspace(0, se.max() * 1.05, 100)
    fig, ax = plt.subplots(figsize=(7.2, 6.2))
    ax.scatter(est, se, s=28, facecolors="none", edgecolors="black")
    ax.axvline(pooled, color="black", linewidth=1)
    ax.plot(pooled - 1.96 * se_grid, se_grid, color="black", linestyle="--", linewidth=0.8)
    ax.plot(pooled + 1.96 * se_grid, se_grid, color="black", linestyle="--", linewidth=0.8)
    ax.set_ylim(se_grid[-1], 0)
    ax.set_xlabel("Effect size")
    ax.set_ylabel("Standard error")
    ax.set_title(title or "Funnel Plot")
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def predicted(df: pd.DataFrame, out: Path, title: str | None, bars=False, average=None) -> None:
    require(df, {"moderator", "level", "estimate", "ci_low", "ci_high"})
    data = df.copy().reset_index(drop=True)
    labels = data["moderator"].astype(str) + ": " + data["level"].astype(str)
    y = np.arange(len(data))[::-1]
    est = data["estimate"].astype(float).to_numpy()
    lo = data["ci_low"].astype(float).to_numpy()
    hi = data["ci_high"].astype(float).to_numpy()
    fig_h = max(4.5, 0.38 * len(data) + 1.8)
    fig, ax = plt.subplots(figsize=(8.4, fig_h))
    if average is not None:
        if not np.isfinite(average):
            raise ValueError("Use a finite reference value.")
        ax.axvline(average, color="black", linestyle="--", linewidth=1, label="Reference mean")
        ax.legend(loc="upper center", bbox_to_anchor=(.5, -.18), frameon=False)
    if bars:
        if not (data.groupby("moderator")["level"].nunique().eq(2).all()
                and data.groupby("moderator").size().eq(2).all()):
            raise ValueError("Bars require two ordered levels per moderator (low then high).")
        colors = np.where(data.groupby("moderator").cumcount() == 0, "white", "0.72")
        ax.barh(y, est, color=colors, edgecolor="black", height=.64, linewidth=.9)
        ax.errorbar(est, y, xerr=[est-lo, hi-est], fmt="none", color="black", capsize=3)
        span = max(hi.max(), 0) - min(lo.min(), 0) or 1
        for level, value, lower, upper in zip(y, est, lo, hi):
            side = 1 if value >= 0 else -1
            ax.text((upper if side > 0 else lower) + side*.02*span, level, f"{value:.3f}",
                    ha="left" if side > 0 else "right", va="center", fontsize=11)
        marker = 0 if average is None else average
        ax.set_xlim(min(0, lo.min(), marker)-.19*span, max(0, hi.max(), marker)+.19*span)
    else:
        ax.errorbar(est, y, xerr=[est-lo, hi-est], fmt="o", color="black", capsize=3, linewidth=1)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel("Predicted effect on original scale")
    ax.set_title(title or "Predicted Moderator Effects")
    ax.grid(axis="x", linewidth=0.4, alpha=0.5)
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["forest", "funnel", "predicted"])
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--title")
    parser.add_argument("--null", type=float, help="Forest reference, default 0. Use 1 for a raw ratio.")
    parser.add_argument("--bars", action="store_true", help="Prediction pairs, ordered low then high within moderator")
    parser.add_argument("--average", type=float, help="Verified model reference line for predictions")
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.out.resolve():
            raise ValueError("Choose a separate output file.")
        df = pd.read_csv(args.input)
        if args.mode != "predicted" and (args.bars or args.average is not None):
            raise ValueError("--bars and --average are specific to predicted effects.")
        if args.mode != "forest" and args.null is not None:
            raise ValueError("--null is specific to forest plots.")
        if args.mode == "predicted":
            predicted(df, args.out, args.title, args.bars, args.average)
        elif args.mode == "forest":
            forest(df, args.out, args.title, args.null if args.null is not None else 0)
        else:
            funnel(df, args.out, args.title)
        print(f"Wrote {args.out}")
        return 0
    except Exception as exc:
        print(f"Figure generation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
