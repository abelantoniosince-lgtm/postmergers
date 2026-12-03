import numpy as np, pandas as pd

def emparejar(pm, pool, tols=(0.1, 0.2), min_ctrl=3):
    """pm y pool con columnas m_star y sfr. El pool = galaxias sin fusión elegible."""
    pool = pool[pool.sfr > 0]
    lm = np.log10(pool.m_star.values)
    lsfr = np.log10(pool.sfr.values)
    lssfr = lsfr - lm
    out = []
    for _, r in pm.iterrows():
        res = dict(n_ctrl=0, tol_dex=np.nan, dlog_sfr=np.nan, dlog_ssfr=np.nan)
        for tol in tols:
            sel = np.abs(lm - np.log10(r.m_star)) <= tol
            if sel.sum() >= min_ctrl:
                res["n_ctrl"], res["tol_dex"] = int(sel.sum()), tol
                if r.sfr > 0:   # SFR nula se reporta aparte, no entra al log
                    res["dlog_sfr"] = np.log10(r.sfr) - np.median(lsfr[sel])
                    res["dlog_ssfr"] = np.log10(r.sfr / r.m_star) - np.median(lssfr[sel])
                break
        out.append(res)
    return pd.DataFrame(out, index=pm.index)