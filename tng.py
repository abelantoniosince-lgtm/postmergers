import os, requests, h5py, numpy as np
from pathlib import Path

H = {"api-key": os.environ["TNG_API_KEY"]}
h = 0.6774
BASE = "https://www.tng-project.org/api/TNG100-1/snapshots/84/subhalos/"
CACHE = Path("data/trees"); CACHE.mkdir(parents=True, exist_ok=True)

def get(url, params=None):
    r = requests.get(url, params=params, headers=H, timeout=120)
    r.raise_for_status()
    return r.json() if r.headers["content-type"].startswith("application/json") else r

def tree(sub_id):
    f = CACHE / f"{sub_id}.hdf5"
    if not f.exists():
        f.write_bytes(get(f"{BASE}{sub_id}/sublink/full.hdf5").content)
    with h5py.File(f, "r") as hf:
        return {k: hf[k][()] for k in hf.keys()}

def stars(tr, i): return tr["SubhaloMassInRadType"][i][4] * 1e10 / h
def gas(tr, i):   return tr["SubhaloMassInRadType"][i][0] * 1e10 / h

def eventos(tr, max_back=3):
    """Recorre la rama principal y devuelve las coalescencias encontradas."""
    off = tr["SubhaloID"][0]
    out, node = [], 0
    for k in range(1, max_back + 1):
        fp = tr["FirstProgenitorID"][node]
        if fp == -1: break
        progs, p = [], fp
        while p != -1:
            progs.append(int(p - off))
            p = tr["NextProgenitorID"][p - off]
        if len(progs) >= 2:
            progs.sort(key=lambda i: -stars(tr, i))
            p1, p2 = progs[0], progs[1]
            m1, m2 = stars(tr, p1), stars(tr, p2)
            if m1 > 0:
                g = gas(tr, p1) + gas(tr, p2)
                out.append(dict(k_snap=k, p1=int(tr["SubfindID"][p1]),
                                p2=int(tr["SubfindID"][p2]), mu=m2 / m1,
                                fgas=g / (g + m1 + m2)))
        node = int(fp - off)
    return out