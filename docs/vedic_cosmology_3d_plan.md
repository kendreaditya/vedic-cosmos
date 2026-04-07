# 3D Recreation Plan — Vedic Cosmology of the 5th Canto Śrīmad-Bhāgavatam

A staged engineering plan to build a complete, accurate, navigable 3D model of the cosmos described in `VedicCosmology.md`. Every dimension comes from that document; cross-reference any uncertainty there.

This is **not** a generic "fantasy planet" build. It is a faithful reconstruction of a documented spatial system with explicit constraints, contradictions, and gaps. The plan treats those contradictions as **interpretation choices the modeler must own** rather than problems to gloss.

---

## 0. The Core Engineering Problem: Scale

The most significant technical challenge is the dynamic range of features that need to coexist in a single coordinate system:

| Feature | Size (yojanas) |
|---|---|
| Tree-trunk perimeter on a buttress mountain | 100 |
| Buttress mountain | 10,000 |
| Mt. Sumeru base width | 16,000 |
| Jambūdvīpa diameter | 100,000 |
| Mānasottara mountain (orbital track) | 10,000 (h&w), at radius 15.75 M |
| **Sun chariot main axle** | **15,750,000** |
| Lokāloka | at radius **125,000,000** |
| **Universe diameter** | **500,000,000** |

That's **5,000,000:1** between Brahmapurī's smallest features and the universe diameter, and **50,000:1** between the tiniest documented detail (a tree trunk) and the largest top-level structure (Aloka-varṣa). Single-precision float coordinates break down well before that.

### Solution: Nested coordinate frames + LOD bands

Use **at least 3 nested scale bands**, each with its own world origin and unit:

| Band | World unit | Range covered | Anchor |
|---|---|---|---|
| **Macro** | 1 unit = 100,000 yoj (≈ 1 Jambū-radius) | Universe sphere down to dvīpa-rings | Origin at Meru center |
| **Meso** | 1 unit = 100 yoj | Jambūdvīpa interior, varṣas, boundary mountains, Meru profile | Origin at Meru base |
| **Micro** | 1 unit = 1 yoj (or finer) | Brahmapurī, Lokapāla cities, buttress trees | Origin at Meru summit center |

In Blender or Houdini: implement as scenes referenced into one another. In Unity/Unreal: use floating origin + LOD groups + nested actors. In Three.js / Babylon: use group offsets and a custom camera-relative shift to keep the active region near the origin.

**Modeling unit recommendation:** **1 Blender unit = 1,000 yojanas (= ~8,000 miles)** for the macro scene. This puts the universe at a 500,000-unit-diameter sphere — large but tractable in double-precision pipelines.

---

## I. Tooling

**Recommended primary toolchain:**

| Job | Tool | Why |
|---|---|---|
| Procedural geometry & layout | **Houdini Apprentice** (free) or **Blender Geometry Nodes** | Most of this model is parametric (concentric rings, doubling widths, vertical stacks). Hand-modeling is masochistic. |
| Final mesh assembly | **Blender** | Free, scriptable, good Cycles renderer for stylized output. |
| Real-time walkthrough / VR | **Unreal Engine 5** (Nanite for the high-res Meru summit) **or Three.js** for web embed | Nanite handles the Brahmapurī micro-detail without an LOD nightmare. |
| Asset management | Git + Git LFS for `.blend`, `.usd`, textures | Source-controlled like code. |
| Data of record | **Single source of truth: `cosmology.json` or `cosmology.yaml`** generated from `VedicCosmology.md` | All scenes pull dimensions from one parameter file so a citation update propagates everywhere. |

**Alternate stack** if you want speed-of-iteration over fidelity: **Three.js + GLTF** for a browser-embeddable interactive model. Sacrifices Lokāloka-scale realism for accessibility.

---

## II. Coordinate System (matches `VedicCosmology.md` §IX)

