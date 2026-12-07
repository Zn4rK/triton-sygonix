// Medbringare (drivhjul) för Hasta Triton-rör, innerdiameter 28 mm.
// Rörets fyra invändiga ribbor går i spår i hjulet och överför momentet.
// Ribborna sitter i två diametralt motsatta par, så mönstret är likadant
// från båda rörändarna.

/* [Del] */
part = "wheel"; // [wheel, collar, cap, wall_plug, wall_cradle, holder, test_ring, plate_test]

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
// Stjärnhålet i motorns ändar: över motstående tandtoppar (uppmätt, tolkning antagen)
sp_minor = 7.47;
// Över motstående spår (uppmätt, tolkning antagen)
sp_major = 11.2;
sp_n = 8;
// Pluggens längd in i hålet (hålet är 18 mm djupt, uppmätt)
sp_len = 17;
// Tandbredd – UPPSKATTAT
sp_tooth = 1.6;
sp_fit = 0.3;
// Pluggens tunga: bredd över planen, tjocklek
tg_w = 12;
// Plan utskriftsyta så här långt ovanför axeln, på både tunga och splines
tg_up = 3.3;
tg_t = 5;
// Hållarens platta mot väggen
pl_w = 46;
pl_h = 26;
pl_t = 3;
blk_wall = 5;
blk_top = 10;
scr_x = 17.5;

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
  translate([-w / 2, -w / 2]) square([w, w / 2 + up]);
}

// Skriv ut liggande på den plana ytan (y = +tg_up nedåt), så att lagren går
// längs axeln. Tänderna som då skulle hänga i luften (uppåt och de två åt
// sidorna) är utelämnade.
module wall_plug() {
  c = 0.6;
  rmaj = (sp_major - sp_fit) / 2;
  linear_extrude(tg_t) offset(r = 0.6) offset(delta = -0.6) tongue2d(tg_w, tg_up);
  translate([0, 0, tg_t])
    intersection() {
      linear_extrude(sp_len)
        intersection() {
          union() {
            circle(d = sp_minor - sp_fit);
            for (a = [45, 135, 180, 225, 315])
              rotate(-a) translate([-sp_tooth / 2, 0]) square([sp_tooth, rmaj]);
          }
          circle(r = rmaj);
          translate([-20, -40 + tg_up]) square(40);
        }
      union() {
        cylinder(h = sp_len - c, r = rmaj);
        translate([0, 0, sp_len - c]) cylinder(h = c, r1 = rmaj, r2 = rmaj - c);
      }
    }
}

// Skruvas på väggen; pluggens tunga sänks ner i spåret uppifrån.
// Skriv ut med plattan mot byggplattan.
module wall_cradle() {
  sw = tg_w + sp_fit;
  blk_d = tg_t + 0.2;
  difference() {
    union() {
      linear_extrude(pl_t) offset(r = 3) offset(delta = -3) square([pl_w, pl_h], center = true);
      translate([0, 0, pl_t])
        linear_extrude(blk_d)
          difference() {
            translate([-(sw / 2 + blk_wall), -(sw / 2 + blk_wall)])
              square([sw + 2 * blk_wall, sw / 2 + blk_wall + blk_top]);
            offset(r = 0.5) offset(delta = -0.5) tongue2d(sw, blk_top + 5);
            translate([-sw / 2, blk_top - 5]) square([sw, 10]);
            polygon([[-sw / 2, blk_top - 1.5], [sw / 2, blk_top - 1.5],
                     [sw / 2 + 1.5, blk_top + 0.1], [-sw / 2 - 1.5, blk_top + 0.1]]);
          }
    }
    for (sx = [-scr_x, scr_x])
      translate([sx, 0, 0]) {
        translate([0, 0, -1]) cylinder(h = pl_t + 2, d = 4.5);
        translate([0, 0, pl_t - 1.59]) cylinder(h = 1.6, d1 = 4.5, d2 = 7.7);
      }
  }
}

if (part == "wheel") wheel();
if (part == "wall_plug") wall_plug();
if (part == "wall_cradle") wall_cradle();
if (part == "holder") holder();
if (part == "cap") cap();
if (part == "collar") collar();
if (part == "plate_test") plate_test();
if (part == "test_ring") test_ring();
