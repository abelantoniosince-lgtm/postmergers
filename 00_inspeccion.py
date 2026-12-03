from tng import *

r = get(BASE, {"mass_stars__gt": 1.0*h, "mass_stars__lt": 100.0*h, "limit": 1})
print("elegibles por masa en snap 84:", r["count"])

s = get(r["results"][0]["url"])
print("\nCampos del subhalo:\n", sorted(s.keys()))
print("\nValores clave:", {k: s[k] for k in s if "rad" in k or k in ("id", "snap", "mass_stars", "sfr")})

tr = tree(s["id"])
print("\nCampos del árbol:\n", {k: tr[k].shape for k in tr})