* **Origin:** Center of Mt. Meru, on the upper surface of Bhū-maṇḍala (Y = 0).
* **+Y:** Up, toward Dhruvaloka (the cosmic head).
* **−Y:** Down, toward Lord Ananta.
* **+X:** East (Bhadrāśva, Mandara mountain).
* **−X:** West (Ketumāla, Supārśva).
* **+Z:** North (Kuru, Kumuda).
* **−Z:** South (Bhārata, Merumandara, hells).

**Y-up, right-handed.** Bhū-maṇḍala plane = the X–Z plane at Y = 0.

---

## III. The Single-Source-of-Truth Parameter File

Before building anything, create `cosmology.json` (or `.yaml`) with every dimension keyed by a stable identifier. Example fragment:

```json
{
  "units": { "base": "yojana", "miles_per_yojana": 8 },
  "universe": {
    "diameter_yoj": 500000000,
    "shape": "egg",
    "sun_to_shell_yoj": 250000000
  },
  "bhu_mandala": {
    "diameter_yoj": 500000000,
    "thickness_yoj": null,
    "sun_offset_below_yoj": 100000,
    "shape": "flat_disk_lotus_leaf"
  },
  "meru": {
    "total_height_yoj": 100000,
    "above_surface_yoj": 84000,
    "below_surface_yoj": 16000,
    "base_width_yoj": 16000,
    "summit_width_yoj": 32000,
    "shape": "inverted_cone",
    "material": "gold"
  },
  "buttress_mountains": [
    { "name": "Mandara",      "direction": "E", "h_yoj": 10000, "w_yoj": 10000, "tree": "mango",    "tree_h_yoj": 1100 },
    { "name": "Merumandara",  "direction": "S", "h_yoj": 10000, "w_yoj": 10000, "tree": "jambu",    "tree_h_yoj": 1100 },
    { "name": "Suparshva",    "direction": "W", "h_yoj": 10000, "w_yoj": 10000, "tree": "kadamba",  "tree_h_yoj": 1100 },
    { "name": "Kumuda",       "direction": "N", "h_yoj": 10000, "w_yoj": 10000, "tree": "banyan",   "tree_h_yoj": 1100 }
  ],
  "varshas": [
    { "name": "Ilavrita", "position": "center", "shape": "square_or_rect", "dim_yoj": [34000, 34000], "alt_dim_yoj": [82000, 46000] },
    { "name": "Bharata",  "position": "S3", "length_yoj": 9000 },
    "..."
  ],
  "dvipas": [
    { "n": 1, "name": "Jambu",    "width_yoj": 100000,  "ocean": null,            "ocean_substance": null },
    { "n": 2, "name": "Plaksha",  "width_yoj": 200000,  "ocean": "Lavanoda",      "ocean_substance": "salt_water" },
    { "n": 3, "name": "Salmali",  "width_yoj": 400000,  "ocean": "Surasagara",    "ocean_substance": "liquor" },
    { "n": 4, "name": "Kusha",    "width_yoj": 800000,  "ocean": "Ghritoda",      "ocean_substance": "ghee" },
    { "n": 5, "name": "Krauncha", "width_yoj": 1600000, "ocean": "Kshiroda",      "ocean_substance": "milk" },
    { "n": 6, "name": "Shaka",    "width_yoj": 3200000, "ocean": "Dadhi-mandoda", "ocean_substance": "yogurt" },
    { "n": 7, "name": "Pushkara", "width_yoj": 6400000, "ocean": "Svadudaka",     "ocean_substance": "sweet_water" }
  ],
  "manasottara": { "in_dvipa": "Pushkara", "h_yoj": 10000, "w_yoj": 10000 },
  "golden_land": {
    "candidates_yoj": [9600000, 15750000, 83900000],
    "selected_yoj": 15750000,
    "selected_reason": "matches sun chariot main axle length"
  },
  "lokaloka": {
    "radius_from_meru_yoj": 125000000,
    "height_yoj": 125000000,
    "contradiction": "Vishnu Purana (cited by Sukadeva) gives 10000 yoj broad"
  },
  "sun_chariot": {
    "main_axle_yoj": 15750000,
    "vertical_axle_to_dhruva_yoj": 3937500,
    "seat_yoj": [3600000, 900000],
    "yoke_yoj": [3600000, 900000],
    "horses": 7,
    "orbital_radius_yoj": 15750000,
    "orbital_circumference_yoj": 95100000
  }
}
```

