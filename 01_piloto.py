import random
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from tng import *

N_BLOQUES = 3                      # 3 bloques x 100 = ~300 galaxias
random.seed(1)
P = {"mass_stars__gt": 1.0 * h, "mass_stars__lt": 100.0 * h}

total = get(BASE, {**P, "limit": 1})["count"]
print("elegibles por masa en snap 84:", total)

ids = []
for off in random.sample(range(0, total - 100, 100), N_BLOQUES):
    ids += [r["id"] for r in get(BASE, {**P, "limit": 100, "offset": off})["results"]]

filas = []
for sid in ids:
    try:
        info = get(f"{BASE}{sid}/")
        tr = tree(sid)
    except Exception as e:
        print("fallo", sid, e); continue
    m = info["massinrad_stars"] * 1e10 / h
    ev = [e for e in eventos(tr) if e["mu"] >= 0.1]
    filas.append(dict(sub_id=sid, m_star=m, sfr=info["sfrinrad"],
                      es_pm=bool(ev), **(ev[0] if ev else {})))

df = pd.DataFrame(filas)
df["ssfr"] = df.sfr / df.m_star
pm = df[df.es_pm].copy()
ctrl = df[(~df.es_pm) & (df.sfr > 0)]

n_ctrl, tol_dex, dlog = [], [], []
for _, r in pm.iterrows():
    tol = 0.1
    c = ctrl[np.abs(np.log10(ctrl.m_star / r.m_star)) <= tol]
    if len(c) < 3:
        tol = 0.2
        c = ctrl[np.abs(np.log10(ctrl.m_star / r.m_star)) <= tol]
    n_ctrl.append(len(c)); tol_dex.append(tol)
    ok = r.sfr > 0 and len(c) >= 3
    dlog.append(np.log10(r.ssfr) - np.median(np.log10(c.ssfr)) if ok else np.nan)

pm["n_ctrl"], pm["tol_dex"], pm["dlog_ssfr"] = n_ctrl, tol_dex, dlog
pm["sfr_zero"] = pm.sfr == 0
pm.to_csv("piloto_rol1_snap84.csv", index=False)

print("\n--- EMBUDO ---")
print("elegibles por masa:", total)
print("muestra piloto:", len(df))
print("post-mergers (mu>=0.1, <=3 snaps):", len(pm))
print("con >=3 controles y SFR>0:", int(pm.dlog_ssfr.notna().sum()))

if pm.dlog_ssfr.notna().any():
    plt.hist(pm.dlog_ssfr.dropna(), bins=10)
    plt.xlabel("Δ log10 sSFR"); plt.ylabel("N"); plt.title("Piloto snap 84")
    plt.savefig("fig_dlog_ssfr.png", dpi=150); plt.close()
    plt.scatter(pm.fgas, pm.dlog_ssfr)
    plt.xlabel("f_gas,prog"); plt.ylabel("Δ log10 sSFR"); plt.title("Piloto (N pequeño)")
    plt.savefig("fig_fgas_dlog.png", dpi=150)