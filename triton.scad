// Medbringare (drivhjul) för Hasta Triton-rör, innerdiameter 28 mm.
// Rörets fyra invändiga ribbor går i spår i hjulet och överför momentet.
// Ribborna sitter i två diametralt motsatta par, så mönstret är likadant
// från båda rörändarna.

/* [Del] */
part = "wheel"; // [wheel, collar, cap, cap_screw, wall_plug, wall_cradle, wall_cover, wall_cradle_screw, wall_cover_screw, wall_jig, holder, test_ring, plate_test]

/* [Rör] */
tube_id = 28.2;
// Ribbornas vinklar, uppmätta ur foto (±3°) – verifiera med test_ring
rib_angles = [0, 49, 180, 229];

/* [Passning mot rör] */
// Diametralt spel mot rörväggen
fit = 0;
// Ribborna är ca 0,5 mm breda och 0,7–1,0 mm höga
slot_w = 0.85;
slot_d = 1.3;

/* [Hjul] */
length = 17.32;
// Fas på änden som går in först i röret
chamfer = 1.2;

/* [Urtag för låsring, från toppen] */
recess_depth = 9;
// Uppmätt i den gamla medbringaren
recess_d = 18;
// Plast mellan brickan och urtagets botten
plate_cover = 3.06;

/* [Krage på motorsidan] */
// Lite större än röret för friktion
collar_od = 28.3;
// Halsen på motorn (23,4 mm) + spel så att kragen glider
collar_bore = 23.6;
// Öppning i ringen för att snäppa på den från sidan
gap_w = 8;
// Mellan två ribbspår
gap_a = 294.5;
// Hylsans längd in i röret (totalt 7,0 mm med flänsen)
collar_len = 5.0;
// Grundare ribbspår än medbringaren, lämnar en tunn hud mot hålet
collar_slot_d = 1.0;
flange_d = 29.5;
flange_t = 2;

/* [Cap på andra sidan] */
// Lite större än röret för presspassning
cap_od = 28.4;
// Större än röret, som en sköld så att väven inte rullar av
cap_flange_d = 40.5;
cap_flange_t = 3;
// Hålet för den snurrande delen från motorns fäste (delen mäter 14,3 mm)
pin_d = 15.6;
pin_fit = 0;
// Här börjar 45°-läppen, räknat från sköldens utsida. Delens 14,3 mm-kant
// landar på konen 0,65 mm längre ner, dvs. på 23,2 mm djup
pin_depth = 22.55;
// Läpp i botten av hålet (kon + rak del), ger totallängd 25,4 mm
lip_t = 2.85;
lip_id = 12;

/* [Takhållare för metallfästet] */
// Flikens bredd, i skjutriktningen (uppmätt)
fl_w = 48.15;
// Plåttjocklek (uppmätt)
fl_t = 1.63;
// Flikens djup från den lodräta plåtens insida till fria kanten – UPPSKATTAT, mät!
fl_d = 26;
// Hålens mitt från flikens fram- och bakkant – UPPSKATTAT, mät!
slot_y = 7.5;
// Hålens mitt från den lodräta plåtens insida – UPPSKATTAT, mät!
slot_x = 13.5;
// Fritt utrymme närmast den lodräta plåten (bockradien) – UPPSKATTAT
h_corner = 3.5;
h_clr = 0.3;
h_top = 4;
h_bot = 2.4;
// Kullarnas höjd; fickan är så mycket högre än plåten
h_bump = 1.0;
h_wall = 3;
// Skruvöra in mot gardinen
h_ear = 16;
// Ben mot väggen (0 = inget ben)
h_leg_t = 1.6;
h_leg_h = 25;
// Spegelvänd för andra sidan
h_mirror = false;

