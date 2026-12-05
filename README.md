# Triton + Sygonix rullgardinsmotor

3D-printade delar för att montera en Sygonix-rörmotor i ett Hasta Triton-rullgardinsrör
(innerdiameter ca 28,2 mm, fyra invändiga ribbor).

## Delar

| Del | Fil | Beskrivning |
|---|---|---|
| Medbringare | `stl/triton-medbringare.stl` | Sitter på motoraxeln och driver röret via ribbspåren. 28,2 mm, 17,32 mm hög. Metallbrickan från den gamla medbringaren läggs i en ficka – pausa utskriften vid ca 5,2 mm. 18 mm urtag för låsringen i toppen. |
| Krage | `stl/triton-krage.stl` | Snäppring på motorns hals (23,4 mm) som centrerar röret. Hål 23,6 mm, 28,3 mm in i röret, fläns 29,5 × 2 mm, total höjd 7,8 mm, 10 mm öppning – värm den före montering. |
| Cap | `stl/triton-cap.stl` | Ändplugg på sidan utan motor, för den snurrande delen från motorns fäste. Plugg 28,4 mm (presspassning), sköld 40,5 × 3 mm, hål 15,6 mm × 24,2 mm djupt med plan läpp (12 mm hål, 2 mm tjock). Skriv ut med skölden nedåt, 0,2 mm lager. |
| Testring | `stl/triton-testring.stl` | 5 mm ring för att prova passning och ribbvinklar i röret. |
| Ficktest | `stl/triton-brickficka-test.stl` | Testbit för metallbrickans ficka. |

## Källa

- `triton.scad` – parametrisk OpenSCAD-modell med alla delar (`part = "wheel" | "collar" | "cap" | "test_ring" | "plate_test"`).
- `scripts/` – Python-skript (manifold3d + trimesh) som STL-filerna är byggda med. Måtten är desamma som i `.scad`-filen.

Ribbvinklarna (0°, 49°, 180°, 229°) och metallbrickans kontur är uppmätta ur foton och verifierade med testutskrifter.
