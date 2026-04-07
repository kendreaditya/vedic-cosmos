# Vedic Cosmos

An interactive 3D viewer of the cosmology described in the **5th Canto of the Śrīmad-Bhāgavatam** (chapters 16–26), with a side-by-side modern astronomical view for direct comparison.

**[→ Open the live viewer](https://kendreaditya.github.io/vedic-cosmos/)**

## What it shows

- **Bhū-maṇḍala** — the great earthly disc, 500 million yojanas across
- **Mt. Sumeru** — the golden axis-mountain at its center, with Brahmapurī and the eight Lokapāla cities on its summit
- **The 7 dvīpas + 7 oceans** — concentric island-continents and oceans of milk, honey, ghee, etc.
- **Mānasottara & Lokāloka** — the great ring mountains
- **The Sun chariot** — animated, orbiting Sumeru on Mānasottara's rim
- **The vertical loka stack** — Sun → Moon → planets → stars → Dhruvaloka → Maharloka → Satyaloka
- **Lower lokas + Lord Ananta-Śeṣa** — the seven bila-svarga cavities and the cosmic serpent
- **Modern cosmology side-by-side** — Earth, Sun, planets, asteroid belt, heliopause, Oort cloud, Proxima Centauri, Milky Way, Andromeda, observable universe — all to the same scale

Click any feature to see verse references, dimensions in yojanas + miles, and commentator notes.

## Controls

- **Scale** — *True 1:1* (every dimension at its real proportional size, 1 unit = 100,000 yojanas) or *Hybrid* (log-compressed beyond Jambūdvīpa for visibility)
- **Compare** — single Vedic view or side-by-side with modern cosmology (default: ON)
- **Orientation** — vertical or horizontal layout for the modern solar system (default: vertical, mirrors the Vedic loka stack)
- **Camera bookmarks** — fly between Mt. Sumeru, Brahmapurī, the dvīpas, the Sun's orbit, the Lokāloka wall, and the comparison shots
- **Layers** — toggle the Brahmāṇḍa shell, oceans, varṣas, cities, vertical bodies, lower lokas, labels
- **Animation** — Sun chariot rotation, Śiśumāra-cakra rotation, modern planet orbits

Drag to orbit · scroll to zoom · right-drag to pan · click any feature for info.

## Sources

All dimensions and structural details come from the verses themselves and the classical Sanskrit commentators (Śrīdhara Svāmī, Viśvanātha Cakravartī, Vīrarāghava, Vijayadhvaja, Śrīvaṁśīdhara, Giridhara). See [`docs/VedicCosmology.md`](docs/VedicCosmology.md) for the structured data tables and [`docs/commentaries-on-5th-canto-bhagavatam-danavir-goswami.compressed.md`](docs/commentaries-on-5th-canto-bhagavatam-danavir-goswami.compressed.md) for the full commentary text by Dānavīra Goswāmī.

## Project layout

```
cosmology/
├── index.html                          # the entire app — three.js + inline data
├── docs/
│   ├── VedicCosmology.md               # structured cosmology reference
│   ├── vedic_cosmology_3d_plan.md      # design notes for the viewer
│   ├── commentaries-on-5th-canto-…md   # commentary text
│   └── aistudio_vedic_cosmology_convo.md
└── scripts/
    └── balarama_to_iast.py             # transliteration helper
```

The app is a single self-contained `index.html` that pulls Three.js from a CDN — no build step.

## Running locally

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

Or just open `index.html` directly in a browser (some browsers block ES module imports from `file://` — if so, use the server above).

## License & attribution

Verses and commentary are public-domain religious texts. The 3D viewer code is offered freely for educational use.
