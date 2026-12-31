# BH365 × PenGame Publishing — Immersive Learning Companion (Phase 2, v0.2)

**Independent concept demonstration by PenGame Publishing, LLC.** Not an official Black History 365 publication. BH365 curriculum and media permissions are pending.

Single-file WebXR / Three.js site (`index.html`) designed to pair with the Black History 365 book series (Elementary 1–6, Middle 7–8, 9th & Above) through grade-specific QR bookmarks. No textbook reprints needed.

## What's inside
| Module | Highlights |
|---|---|
| Virtual Spaces | 4 switchable 3D worlds; Heritage Rotunda with 6 exhibits (Underground Railroad, Garrett Morgan, Montgomery Bus Boycott, Black Inventors, Harlem Renaissance, African Civilizations); grade-adaptive docent drawer, audio narration, live Wikipedia / Simple English summaries; **Meta Quest VR** with trigger-to-teleport between exhibits |
| Global Diaspora Map | 18 historical figures, region/era filters, trade and freedom corridors |
| AR & 3D Asset Lab | 360° orbit, exploded view, X-ray, hotspots, .glb/.gltf/.obj import; **real camera AR placement** (WebXR hit-test) on ARCore Android Chrome and Quest 3, with a desk preview fallback everywhere else |
| Trivia, Modules & Games | Kahoot-style team trivia, 6 learning modules with flashcards, 4 games |
| Videos & BH365 Media | Official BH365 YouTube videos, flyer and images (loaded from blackhistory365education.com), plus free PBS / Internet Archive / Wikimedia search collections |
| Dashboard | XP, badges, adaptive quiz, field notebook, **QR Bookmark Studio** (printable 2.5"×8" PNG) |
| Teachers | Grade-adapted printable lesson plans, smartboard presentation mode, pilot framework |

## QR deep links
`https://mrimagemakers.github.io/BH365/?grade=elementary|middle|high|prek&exhibit=<id>&tab=<tab>`
Exhibit ids: `underground-railroad`, `garrett-morgan`, `montgomery-boycott`, `black-inventors`, `harlem-renaissance`, `african-civilizations`.

## Realism & assets (v0.2.1)
- Physically based rendering: ACES tone mapping, soft shadows, image-based lighting (RoomEnvironment + Poly Haven HDRIs).
- Rotunda: clearcoat marble, brick drum wall, dome with oculus, gallery spotlights, glass vitrines.
- Sankoré stage: real-time desert sky, dunes, mud-brick mosque façade and minarets with toron stakes, live open-book pages, fire braziers.
- Presentation Hall: hardwood floor, brick wall, live slide screen, audience sofas.
- Trivia Arena: night starfield, polished tile floor, stadium bowl, spotlights.
- Free glTF models in `assets/models` (Khronos sample assets, CC0 / CC BY). Credits: `assets/CREDITS.md`.
- Assets load over http(s) only; opening `index.html` straight from disk falls back to procedural materials.
- Models in `assets/models` are Draco-compressed (Dec 2026: 39.6 MB down to 12.9 MB, same look). The decoder is in `assets/libs/draco` so it also works offline.
  To add a new model, compress it first: `npx @gltf-transform/cli draco in.glb assets/models/Name.glb --method edgebreaker` (uncompressed models still load).

## Graphics engine (v0.3)
Five quality tiers in the museum toolbar (**Graphics** menu). **Auto** picks one for the device; anyone can override it, and the choice is remembered.

| Tier | Meant for | What it turns on |
|---|---|---|
| Performance | Quest 2, older phones, low-end Chromebooks | Lower resolution, 1K shadows, no post effects, strongest foveation in VR |
| Balanced | Quest 3 / 3S, modern phones, Chromebooks | Bloom, color grade, light shafts, dust, 1K shadows |
| High | Most laptops and desktops | + GTAO ambient occlusion, 2K shadows, 4x MSAA |
| Ultra | Gaming PCs (RTX / Radeon RX / Apple M Pro-Max) | + SMAA, 4K shadows, 16x anisotropic textures |
| Cinematic | Trailers, store art, screenshots | Everything at maximum, film grain, fixed full resolution |

- **Adaptive resolution:** on every tier except Cinematic, the pixel ratio steps down when frames run long (over 24 ms) and back up when there's headroom.
- **VR:** headsets always render straight to the headset with no post effects (comfort and frame timing). Fixed foveated rendering is set per tier for the museum, AR Lab and spatial-learning sessions.
- **Photo button:** saves the current view as a PNG up to 3840 px wide with every effect on, with no interface on top.
- **Sankoré stage sky:** Golden Hour, Midday, Dusk and Night (stars, moonlight, braziers take over), plus wind-blown sand.
- **Rotunda:** volumetric-style light shaft and light pool under the oculus.
- QA: `window.__bh365Gfx.status()` in the console reports the tier, pixel ratio, FPS and frame time.
- Before/after: `docs/graphics/before-after-v0.3.jpg`.

Not done in this pass, and why: photo-scanned assets (Megascans/Fab/Sketchfab) need licenses picked and paid for. Skeletal character animation needs character models the site doesn't have yet. KTX2 textures: the site's 9 textures are already small WebP files, so the gain is minimal. Google Photorealistic 3D Tiles / Cesium need API keys and billing, and they don't fit an indoor museum.

## Editing styles
Tailwind CSS is compiled and inlined (no CDN). After changing classes in `index.html`, run `npm install` once, then `npm run build:css`.

## BH365 store links
Grade-matched book links in the exhibit guide, plus a full "BH365 Books & Products" section (Videos & Media tab) linking to blackhistory365education.shop collections.

## Deploying
GitHub Pages → Settings → Pages → Deploy from branch `main`, folder `/`. Live at https://mrimagemakers.github.io/BH365/.

## Before pilot launch
- Replace placeholder read-aloud narration with licensed BH365 chapter text.
- Get written BH365 approval for the logo and media; consider self-hosting the media files in `/assets`.
- Swap video search links for specific approved videos.
- Historical review of all exhibit text by BH365 scholars.
- 3D artifacts are symbolic procedural models, not documented artifacts.
