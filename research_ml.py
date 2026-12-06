"""
Study 136: a machine-learning model of QQQ's next half hour (Study 17, queued since Dec 5), with the unseen
half kept truly unseen.

Rules (written 2026-12-06, before the first run).
  Rows      every half-hour decision 10:00 to 15:30 (12 a day), QQQ, full-market minute bars.
  Features  (all known at the decision minute) return since the open; since the prior close; over the last
            30 and 60 minutes; distance from VWAP; position inside the noise band ((price - mid) / width);
            close location of the last 30 minute bars (Study 71); up-volume share of the last 30 minutes;
            last 30 minutes' volume against its 14-day norm; today's minute noise against its 14-day norm;
            minute of the day; yesterday's return; the opening gap; the live band rule's answer (-1, 0, +1);
            sigma30.
  Target    did QQQ rise from this decision to the next one (15:55 for the 15:30 decision)?
  Model     scikit-learn HistGradientBoostingClassifier, fixed settings: max_depth 3, learning_rate 0.05,
            max_iter 200, l2_regularization 1.0, random_state 0. No tuning.
  Training  older half (to Apr 2024), walk-forward: each year from 2018 is predicted by a model trained
            on every earlier year only. Unseen half (May 2024 on): ONE model trained on the whole older
            half, frozen, never refit.
  A  the model alone: long if P(up) > 0.55, short if below 0.45, else flat; held to the next decision;
     flat 15:55. Live sizing at 1x, $0.0045 a share, harsh +1 bp
  B  LIVE-Q (the live QQQ seat) with the model as one more entry filter: a new long needs P(up) > 0.5,
     a new short P(up) < 0.5                                                                    (2 trials)

  python research_ml.py                          # on GitHub; writes results/ml_*
  python research_ml.py --csv-dir DIR            # offline: DIR/QQQ.csv; writes to /tmp
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import research_common as R
import strategy as S
from research_batch import FLAT, LAST_DEC, Sym, orders, run, summarize
from research_batch2 import cl_win, live2, prevc

ROOT = Path(__file__).parent
DECS = list(range(30, LAST_DEC + 1, 30))
MODEL = dict(max_depth=3, learning_rate=0.05, max_iter=200, l2_regularization=1.0, random_state=0)


def features(X: Sym) -> pd.DataFrame:
    C, V = X.C, X.V
    up = V.where(C > prevc(X), 0.0)
    v30 = V.T.rolling(30, min_periods=1).sum().T
    upshare = (up.T.rolling(30, min_periods=1).sum().T / v30.replace(0, np.nan)).fillna(0.5)
    relv = v30 / v30.rolling(14).mean().shift(1)
    noise = X.feat("noise")
    press = cl_win(X, 30)
    rows = []
    for d in X.days:
        ub, lb, o = X.bands[d]
        c, vw = C.loc[d].values, X.VW.loc[d].values
        pc = X.daily.at[d, "prev_close"]
        prev_ret = X.daily["ret"].shift(1).get(d, np.nan)
        ref = noise["ref"].get(d, np.nan)
        for m in DECS:
            nxt = m + 30 if m < LAST_DEC else FLAT
            p = c[m - 1]
            rows.append({
                "date": d, "m": m,
                "ret_open": p / o - 1, "ret_prev": p / pc - 1,
                "ret30": p / (c[m - 31] if m > 30 else o) - 1, "ret60": p / (c[m - 61] if m > 60 else o) - 1,
                "vwap_dist": p / vw[m - 1] - 1,
                "band_pos": (p - (ub[m - 1] + lb[m - 1]) / 2) / max(ub[m - 1] - lb[m - 1], 1e-9),
                "press": press.at[d, m], "upshare": upshare.at[d, m], "relvol": relv.at[d, m],
                "noise_rel": noise["today"].at[d, m] / ref if np.isfinite(ref) and ref > 0 else np.nan,
                "minute": m, "prev_ret": prev_ret, "gap": o / pc - 1,
                "rule": S.decide(p, ub[m - 1], lb[m - 1], vw[m - 1]), "s30": float(X.s30[d]),
                "y": int(c[nxt - 1] > p),
            })
    return pd.DataFrame(rows)


def predict(df: pd.DataFrame) -> pd.Series:
    from sklearn.ensemble import HistGradientBoostingClassifier
    cols = [c for c in df.columns if c not in ("date", "m", "y")]
    dt = pd.to_datetime(df["date"])
    prob = pd.Series(np.nan, index=df.index)
    pick = dt < pd.Timestamp(R.UNSEEN_FROM)
    for y in range(2018, R.UNSEEN_FROM.year + 1):
        test = pick & (dt.dt.year == y)
        train = dt < pd.Timestamp(f"{y}-01-01")
        if test.any() and train.sum() > 1000:
            mdl = HistGradientBoostingClassifier(**MODEL).fit(df.loc[train, cols], df.loc[train, "y"])
            prob[test] = mdl.predict_proba(df.loc[test, cols])[:, 1]
            print(f"{y}: trained on {int(train.sum())} rows, predicted {int(test.sum())}", flush=True)
    mdl = HistGradientBoostingClassifier(**MODEL).fit(df.loc[pick, cols], df.loc[pick, "y"])
    prob[~pick] = mdl.predict_proba(df.loc[~pick, cols])[:, 1]
    print(f"unseen half: one frozen model trained on {int(pick.sum())} rows, predicted {int((~pick).sum())}", flush=True)
    return prob


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv-dir")
    args = ap.parse_args()
    out = Path("/tmp/ml_offline") if args.csv_dir else ROOT / "results"
    X = Sym("QQQ", args.csv_dir)
    df = features(X)
    df["p"] = predict(df)
    P = {(r.date, r.m): r.p for r in df.itertuples() if np.isfinite(r.p)}
    days = [d for d in X.days if (d, 30) in P]
    acc = df.dropna(subset=["p"])
    hit = ((acc["p"] > 0.5) == (acc["y"] == 1))
    dt = pd.to_datetime(acc["date"])
    old, new = hit[dt < pd.Timestamp(R.UNSEEN_FROM)].mean(), hit[dt >= pd.Timestamp(R.UNSEEN_FROM)].mean()

    def model_alone(d):
        pos, out_ = 0.0, np.zeros(S.SESSION_MINUTES)
        for m in range(30, FLAT):
            if m in DECS:
                p = P.get((d, m), 0.5)
                pos = 1.0 if p > 0.55 else -1.0 if p < 0.45 else 0.0
            out_[m - 1] = pos
        return out_

    def f_model(X_, d, m, r):
        p = P.get((d, m), 0.5)
        return p > 0.5 if r > 0 else p < 0.5

    base = {d: live2(X, d) for d in days}
    A = {d: model_alone(d) for d in days}
    B = {d: live2(X, d, filts=(cl_filter, f_model)) for d in days}
    rows, cols = [("LIVE-Q (baseline, same days)", run(X, base, 0.0), run(X, base, X.harsh), orders(base))], {}
    for name, pos in (("A: model alone", A), ("B: LIVE-Q + model agrees", B)):
        real, harsh = run(X, pos, 0.0), run(X, pos, X.harsh)
        rows.append((name, real, harsh, orders(pos)))
        cols[f"{name} (real)"], cols[f"{name} (harsh)"] = real, harsh
    summarize(136, "machine-learning model of QQQ's next half hour", rows, out, pd.DataFrame(cols),
              f" Direction right {old:.1%} of the time on the older half (walk-forward), {new:.1%} on the unseen half "
              f"(frozen model); 50% is a coin flip. Days from 2018 (the first model needs two years of rows).")
    import shutil
    t = (out / "batch_s136_summary.md").read_text().replace("(top of research_batch.py)", "(top of research_ml.py)")
    (out / "ml_summary.md").write_text(t)
    (out / "batch_s136_summary.md").unlink()
    shutil.move(out / "batch_s136_daily_returns.csv", out / "ml_daily_returns.csv")


def cl_filter(X, d, m, r):
    c = cl_win(X, 30).at[d, m]
    return c > 0.5 if r > 0 else c < 0.5


if __name__ == "__main__":
    main()
