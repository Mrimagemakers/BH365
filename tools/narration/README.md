# Narration toolkit (ElevenLabs — Lamont Hightower voice)

Regenerates every recorded voice on the site with ElevenLabs voice `nDWjPLxl5mesFYZ4NbuW`.

Needs `ELEVENLABS_API_KEY` in the environment (never commit it) and network access to `api.elevenlabs.io`, plus `ffmpeg` and Python Pillow.

```bash
python3 tools/narration/eleven.py test     # one short clip -> assets/audio/_voice-test.mp3 (delete after listening)
python3 tools/narration/eleven.py clips    # 24 exhibit narrations, 18 map-figure bios, 3 stage-book pages -> assets/audio/
python3 tools/narration/make_films.py      # rebuilds the 6 exhibit films in assets/films/ with the same voice
```

`exhibits.json` and `extra.json` hold the narration text; `scripts.py` holds the film scripts; `stills/` holds the film backgrounds.
Without a key, `make_films.py` falls back to the Piper voice if Piper is installed.
