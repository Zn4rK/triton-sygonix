// Medbringare (drivhjul) för Hasta Triton-rör, innerdiameter 28 mm.
// Rörets fyra invändiga ribbor går i spår i hjulet och överför momentet.
// Ribborna sitter i två diametralt motsatta par, så mönstret är likadant
// från båda rörändarna.

/* [Del] */
part = "wheel"; // [wheel, collar, cap, test_ring, plate_test]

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
gap_w = 10;
// Mellan två ribbspår
gap_a = 294.5;
// Hylsans längd in i röret (totalt 7,8 mm med flänsen)
collar_len = 5.8;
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
// Så djupt går delen in, räknat från flänsens utsida
pin_depth = 24.2;
// Läpp i botten av hålet
lip_t = 2;
lip_id = 12;
// Lagerhöjd för läppens två brolager
bridge_h = 0.2;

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

// Skriv ut med flänsen nedåt.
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
    // Plan läpp: två brolager i stället för en ring i luften
    translate([0, 0, pin_depth])
      linear_extrude(bridge_h)
        intersection() {
          circle(d = pin_d + pin_fit);
          square([40, lip_id], center = true);
        }
    translate([0, 0, pin_depth + bridge_h])
      linear_extrude(bridge_h)
        intersection() {
          circle(d = pin_d + pin_fit);
          square(lip_id, center = true);
        }
  }
}

if (part == "wheel") wheel();
if (part == "cap") cap();
if (part == "collar") collar();
if (part == "plate_test") plate_test();
if (part == "test_ring") test_ring();
