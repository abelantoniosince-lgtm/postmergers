import numpy as np, pandas as pd
from controles import emparejar

rng = np.random.default_rng(0)
m = 10 ** rng.uniform(10, 11, 500)
pool = pd.DataFrame({"m_star": m, "sfr": m * 1e-10})        # sSFR constante = 1e-10
pm = pd.DataFrame({"m_star": [3e10, 3e10, 3e10],
                   "sfr":    [3e10 * 1e-9, 0.0, 3e10 * 1e-10]})

r = emparejar(pm, pool)
assert abs(r.dlog_ssfr[0] - 1) < 1e-6      # 10x más sSFR -> +1 dex
assert np.isnan(r.dlog_ssfr[1])             # SFR = 0 no entra al log
assert abs(r.dlog_ssfr[2]) < 1e-6           # igual a los controles -> 0

sin = emparejar(pd.DataFrame({"m_star": [1e13], "sfr": [1.0]}), pool)
assert sin.n_ctrl[0] == 0                    # sin controles -> NaN, no inventa
print("OK: emparejamiento y Δlog se comportan como se espera")