/* [Väggfäste: plugg + hållare] */
// Stjärnhålet i motorns ändar är ett runt hål med 8 flikar.
// Över motstående flikar (uppmätt)
sp_major = 11.2;
// Flikarnas bredd (uppmätt)
sp_lobe = 2.47;
// Över tänderna mellan flikarna – UPPSKATTAT ur foto
sp_minor = 8.8;
// Pluggens längd in i hålet (hålet är 18 mm djupt, uppmätt)
sp_len = 16;
// Spel på diametrarna respektive tandbredden
sp_fit_d = 0.2;
sp_fit_w = 0.12;
// Spel för tungan i hållarens spår
sp_fit = 0.05;
// Pluggens tunga: bredd över planen, tjocklek
tg_w = 12;
// Plan utskriftsyta så här långt från axeln. Tungan är symmetrisk: ±tg_up
tg_up = 3.6;
tg_t = 4;
// Hållaren: rund skiva som matchar motorns ände, utan rygg (väggen är rygg)
cr_d = 48;
// Tungan förs in framifrån och sjunker sedan hela sin höjd ner i sätet
cr_drop = 2 * tg_up + 0.3;
// Tre hål med 120° delning på en 35 mm-cirkel, alla fria från jiggen
cr_screws = [[0, 17.5], [-15.16, -8.75], [15.16, -8.75]];
// Spegelvänd för andra väggen
cr_mirror = false;
// Täckplugg: spel runt om
cv_fit = 0.03;
// Hur mycket friktionsribborna klämmer mot kanalens tak
cv_rib = 0.25;
// Bändglipa: öppning vid kanten och hur långt in den går
pry_gap = 1.0;
pry_len = 3;
// Jigg: avstånd från taket till hållarens överkant (lyftet som krävs för att
// få i tungan, plus lite till)
jig_gap = 8;
// 35 mm utanför hållaren på varje sida: balkens ände mot bakre väggen ger avståndet dit
jig_w = cr_d + 70;
jig_face = 2;
// Bandets nederkant mot taket, ringens väggtjocklek, ribbornas grepp
jig_chord = 14;
jig_ring = 3.2;
jig_grip = 0.1;
// Stegens bredd ner till nyckeln, nyckelns höjd
jig_strip = 16;
jig_key_h = 3.5;
// Nyckeln börjar här, strax ovanför steget i skruvsidans säte
jig_key_y = 1.35;

/* [Skruvsidan: insexskruv som axel] */
// Skruvskallens diameter och höjd (uppmätt, M5 med 10 mm gänga)
hd_d = 7.8;
hd_h = 4.9;
// Framkantens höjd över mitten = kanalens golv. Lyftet som krävs är sc_yf + skallens radie
sc_yf = 3.3;
// Hål som skruven skär sina gängor i (gängan mäter 4,6 mm), samma diameter rakt igenom
th_d = 4.5;
// Över den här höjden är sätet lika brett som motorsidans, så att samma jiggnyckel passar
sc_step = 1.2;
// Cappens totala längd
cap_screw_len = 25.4;

/* [Testring] */
ring_h = 5;
ring_wall = 3;

/* [Metallbricka – mått uppskattade ur foto, ±0,3 mm] */
plate_r = 11;
plate_core = 9.2;
plate_neck_x = 6.9;
plate_neck_hw = 2.6;
plate_tip_x = 9.5;
plate_tip_hw = 4.35;
plate_t = 2;
// Brickans hål: rund med två plan, 45° mot armarna
plate_hole_d = 6.2;
plate_hole_f = 4.8;
plate_clr = 0.2;

$fn = 120;
od = tube_id - fit;

module slots(d = slot_d) {
  for (a = rib_angles)
    rotate(a)
      translate([tube_id / 2 - d, -slot_w / 2])
        square([d + 1, slot_w]);
}

module wheel() {
  base = length - recess_depth;
  pocket_h = plate_t + 0.2;
  // Brickan ligger plate_cover under urtagets botten – pausa utskriften vid pocket_z + pocket_h
  pocket_z = base - plate_cover - pocket_h;
  echo(pause_at_z = pocket_z + pocket_h);
  difference() {
    intersection() {
      linear_extrude(length)
        difference() {
          circle(d = od);
          slots();
        }
      union() {
        cylinder(h = length - chamfer, d = od);
        translate([0, 0, length - chamfer])
          cylinder(h = chamfer, d1 = od, d2 = od - 2 * chamfer);
      }
    }
    translate([0, 0, pocket_z]) linear_extrude(pocket_h) plate_pocket2d();
    translate([0, 0, -0.5])
      linear_extrude(base + 1)
        double_d(plate_hole_d + plate_clr, plate_hole_f + plate_clr);
    translate([0, 0, base]) cylinder(h = recess_depth + 1, d = recess_d);
  }
}

module test_ring() {
  linear_extrude(ring_h)
    difference() {
      circle(d = od);
      slots();
      circle(d = od - 2 * (slot_d + ring_wall));
    }
}