Every modeling script reads from this file. Want to A/B-test the 34,000² Ilāvṛta vs. the 82,000×46,000 reading? Flip a flag, rebuild.

---

## IV. Phased Build Order

The model assembles bottom-up in scale: build the macro skeleton first, then progressively add detail inward. Each phase is independently renderable so you always have a deliverable.

### Phase 1 — The Cosmic Egg Skeleton (1–2 days)

**Goal:** A correctly-proportioned macro scene with no detail. Validates §X dimensions.

**Build:**
1. The **Brahmāṇḍa sphere** — 500,000,000 yoj diameter, transparent or wireframe shell.
2. The **Bhū-maṇḍala disk** — flat circle of the same diameter, sitting at Y = −100,000 yoj (the offset below the universal center where the Sun lives).
3. **Lokāloka ring** — annulus at radius 125,000,000 yoj, with extruded height 125,000,000 yoj (Option A from §XII contradictions).
4. **Aloka-varṣa** — the dark band between Lokāloka and the cosmic shell.
5. **Sun marker** — a 10,000 yoj sphere at (0, 0, 0) of the *cosmic egg* (i.e., the universal vertical center).
6. **Dhruvaloka marker** — a labeled point at the Y = 100,000 yoj + Sun-to-Dhruva distance position above the disk.
7. **Lord Ananta marker** — a labeled point 30,000 yoj below Pātāla, which is itself 70,000 + 16,000 yoj below the disk.

**Validation:** Sun lies exactly at the geometric center of the cosmic sphere. Lokāloka radial distance is exactly ¼ of the universe diameter. Disk-arithmetic check: the sum of all dvīpa+ocean widths + Mānasottara + Golden Land + Lokāloka + Aloka-varṣa equals the disk radius (250 M yoj).

**Deliverable:** A schematic render that proves the macro proportions are right.

---

### Phase 2 — The Seven Dvīpas and Oceans (1 day)

**Goal:** Bhū-maṇḍala becomes a recognizable ringed disk.

**Build (procedural — Geometry Nodes or Houdini):**
1. Loop through `cosmology.json.dvipas`. For each dvīpa:
   - Create an annulus at the cumulative inner radius, with the documented width.
   - Texture it with a placeholder land color.
   - Create the surrounding ocean as a same-width annulus immediately outside, textured with the substance color (white = milk, golden = ghee, etc.).
2. Place **Mānasottara** as a thin ring (10,000 yoj wide × 10,000 yoj tall) at radius 15,750,000 yoj inside Puṣkaradvīpa.
3. Place the **Golden Land** annulus outside Puṣkaradvīpa using the selected width from §XII (recommendation: 15,750,000 yoj).

**Cumulative-radius math** (start from Jambūdvīpa edge at r = 50,000):

| Step | Add | Cumulative outer radius |
|---|---|---|
| Jambūdvīpa edge | — | 50,000 |
| + Lavanoda ocean | 100,000 | 150,000 |
| + Plakṣadvīpa | 200,000 | 350,000 |
| + Surāsāgara ocean | 200,000 | 550,000 |
| + Sālmalīdvīpa | 400,000 | 950,000 |
| + ghee ocean | 400,000 | 1,350,000 |
| + Kuśadvīpa | 800,000 | 2,150,000 |
| + milk ocean | 800,000 | 2,950,000 |
| + Krauñcadvīpa | 1,600,000 | 4,550,000 |
| + yogurt ocean | 1,600,000 | 6,150,000 |
| + Śākadvīpa | 3,200,000 | 9,350,000 |
| + sweet water ocean | 3,200,000 | 12,550,000 |
| + Puṣkaradvīpa (inner) | 3,200,000 | 15,750,000 |
| **Mānasottara mountain ring** | 10,000 | 15,760,000 |
| + Puṣkaradvīpa (outer) | 3,190,000 | 18,950,000 |
| + Golden Land | 15,750,000 | 34,700,000 |
| + Lokāloka | 0 (mountain) | 34,700,000 |
| + Aloka-varṣa | 125,000,000 | 159,700,000 |

