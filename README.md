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

## Deploying
GitHub Pages → Settings → Pages → Deploy from branch `main`, folder `/`. **This repo is private; Pages on a private repo needs a paid GitHub plan** (or make the repo public).

## Before pilot launch
- Replace placeholder read-aloud narration with licensed BH365 chapter text.
- Get written BH365 approval for the logo and media; consider self-hosting the media files in `/assets`.
- Swap video search links for specific approved videos.
- Historical review of all exhibit text by BH365 scholars.
- 3D artifacts are symbolic procedural models, not documented artifacts.