module plate2d() {
  intersection() {
    circle(r = plate_r);
    union() {
      rotate(45) square(plate_core * sqrt(2), center = true);
      for (a = [0, 90, 180, 270])
        rotate(a)
          polygon([
            [6, -plate_neck_hw], [plate_neck_x, -plate_neck_hw],
            [plate_tip_x, -plate_tip_hw], [12, -plate_tip_hw],
            [12, plate_tip_hw], [plate_tip_x, plate_tip_hw],
            [plate_neck_x, plate_neck_hw], [6, plate_neck_hw],
          ]);
    }
  }
}

// Fickan: brickan + spel, med innerhörnen rundade som på brickan
module plate_pocket2d() {
  offset(r = -0.6) offset(r = 0.6 + plate_clr) plate2d();
}

module double_d(d, f) {
  rotate(45) intersection() {
    circle(d = d);
    square([d + 1, f], center = true);
  }
}

module plate_test() {
  floor_h = 1.0;
  linear_extrude(floor_h)
    difference() {
      circle(d = 26);
      double_d(plate_hole_d + plate_clr, plate_hole_f + plate_clr);
    }
  translate([0, 0, floor_h])
    linear_extrude(plate_t + 0.2)
      difference() {
        circle(d = 26);
        plate_pocket2d();
      }
}

// Skriv ut med flänsen nedåt. Ribbspåren går igenom hela väggen.
module collar() {
  c = 0.4;
  difference() {
    union() {
      cylinder(h = flange_t, d = flange_d);
      translate([0, 0, flange_t])
        intersection() {
          linear_extrude(collar_len)
            difference() {
              circle(d = collar_od);
              slots(collar_slot_d);
            }
          union() {
            cylinder(h = collar_len - c, d = collar_od);
            translate([0, 0, collar_len - c])
              cylinder(h = c, d1 = collar_od, d2 = collar_od - 2 * c);
          }
        }
    }
    translate([0, 0, -1])
      linear_extrude(flange_t + collar_len + 2) {
        circle(d = collar_bore);
        // Öppningen, med avfasad mynning så att halsen styr in
        gx = sqrt(pow(collar_bore / 2, 2) - pow(gap_w / 2, 2));
        rotate(gap_a)
          polygon([
            [0, -gap_w / 2], [gx, -gap_w / 2], [15.5, -gap_w / 2 - 2.75],
            [15.5, gap_w / 2 + 2.75], [gx, gap_w / 2], [0, gap_w / 2],
          ]);
      }
  }
}

// Skriv ut med skölden nedåt, inga stöd behövs.
module cap() {
  c = 1.0;
  total = pin_depth + lip_t;
  h = total - cap_flange_t;
  difference() {
    union() {
      cylinder(h = cap_flange_t, d = cap_flange_d);
      translate([0, 0, cap_flange_t])
        intersection() {
          linear_extrude(h)
            difference() {
              circle(d = cap_od);
              slots();
            }
          union() {
            cylinder(h = h - c, d = cap_od);
            translate([0, 0, h - c])
              cylinder(h = c, d1 = cap_od, d2 = cap_od - 2 * c);
          }
        }
    }
    translate([0, 0, -1]) cylinder(h = pin_depth + 1, d = pin_d + pin_fit);
    translate([0, 0, -1]) cylinder(h = total + 2, d = lip_id);
    // 45° läpp så att inget skrivs ut i luften
    translate([0, 0, pin_depth])
      cylinder(h = (pin_d + pin_fit - lip_id) / 2, d1 = pin_d + pin_fit, d2 = lip_id);
  }
}

