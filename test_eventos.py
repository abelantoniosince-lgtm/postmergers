import os
os.environ.setdefault("TNG_API_KEY", "x")   # tng.py la exige al importar
import numpy as np
from tng import eventos, h

for intercambio in (False, True):           # prueba también el orden de los progenitores
    M = np.zeros((4, 6))
    m_a, m_b = (2.0 * h, 0.6 * h) if not intercambio else (0.6 * h, 2.0 * h)
    M[1, 4], M[2, 4] = m_a, m_b             # estrellas
    M[1, 0], M[2, 0] = 1.0 * h, 0.5 * h     # gas
    tr = {
        "SubhaloID": np.array([100, 101, 102, 103]),
        "SubfindID": np.array([5000, 4000, 4100, 3000]),
        "FirstProgenitorID": np.array([101, 103, -1, -1]),
        "NextProgenitorID": np.array([-1, 102, -1, -1]),
        "SubhaloMassInRadType": M,
    }
    ev = eventos(tr)
    print(ev)
    assert len(ev) == 1 and ev[0]["k_snap"] == 1
    assert abs(ev[0]["mu"] - 0.3) < 1e-6
    assert abs(ev[0]["fgas"] - 0.3659) < 1e-3
print("OK: eventos() se comporta como se espera")