**Note:** The arithmetic does NOT close to 250,000,000 yoj radius. There is ≈ 90,300,000 yoj of unaccounted space — this is the **width of Lokāloka itself** plus the gap between Aloka-varṣa and the universe shell that the text is silent about. **This is a known modeling problem the text never resolves cleanly.** Document the choice of where the Lokāloka mountain "consumes" this width.

**Deliverable:** A flat top-down render of Bhū-maṇḍala with all seven rings clearly visible.

---

### Phase 3 — Mt. Sumeru and Jambūdvīpa Interior (3–5 days)

**Goal:** The most detailed and mythologically richest region, fully realized.

**Switch to the Meso scene (1 unit = 100 yoj).**

**Build:**

#### 3a. Sumeru itself
* Inverted cone: **base 16,000 yoj wide, summit 32,000 yoj wide, total height 100,000 yoj**.
* Y position: -16,000 yoj (root) to +84,000 yoj (summit).
* Material: gold. PBR with high metalness, low roughness. For stylized output, vertex-painted gradient.
* The "golden tree wider at top" silhouette is the most distinctive shape in the entire cosmology — get this right.

#### 3b. The four buttress mountains
* Four 10,000 × 10,000 yoj rectangular prisms placed at cardinal directions.
* **Orientation per Śrīdhara/Viśvanātha:** the E and W buttresses have their long axis N–S; the N and S buttresses have their long axis E–W. They form a rectangular cradle around Meru's base.
* Distance from Meru is unspecified — recommendation: place their inner edge tangent to Meru's base footprint (so the inner face touches Meru at radius 8,000 yoj).
* On top of each, a tree (1,100 yoj tall, 100 yoj trunk perimeter ≈ 32 yoj diameter):
  - Mandara (E) — mango
  - Merumandara (S) — jambū / rose-apple
  - Supārśva (W) — kadamba
  - Kumuda (N) — banyan
* Four lakes on the buttress tops: milk, honey, sugarcane juice, pure water. No dimensions; render as small disks ~1,000 yoj across.
* Four named gardens: Nandana, Caitraratha, Vaibhrājaka, Sarvatobhadra. Place around the lakes.

#### 3c. The 9 varṣas (Jambūdvīpa interior)
* Procedurally generate 9 quad regions per the §IV.A diagram from `VedicCosmology.md`.
* Use the **square Ilāvṛta (34,000²) reading** as default; expose a flag to swap in the rectangular reading.
* Layout: Ilāvṛta center; Bhadrāśva E; Ketumāla W; Ramyaka/Hiraṇmaya/Kuru stack N; Harivarṣa/Kimpuruṣa/Bhārata stack S.
* Each N/S varṣa: 9,000 yoj long.

#### 3d. The 8 boundary mountains
* Each: 2,000 yoj wide × 10,000 yoj tall.
* Orient as ridges separating the varṣas.
* Use the **Viśvanātha reading** (Nīla and Niṣadha = 100,000 yoj long) for simpler geometry, OR Śrīdhara's 10%-decrease reading. Document which.
* Names by position (per §IV.A):
  - **South of Ilāvṛta (separating S-stack):** Niṣadha, Hemakūṭa, Himālaya
  - **North of Ilāvṛta (separating N-stack):** Nīla, Śveta, Śṛṅgavān
  - **East and West:** Mālyavān, Gandhamādana