// Fästets övre flik skjuts in framifrån (-y), lyfts över kullarna och landar
// med sina befintliga hål över dem. Lyft och dra för att ta loss.
// Skriv ut stående på bakre stoppet, öppningen uppåt.
module holder() {
  gap = fl_t + h_bump + 0.25;
  H = h_top + gap + h_bot;
  xw = -(fl_t + h_clr);
  x0 = xw - h_leg_t;
  x1 = fl_d + h_clr;
  x2 = x1 + h_wall + h_ear;
  y1 = fl_w + h_clr + h_wall;
  lead = 2.5;
  module bx(xa, xb, ya, yb, za, zb) translate([xa, ya, za]) cube([xb - xa, yb - ya, zb - za]);
  module yz(pts, xa, xb) translate([xa, 0, 0]) rotate([90, 0, 90]) linear_extrude(xb - xa) polygon(pts);
  mirror([h_mirror ? 1 : 0, 0, 0])
  difference() {
    union() {
      bx(x0, x2, -lead, y1, H - h_top, H);
      bx(x1, x2, -lead, y1, 0, H);
      bx(h_corner, x1, fl_w + h_clr, y1, 0, H);
      yz([[-lead + 1, h_bot], [-lead, h_bot - 1], [-lead, 0], [y1, 0], [y1, h_bot]], h_corner, x1);
      if (h_leg_t > 0) bx(x0, xw, -lead, y1, H - h_leg_h, H);
      // Kullar: ramp framåt, brant kant bakåt
      for (yc = [slot_y, fl_w - slot_y])
        yz([[yc + 1.8, h_bot - 0.01], [yc + 1.4, h_bot + h_bump],
            [yc + 0.6, h_bot + h_bump], [yc - 1.8, h_bot - 0.01]], slot_x - 4.5, slot_x + 4.5);
    }
    // Skruvar nära väggen: försänkta i överdelen, åtkomsthål genom bottenplattan
    for (y = [18, fl_w - 18])
      translate([9, y, 0]) {
        translate([0, 0, H - h_top - 1]) cylinder(h = h_top + 2, d = 4.5);
        translate([0, 0, H - h_top - 0.01]) cylinder(h = 2.2, d1 = 8.8, d2 = 4.5);
        translate([0, 0, -1]) cylinder(h = h_bot + 2, d = 9.5);
      }
    // Skruvar i örat, skallarna försänkta underifrån
    for (y = [10, fl_w - 10])
      translate([x1 + h_wall + h_ear / 2, y, 0]) {
        translate([0, 0, -1]) cylinder(h = H + 2, d = 4.5);
        translate([0, 0, -0.01]) cylinder(h = H - 4, d = 9);
      }
  }
}

module tongue2d(w, up) {
  square([w, 2 * up], center = true);
}

// Skriv ut liggande på den plana ytan (y = +tg_up nedåt), så att lagren går
// längs axeln. Tanden mot byggplattan är utelämnad och de två åt sidorna har
// 45° undersida.
module wall_plug() {
  c = 0.6;
  rc = (sp_minor - sp_fit_d) / 2;
  rm = (sp_major - sp_fit_d) / 2;
  w = sp_lobe - sp_fit_w;
  ri = rc - 0.2;
  module side_tooth() polygon([[0, -w / 2], [rm, -w / 2], [rm, w / 2 - (rm - ri)], [ri, w / 2], [0, w / 2]]);
  linear_extrude(tg_t) offset(r = 0.6) offset(delta = -0.6) tongue2d(tg_w, tg_up);
  translate([0, 0, tg_t])
    intersection() {
      linear_extrude(sp_len)
        intersection() {
          union() {
            circle(r = rc);
            for (a = [45, 135, 180, 225, 315])
              rotate(-a) translate([-w / 2, 0]) square([w, rm]);
            side_tooth();
            mirror([1, 0]) side_tooth();
          }
          circle(r = rm);
          translate([-20, -40 + tg_up]) square(40);
        }
      union() {
        cylinder(h = sp_len - c, r = rm);
        translate([0, 0, sp_len - c]) cylinder(h = c, r1 = rm, r2 = rm - c);
      }
    }
}

// Spårets form i hållaren: säte + kanal framåt (+x) med avfasad mynning
module cradle_path2d() {
  sw = tg_w + sp_fit;
  fl = -(tg_up + sp_fit / 2);
  roof = tg_up + cr_drop + 0.4;
  offset(r = -0.6) offset(r = 1.2) offset(r = -0.6) {
    translate([-sw / 2, fl]) square([sw, roof - fl]);
    translate([-sw / 2, fl + cr_drop]) square([cr_d, roof - fl - cr_drop]);
  }
  polygon([[cr_d / 2 - 4, fl + cr_drop], [cr_d / 2 + 1, fl + cr_drop - 2.5],
           [cr_d / 2 + 1, roof + 2.5], [cr_d / 2 - 4, roof]]);
}

