# Triton + Sygonix rullgardinsmotor

3D-printade delar för att montera en Sygonix-rörmotor i ett Hasta Triton-rullgardinsrör
(innerdiameter ca 28,2 mm, fyra invändiga ribbor).

## Delar

| Del | Fil | Beskrivning |
|---|---|---|
| Medbringare | `stl/triton-medbringare.stl` | Sitter på motoraxeln och driver röret via ribbspåren. 28,2 mm, 17,32 mm hög. Metallbrickan från den gamla medbringaren läggs i en ficka – pausa utskriften vid ca 5,2 mm. 18 mm urtag för låsringen i toppen. |
| Krage | `stl/triton-krage.stl` | Snäppring på motorns hals (23,4 mm) som centrerar röret. Hål 23,6 mm, 28,3 mm in i röret, fläns 29,5 × 2 mm, total höjd 7,0 mm, 8 mm öppning – värm den före montering. |
| Cap | `stl/triton-cap.stl` | Ändplugg på sidan utan motor, för den snurrande delen från motorns fäste. Plugg 28,4 mm (presspassning), sköld 40,5 × 3 mm, hål 15,6 mm som från 22,55 mm djup smalnar av i 45° till 12 mm, totallängd 25,4 mm. Skriv ut med skölden nedåt, inga stöd behövs. |
| Väggplugg | `stl/triton-vaggplugg.stl` | Plugg för stjärnhålet i motorns ändar (11,2 mm över flikarna, flikbredd 2,47 mm): 7 tänder, 16 mm in i motorn, med en rektangulär tunga på 12 × 9,6 × 5 mm. Skrivs ut liggande på sin plana sida så att lagren går längs axeln; solid fyllning och brim. Två behövs. |
| Vägghållare | `stl/triton-vagghallare-a.stl`, `-b.stl` | Rund skiva, 48 mm, som skruvas på väggen (3 hål för 4 mm försänkt skruv). Ingen rygg – väggen är rygg – så motorns ändyta hamnar 5,2 mm från väggen. Pluggens tunga förs in framifrån och sjunker 4 mm ner i sitt säte. `-b` är spegelvänd för andra väggen. Otestad. |
| Täckplugg | `stl/triton-vagghallare-lock.stl` | Fyller hållarens öppning och utrymmet ovanför tungan, så att öppningen inte syns och tungan inte kan lyftas ur. Snäpper fast med en fjädrande arm. Vänd den för andra väggen. Två behövs. Otestad. |
| Jigg | `stl/triton-vagghallare-jigg.stl` | Vagga för att få hållaren i våg: ställ jiggen på ett vattenpass mot väggen, lägg hållaren i bågen med jiggens tunga i spåret. Alla tre skruvarna går att dra med jiggen på plats. Passar båda hållarna. Otestad. |
| Takhållare (utkast) | `stl/triton-takhallare-*.stl` | Tidigare idé: originalfästets övre flik skjuts in framifrån i en ficka i taket och landar med sina hål över två kullar. `-a`/`-b` är höger/vänster med skruvhål och ben mot väggen, `-test` är utan. Flera mått är uppskattade; ersatt av väggpluggen ovan. |
| Testring | `stl/triton-testring.stl` | 5 mm ring för att prova passning och ribbvinklar i röret. |
| Ficktest | `stl/triton-brickficka-test.stl` | Testbit för metallbrickans ficka. |

## Skriva ut medbringaren

Medbringaren återanvänder metallbrickan från den gamla medbringaren – det är den som överför momentet från motoraxeln.

1. Ta ur metallbrickan (korsformad, 22 mm, 2 mm tjock) ur den gamla medbringaren.
2. Lägg in en paus i slicern på det första lagret som täcker brickans ficka, ca 5,2 mm upp. STL-filen innehåller ingen paus – hitta lagret i förhandsvisningen.
3. När skrivaren pausar: lägg brickan i fickan och fortsätt utskriften så att den byggs in.

Skriv gärna ut `stl/triton-brickficka-test.stl` först för att kontrollera att brickan passar i fickan.

## Källa

- `triton.scad` – parametrisk OpenSCAD-modell med alla delar (`part = "wheel" | "collar" | "cap" | "wall_plug" | "wall_cradle" | "wall_cover" | "wall_jig" | "holder" | "test_ring" | "plate_test"`).
- `scripts/` – Python-skript (manifold3d + trimesh) som STL-filerna är byggda med. Måtten är desamma som i `.scad`-filen.

Ribbvinklarna (0°, 49°, 180°, 229°) och metallbrickans kontur är uppmätta ur foton och verifierade med testutskrifter.