#### 3e. Bhārata-varṣa detail
* The southernmost varṣa.
* Place 7 named *kula-parvatas* (Mahendra, Malaya, Sahya, Śuktimān, Ṛkṣavān, Vindhya, Pāriyātra). **No dimensions in the text** → use modeler discretion (1,000–2,000 yoj height seems consistent with other sub-features).
* Optionally model a polar projection of modern India over Bhārata-varṣa for the syncretic interpretation (a la Sadaputa Dasa), but mark it clearly as interpretive overlay.

**Deliverable:** A close-up render of Jambūdvīpa with Meru rising at the center, all 9 varṣas visible, all 8 boundary mountains, all 4 buttress mountains and trees.

---

### Phase 4 — Brahmapurī and the Lokapāla Cities (2 days)

**Goal:** Atop Meru's summit. Highest concentration of detail in the model.

**Switch to the Micro scene (1 unit = 1 yoj).**

**Build:**
1. **Brahmapurī**: a 10,000 × 10,000 yoj square city at the center of Meru's 32,000 yoj wide summit. It occupies less than half the summit width — leaving room for the surrounding cities.
2. **Eight Lokapāla cities**, each 2,500 × 2,500 yoj, arranged at the eight directions around Brahmapurī:

```
                       NORTH
                  ┌────────────┐
                  │  Kubera    │
                  └────────────┘
       ┌──────────┐            ┌──────────┐
       │ Vāyu (NW)│            │Īśāna (NE)│
       └──────────┘            └──────────┘
                  ┌────────────┐
                  │            │
   Varuṇa (W)─────│  Brahmā    │─────Indra (E)
                  │            │
                  └────────────┘
       ┌──────────┐            ┌──────────┐
       │Nirṛti(SW)│            │ Agni (SE)│
       └──────────┘            └──────────┘
                  ┌────────────┐
                  │   Yama     │
                  └────────────┘
                       SOUTH
```

3. Architectural treatment of each city: four-gated walled square. The text doesn't describe the buildings inside, so this is **interpretive**. Reasonable choice: temple-spire silhouettes scaled to dwarfed-by-the-walls.

**Validation against the Sun chariot:** When the chariot is over Indra's city → Yama experiences sunrise, Varuṇa midnight, Soma/Kubera sunset. These four cities are exactly 90° apart on Brahmapurī's perimeter and map directly to the 90° intervals on the Mānasottara orbital ring 15.75 million yoj away.

**Deliverable:** A walk-through render of Meru's summit with Brahmapurī as the central temple-city.

---

### Phase 5 — The Sun's Chariot and Orbit (2 days)

**Goal:** The mechanical heart of day/night cosmology.

**Build:**
1. **Main horizontal axle**: 15,750,000 yoj long, pivoting at Meru's center, with the wheel-end touching Mānasottara.
2. **Vertical axle**: 3,937,500 yoj long, attaching the chariot to Dhruvaloka above.
3. **The chariot itself**: 3.6 M × 900 K yoj seat, 3.6 M × 900 K yoj yoke, single wheel.
4. **7 horses** in a fan in front of the yoke, modeled or stylized.
5. **Aruṇa** (the charioteer) — figure on the chariot.
6. **Animation rig:** rotate the entire chariot rig around the Meru–Dhruva axis at 1 revolution per cosmic day. Lock the wheel to roll along the top of the Mānasottara ring. Lock the vertical axle to point at Dhruvaloka.
7. **Day/night shader**: a per-vertex shader on the Bhū-maṇḍala disk that computes "is this point currently illuminated" based on the sun's azimuth around Meru. Half the disk dark, half lit; shadow of Meru itself blocks the side opposite the sun.

**Validation:** When the simulation runs, sunrise sweeps around the Mānasottara ring at the documented orbital circumference (95,100,000 yoj). One full revolution = one cosmic day.

**Deliverable:** Animated GIF or short video of the Sun chariot completing one orbit, with the shadow of Meru cycling over the dvīpas.

---

### Phase 6 — Vertical Stack: Celestial Bodies and Upper Lokas (1 day)

**Goal:** Populate the Y-axis above Meru.