// Skruvas på väggen. Pluggens tunga förs in framifrån (+x) och sjunker ner i
// sitt säte. Tjockleken är avståndet från vägg till motorns ändyta.
// Skriv ut liggande, valfri sida nedåt.
module wall_cradle() {
  sw = tg_w + sp_fit;
  cr_t = tg_t + 0.2;
  yf = -(tg_up + sp_fit / 2) + cr_drop;
  mirror([cr_mirror ? 1 : 0, 0, 0])
  difference() {
    linear_extrude(cr_t)
      difference() {
        circle(d = cr_d);
        cradle_path2d();
      }
    for (p = cr_screws)
      translate([p[0], p[1], 0]) {
        translate([0, 0, -1]) cylinder(h = cr_t + 2, d = 4.5);
        translate([0, 0, cr_t - 2.29]) cylinder(h = 2.3, d1 = 4.5, d2 = 9.1);
      }
  }
}

// Täckplugg: en solid bit som fyller kanalen och utrymmet ovanför tungan, så
// att öppningen inte syns. Hålls av friktion: två små ribbor på ovankanten
// trycker mot kanalens tak. Vänd på den för andra väggen.
module wall_cover() {
  sw = tg_w + sp_fit;
  roof = tg_up + cr_drop + 0.4;
  yf = -(tg_up + sp_fit / 2) + cr_drop;
  // Bändglipa undertill: lockets nedre ytterhörn är snedskuret så att det blir
  // en kilformad glipa mot hållarens avfasade mynning. Stick in en liten
  // skruvmejsel och bänd ut locket.
  px = cr_d / 2 - pry_len;
  py = yf - 0.5 * (px - (cr_d / 2 - 4));
  linear_extrude(tg_t)
    difference() {
      union() {
        offset(delta = -cv_fit)
          difference() {
            intersection() { cradle_path2d(); circle(d = cr_d); }
            translate([-20, -20]) square([sw / 2 + 20.05, tg_up + 20.05]);
            // Inget får hänga under kanalens golv, då går locket inte att skjuta in eller ut
            translate([-20, -20]) square([cr_d / 2 - 4 + 20, yf + 20]);
          }
        for (rx = [0, 13])
          translate([rx, roof - 0.6 + cv_rib]) circle(r = 0.6);
      }
      polygon([[px, py], [px, py - 6], [cr_d / 2 + 1, py - 6],
               [cr_d / 2 + 1, py - 0.5 * (pry_len + 1) + pry_gap * (pry_len + 1) / pry_len]]);
    }
}

// Jigg: den plana ovansidan hålls mot taket, hållarens runda kant sitter i en
// hel ring och en nyckel går in i hållarens öppning (spåret som rullgardinen
// skjuts in i) och låser vridningen. Den ger både rätt vinkel och samma
// avstånd till taket på båda väggarna. Nyckeln sitter i sätets övre del, som
// är lika bred på motorsidan och skruvsidan, och den är symmetrisk – så samma
// jigg passar alla fyra hållarna. Alla tre skruvarna går att dra med jiggen
// på plats. Skriv ut med den platta sidan mot byggplattan.
module wall_jig() {
  cr_t = tg_t + 0.2;
  sw = tg_w + sp_fit;
  roof = tg_up + cr_drop + 0.4;
  jig_top = cr_d / 2 + jig_gap;
  module band() translate([-jig_w / 2, jig_chord]) square([jig_w, jig_top - jig_chord]);
  linear_extrude(jig_face)
    difference() {
      union() {
        band();
        translate([-jig_strip / 2, jig_key_y - 0.5]) square([jig_strip, jig_chord - jig_key_y + 0.5]);
      }
      translate([cr_screws[0][0], cr_screws[0][1]]) circle(d = 10);
    }
  // Ringen går hela vägen ner till byggplattan, så att inget börjar i luften
  linear_extrude(jig_face) {
    difference() { circle(d = cr_d + 0.3 + 2 * jig_ring); circle(d = cr_d + 0.3); }
    for (a = [210, 330])
      rotate(a) translate([cr_d / 2 + 0.6 - jig_grip, 0]) circle(r = 0.6);
  }
  translate([0, 0, jig_face]) {
    linear_extrude(cr_t) {
      difference() {
        union() { band(); circle(d = cr_d + 0.3 + 2 * jig_ring); }
        circle(d = cr_d + 0.3);
      }
      for (a = [90, 210, 330])
        rotate(a) translate([cr_d / 2 + 0.6 - jig_grip, 0]) circle(r = 0.6);
    }
    linear_extrude(jig_key_h)
      offset(r = 0.7) offset(delta = -0.7)
        translate([-(sw - 0.3) / 2, jig_key_y]) square([sw - 0.3, roof - 0.15 - jig_key_y]);
  }
}

