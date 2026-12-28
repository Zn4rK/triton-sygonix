# Triton + Sygonix rullgardinsmotor

3D-printade delar för att montera en Sygonix-rörmotor i ett Hasta Triton-rullgardinsrör
(innerdiameter ca 28,2 mm, fyra invändiga ribbor).

## Delar

| Del | Fil | Beskrivning |
|---|---|---|
| Medbringare | `stl/triton-medbringare.stl` | Sitter på motoraxeln och driver röret via ribbspåren. 28,2 mm, 17,32 mm hög. Metallbrickan från den gamla medbringaren läggs i en ficka – pausa utskriften vid ca 5,2 mm. 18 mm urtag för låsringen i toppen. |
| Krage | `stl/triton-krage.stl` | Snäppring på motorns hals (23,4 mm) som centrerar röret. Hål 23,6 mm, 28,3 mm in i röret, fläns 29,5 × 2 mm, total höjd 7,0 mm, 8 mm öppning – värm den före montering. |
| Cap | `stl/triton-cap.stl` | Ändplugg på sidan utan motor, för den snurrande delen från motorns fäste. Plugg 28,4 mm (presspassning), sköld 40,5 × 3 mm, hål 15,6 mm som från 22,55 mm djup smalnar av i 45° till 12 mm, totallängd 25,4 mm. Skriv ut med skölden nedåt, inga stöd behövs. |
| Väggplugg | `stl/triton-vaggplugg.stl` | Motorsidan. Plugg för stjärnhålet i motorns ände (11,2 mm över flikarna, flikbredd 2,47 mm): 7 tänder, 16 mm in i motorn, med en tunga på 12 × 7,2 × 4 mm som är symmetrisk kring axeln. Skrivs ut liggande på sin plana sida så att lagren går längs axeln; solid fyllning och brim. |
| Vägghållare, motorsidan | `stl/triton-vagghallare-a.stl`, `-b.stl` | Rund skiva, 48 mm, 4,2 mm tjock, utan rygg (väggen är rygg). Tre hål för 4 mm försänkt skruv med 120° delning. Pluggens tunga förs in framifrån och sjunker 7,5 mm ner i ett säte som omsluter den, så den varken glider eller vrider sig. `-b` är spegelvänd för andra väggen. |
| Lock, motorsidan | `stl/triton-vagghallare-lock.stl` | Solid bit som fyller öppningen så att den inte syns. Hålls av friktion (två ribbor mot kanalens tak) och har en snedskuren glipa undertill för att bändas ut med en liten skruvmejsel. Vänd den för andra väggen. |
| Cap, skruvsidan | `stl/triton-cap-skruv.stl` | Ändplugg på sidan utan motor, för väggfästet. En M5 insexskruv (skalle 7,8 × 4,9 mm) dras in i det genomgående 4,5 mm-hålet och skär egna gängor (gängan mäter 4,6 mm); skallen sticker ut och är axeln. Plugg 28,4 mm, sköld 40,5 × 3 mm. Skriv ut med skölden nedåt. Otestad. |
| Vägghållare, skruvsidan | `stl/triton-vagghallare-skruv-a.stl`, `-b.stl` | Som motorsidans, men 5,1 mm tjock och med en 8 mm bred ränna med rund botten där skruvskallen ligger och snurrar. Ta den som är spegelvänd mot motorsidans. Otestad. |
| Lock, skruvsidan | `stl/triton-vagghallare-skruv-lock.stl` | Som motorsidans lock, men går fritt över skruvskallen. Otestad. |
| Jigg | `stl/triton-vagghallare-jigg.stl` | Monteringsjigg som passar alla fyra hållarna: den plana ovansidan hålls mot taket, hållaren sitter i ringen och en nyckel i hållarens öppning låser vridningen. Ger samma vinkel och samma avstånd till taket (8 mm till hållarens överkant) på båda väggarna. Balken är 138 mm och sticker ut 45 mm utanför hållaren på varje sida, så dess ände mot bakre väggen ger också samma avstånd dit. Alla tre skruvarna går att dra med jiggen på plats. Otestad. |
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

- `triton.scad` – parametrisk OpenSCAD-modell med alla delar (`part = "wheel" | "collar" | "cap" | "cap_screw" | "wall_plug" | "wall_cradle" | "wall_cover" | "wall_cradle_screw" | "wall_cover_screw" | "wall_jig" | "holder" | "test_ring" | "plate_test"`).
- `scripts/` – Python-skript (manifold3d + trimesh) som STL-filerna är byggda med. Måtten är desamma som i `.scad`-filen.

Ribbvinklarna (0°, 49°, 180°, 229°) och metallbrickans kontur är uppmätta ur foton och verifierade med testutskrifter.