**Build (all on the vertical axis through Meru):**

| Body | Y position above the disk (yoj) |
|---|---|
| Bhū-maṇḍala disk | 0 |
| Sun | 100,000 |
| Moon | 200,000 |
| Stars | 500,000 |
| Venus | 700,000 |
| Mercury | 900,000 |
| Mars | 1,100,000 |
| Jupiter | 1,300,000 |
| Saturn | 1,500,000 |
| Saptarṣi | 2,600,000 |
| Dhruvaloka | 3,900,000 |
| Maharloka | 13,900,000 |
| Janaloka | 33,900,000 |
| Tapoloka | 113,900,000 |
| Satyaloka | 233,900,000 |

**Caveat:** These are stacked midpoints. The "extends X above Y" reading from Śukadeva is ambiguous (gap vs. layer thickness) — see §VI.D in `VedicCosmology.md`.

**The Śiśumāra-cakra:** Model the celestial dolphin coiled around Dhruvaloka. Head pointing down, body coiling, tail at Dhruva. The Uttarāyaṇa stars are the right ribs; Dakṣiṇāyana stars are the left. Use the dolphin as a rotating cage carrying the entire star-field.

**Deliverable:** A vertical cross-section render showing the full stack from Bhū-maṇḍala to Satyaloka.

---

### Phase 7 — The Lower Lokas, Hells, and Ananta (1 day)

**Goal:** The 116,000 yoj below the disk.

**Switch back to the Meso scene** (these are localized cavities, not disk-spanning).

**Build:**
1. Beneath Meru's footprint, dig downward. The 16,000 yoj of Meru's root is already there from Phase 3.
2. Place 7 cavernous chambers, each **10,000 × 10,000 yoj** (per Viśvanātha — *not* disk-wide layers), stacked vertically:
   - Atala: Y = -16,000 to -26,000
   - Vitala: Y = -26,000 to -36,000
   - Sutala: Y = -36,000 to -46,000
   - Talātala: Y = -46,000 to -56,000
   - Mahātala: Y = -56,000 to -66,000
   - Rasātala: Y = -66,000 to -76,000
   - Pātāla: Y = -76,000 to -86,000
3. **The hellish planets**: cluster of 21 (or 28) regions to the **south** of the lower-loka stack and above the inner waters. The text places them spatially distinct from the bila-svarga lokas. Only Kālasūtra has a documented size (10,000 yoj circumference) — model it as a thermal punishment-ring.
4. **Lord Ananta**: at Y = -116,000 yoj (= -86,000 - 30,000). Render as a vast multi-hooded serpent — body dimensions are at the modeler's discretion since the text only says the universe sits on one of His thousands of hoods like a mustard seed, implying Ananta is **astronomically larger than the entire Brahmāṇḍa**. This breaks the model bounds intentionally.
5. **Garbhodaka Ocean**: fills everything between the bila-svarga floor (Pātāla) and the lower interior of the cosmic egg. Treat as a translucent volumetric below the disk.

**Deliverable:** A vertical cross-section render showing the disk, Meru above, the bila-svarga stack below, the hells, Ananta, and Garbhodaka.

---

### Phase 8 — Cosmic Shells (Stretch Goal)

**Goal:** The seven outer elemental shells.