// ---- Skruvsidan: cappen bär en insexskruv vars släta cylindriska skalle är
// axeln. Den ligger i ett U-format säte i den här hållaren och snurrar där.
module screw_path2d() {
  sc_r = hd_d / 2 + 0.1;
  sc_roof = sc_yf + hd_d + 0.4;
  offset(r = -0.6) offset(r = 1.2) offset(r = -0.6) {
    circle(r = sc_r);
    translate([-sc_r, 0]) square([2 * sc_r, sc_roof]);
    translate([-(tg_w + sp_fit) / 2, sc_step]) square([tg_w + sp_fit, sc_roof - sc_step]);
    translate([-sc_r, sc_yf]) square([cr_d, sc_roof - sc_yf]);
  }
  polygon([[cr_d / 2 - 4, sc_yf], [cr_d / 2 + 1, sc_yf - 2.5],
           [cr_d / 2 + 1, sc_roof + 2.5], [cr_d / 2 - 4, sc_roof]]);
}

// Skriv ut liggande. Tjockleken är avståndet från vägg till cappens ändyta.
module wall_cradle_screw() {
  sc_t = hd_h + 0.2;
  mirror([cr_mirror ? 1 : 0, 0, 0])
  difference() {
    linear_extrude(sc_t) difference() { circle(d = cr_d); screw_path2d(); }
    for (p = cr_screws)
      translate([p[0], p[1], 0]) {
        translate([0, 0, -1]) cylinder(h = sc_t + 2, d = 4.5);
        translate([0, 0, sc_t - 2.29]) cylinder(h = 2.3, d1 = 4.5, d2 = 9.1);
      }
  }
}

// Lock för skruvsidan: går fritt 0,35 mm över skallen, samma ribbor och bändglipa.
module wall_cover_screw() {
  sc_r = hd_d / 2 + 0.1;
  sc_roof = sc_yf + hd_d + 0.4;
  px = cr_d / 2 - pry_len;
  py = sc_yf - 0.5 * (px - (cr_d / 2 - 4));
  linear_extrude(hd_h)
    difference() {
      union() {
        offset(delta = -cv_fit)
          difference() {
            intersection() { screw_path2d(); circle(d = cr_d); }
            translate([-20, -20]) square([sc_r + 20.4, hd_d / 2 + 20.35]);
            // Inget får hänga under kanalens golv, då går locket inte att skjuta in
            translate([-20, -20]) square([cr_d / 2 - 4 + 20, sc_yf + 20]);
          }
        for (rx = [0, 13])
          translate([rx, sc_roof - 0.6 + cv_rib]) circle(r = 0.6);
      }
      polygon([[px, py], [px, py - 6], [cr_d / 2 + 1, py - 6],
               [cr_d / 2 + 1, py - 0.5 * (pry_len + 1) + pry_gap * (pry_len + 1) / pry_len]]);
    }
}

// Cap för skruvsidan: M5-insexskruven dras in i mitthålet och skär egna gängor.
// Skallen sticker ut och är axeln. Skriv ut med skölden nedåt.
module cap_screw() {
  c = 1.0;
  h = cap_screw_len - cap_flange_t;
  difference() {
    union() {
      cylinder(h = cap_flange_t, d = cap_flange_d);
      translate([0, 0, cap_flange_t])
        intersection() {
          linear_extrude(h) difference() { circle(d = cap_od); slots(); }
          union() {
            cylinder(h = h - c, d = cap_od);
            translate([0, 0, h - c]) cylinder(h = c, d1 = cap_od, d2 = cap_od - 2 * c);
          }
        }
    }
    translate([0, 0, -1]) cylinder(h = cap_screw_len + 2, d = th_d);
    translate([0, 0, -0.01]) cylinder(h = 0.5, d1 = th_d + 1, d2 = th_d);
  }
}

if (part == "wheel") wheel();
if (part == "wall_plug") wall_plug();
if (part == "wall_cradle") wall_cradle();
if (part == "wall_cover") wall_cover();
if (part == "wall_jig") wall_jig();
if (part == "wall_cradle_screw") wall_cradle_screw();
if (part == "wall_cover_screw") wall_cover_screw();
if (part == "cap_screw") cap_screw();
if (part == "holder") holder();
if (part == "cap") cap();
if (part == "collar") collar();
if (part == "plate_test") plate_test();
if (part == "test_ring") test_ring();
