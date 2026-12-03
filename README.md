# Rol 1: Muestra física y controles (post-mergers en TNG100-1)

Pipeline para identificar post-mergers con SubLink, reconstruir progenitores,
calcular f_gas,prog y sSFR del remanente, y construir controles emparejados.

## Estado (3 dic 2026)
- Implementado y probado con datos sintéticos: detección de progenitores (`eventos()`),
  μ, f_gas,prog, emparejamiento por M* y Δlog sSFR.
- **Pendiente:** ejecución sobre datos reales de TNG100-1 (bloqueada por la activación de la API key).
- Todos los cortes (snap 84, 1e10-1e12 Msun, μ ≥ 0.1, ≤ 3 snapshots) son **provisionales**.

## Archivos
- `tng.py`: acceso a la API, caché de árboles SubLink, `eventos()`
- `controles.py`: `emparejar()` (controles por M*, Δlog SFR y Δlog sSFR)
- `00_inspeccion.py`: prueba de conexión y de nombres de campos
- `01_piloto.py`: piloto completo (embudo, CSV, figuras)
- `test_eventos.py`, `test_controles.py`: pruebas con datos sintéticos

## Cómo correr
    pip install requests h5py numpy pandas matplotlib
    set TNG_API_KEY=<tu key>
    py 00_inspeccion.py
    py 01_piloto.py

## Decisiones abiertas
Tolerancia de M*, ventana de snapshots tras la coalescencia, instante y apertura
para μ y f_gas (t_max), fusiones múltiples, entorno y estado SF/pasivo en los controles.