**Caveat:** **The 5th Canto provides no shell thicknesses.** This phase requires importing values from SB 3.26 (or from secondary scholarship like Sadaputa Dasa's interpretation). Mark this phase clearly as "extrapolated from outside the 5th Canto source."

**Build:** Concentric shells around the Brahmāṇḍa sphere using the 10× rule with X = 1 (relative). The outermost shell becomes 10⁶ times the innermost. For visualization purposes, log-scale the thicknesses or render as labeled translucent layers rather than physically accurate.

---

### Phase 9 — Polish, Materials, Lighting, Labels (3+ days)

**Goal:** A presentable model, not just a wireframe schematic.

Tasks:
- PBR materials for gold (Meru), milk (ocean), liquor (ocean), etc.
- Atmospheric volumetrics for Garbhodaka and Aloka-varṣa.
- Lighting: the Sun is the only lightsource within the cosmic egg; everything illuminated falls off correctly with distance from the chariot's current position.
- Labels: every named feature has a 3D-billboarded label that scales with camera distance.
- Camera bookmarks: define 12+ canonical camera positions (top-down Bhū-maṇḍala, side cross-section, Meru summit, Brahmapurī interior, Sun chariot in motion, Lokāloka horizon, etc.).
- A "scale comparator" overlay that shows where the modern Earth (8,000 mi diameter) sits relative to the model — about 1,000 yojanas. (The modern Earth is **smaller than a single buttress mountain**.)

---

### Phase 10 — Interactivity (Stretch)

For an embeddable web version:
- Three.js scene with the Macro band loaded.
- Click any feature → fly camera to that feature, swap to the appropriate scale band, show a panel with the source verse and dimensions from `cosmology.json`.
- A toggle to switch between contradictory readings (square vs. rectangular Ilāvṛta, the three Golden Land widths, etc.) and watch the model rebuild.
- A time slider that runs the Sun's orbit and shows day/night sweeping over the dvīpas.

---

## V. Validation Checklist

For the model to count as "accurate to the 5th Canto," every item below must hold:

- [ ] Brahmāṇḍa is an egg-shaped sphere with interior diameter 500,000,000 yoj.
- [ ] Sun lies exactly at the geometric center of the Brahmāṇḍa.
- [ ] Bhū-maṇḍala is a flat disk (no petals, no curvature) sitting 100,000 yoj below the Sun.
- [ ] Meru is an inverted cone (16k base → 32k summit), 100k yoj total height, made of gold.
- [ ] Meru's root extends 16,000 yoj below the disk surface.
- [ ] The four buttress mountains are at the four cardinal directions, each 10,000² yoj.
- [ ] Each buttress carries a tree (1,100 yoj tall) of the documented species.
- [ ] Brahmapurī is a 10,000² yoj square at Meru's summit center.
- [ ] The eight Lokapāla cities (each 2,500² yoj) ring Brahmapurī at the 8 directions.
- [ ] Jambūdvīpa is 100,000 yoj wide, contains 9 varṣas in the documented cardinal arrangement.
- [ ] The 8 boundary mountains separate the varṣas.
- [ ] The 7 dvīpas are concentric rings with widths doubling from Plakṣa = 200,000 yoj.
- [ ] Each dvīpa is surrounded by an ocean of the correct substance and width.
- [ ] Mānasottara is a 10,000 × 10,000 yoj ring inside Puṣkaradvīpa at radial distance 15,750,000 yoj.
- [ ] The Sun chariot pivots around Meru with a 15,750,000 yoj horizontal axle and a 3,937,500 yoj vertical axle to Dhruvaloka.
- [ ] The Sun's orbital circumference is 95,100,000 yoj.
- [ ] Day/night follow the Lokapāla city pattern (sun over Indra = noon for Indra, sunrise for Yama, etc.).
- [ ] Lokāloka mountain forms a wall at radial distance 125,000,000 yoj from Meru.
- [ ] Aloka-varṣa extends 125,000,000 yoj beyond Lokāloka.
- [ ] The bila-svarga lokas are localized **cavities** beneath Meru, not disk-wide layers.
- [ ] Lord Ananta sits at Y = -116,000 yoj.
- [ ] The vertical celestial stack (Sun → Moon → Stars → planets → Saptarṣi → Dhruva → Maharloka → ... → Satyaloka) has each spacing matching the table in §XI of `VedicCosmology.md`.
- [ ] Every interpretive choice from §XII of `VedicCosmology.md` is documented in the model's metadata.

---

## VI. Risks and Open Problems

| Risk | Mitigation |
|---|---|
| **Float precision** at full Aloka-varṣa scale | Nested coordinate frames per §0; prefer doubles; use Unreal's "world origin shifting" or Three.js's relative-camera trick. |
| **The "lotus leaf" reading is interpretive** even though commentators push toward "flat plate" | Build the disk as truly flat by default; expose a scalar "petal_height" parameter for the symbolic-3D-petals reading. |
| **Ilāvṛta dimension contradiction** | Build both readings; toggle in metadata. |
| **Lokāloka radial-arithmetic gap** (Phase 2 doesn't cleanly close to 250M) | Document the unaccounted ≈ 90M yoj as "Lokāloka mountain consumes this." Don't hide the gap. |
| **Cosmic shells are not in the 5th Canto** | Build them only as a stretch goal labeled "extrapolated from SB 3.26." |
| **Many dimensions are missing (gaps in §XII)** | Use placeholder values from interpretive consensus (TOVP, Sadaputa Dasa) but mark every placeholder in metadata. Never let interpolations propagate as "from text." |
| **"Up" is theological not strictly geometric** | The Y axis is defined by Dhruva (head) → Ananta (base). Document the choice. |

---

## VII. References for the Modeler

* **`VedicCosmology.md`** — primary data source. Every value in this plan traces back to a row in §XI of that document.
* **`commentaries-on-5th-canto-bhagavatam-danavir-goswami.md`** — the original Bhāgavatam text with commentaries.
* **`aistudio_vedic_cosmology_convo.md`** — the AI Studio extraction conversation that produced the spatial data.
* **External (interpretive, not in source text):**
  - Sadaputa Dasa (Richard L. Thompson), *Mysteries of the Sacred Universe* — the most rigorous secondary scholarship reconciling 5th Canto cosmology with modern astronomy.
  - The **Temple of Vedic Planetarium (TOVP)** in Māyāpur — an ongoing physical-architectural attempt at the same task; their published planetarium dome dimensions are useful as a sanity check.
  - **Bhāgavatam Cantos 2, 3, 11** — for the cosmic shells and creation hierarchy that the 5th Canto omits.

---

## VIII. Suggested Initial Sprint (1 week solo)

A minimum-viable end-to-end pass producing something visually compelling:

1. **Day 1:** Generate `cosmology.json` from `VedicCosmology.md` §XI. Set up the Blender project with the three nested scale bands.
2. **Day 2:** Phase 1 (cosmic egg skeleton) + Phase 2 (dvīpa rings). First top-down render of Bhū-maṇḍala.
3. **Day 3:** Phase 3a–b (Meru + buttress mountains). First side render with Meru rising.
4. **Day 4:** Phase 3c–e (varṣas and boundary mountains). Jambūdvīpa close-up render.
5. **Day 5:** Phase 5 (Sun chariot mechanical rig + animation). One-orbit GIF.
6. **Day 6:** Phase 6 (vertical celestial stack) + Phase 7 (lower lokas).
7. **Day 7:** Polish, lighting, labels, hero render.

After day 7 you have a complete-but-rough model. Phase 4 (Brahmapurī micro-detail) and Phase 9 (polish) become iterative passes.

---

## IX. What This Model Is, and What It Isn't

**It is:** a faithful 3D realization of the explicit spatial dimensions and structural relationships described in the cosmological chapters of the 5th Canto of the *Śrīmad-Bhāgavatam* and its primary Sanskrit commentators.

**It is not:**
* A claim that this is the true physical structure of the universe.
* A polemic for or against modern cosmology.
* A "fixed" or "corrected" version of the text — contradictions are preserved as toggles, not silently resolved.
* Comprehensive of *all* Bhāgavatam cosmology — the 5th Canto is one specific layer; Cantos 2, 3, 8, and 11 add material that is intentionally out of scope here.

The model exists to make a 1,500-year-old textual description **navigable** — so a person can look up at Meru, walk through Brahmapurī, watch the Sun's chariot trace its 95 million yojana circle around Mānasottara, and understand the geometry as a coherent spatial system rather than a list of measurements in a dense sacred text.
