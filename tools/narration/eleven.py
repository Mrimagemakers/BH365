"""ElevenLabs narration (Lamont Hightower voice) for BH365 films and grade clips.
Needs ELEVENLABS_API_KEY in the environment and network access to api.elevenlabs.io.
Usage: python3 eleven.py test | clips | (imported by make_films.py)"""
import json, os, pathlib, subprocess, sys, time, urllib.request, urllib.error

VOICE_ID = 'nDWjPLxl5mesFYZ4NbuW'
MODEL = os.environ.get('ELEVEN_MODEL', 'eleven_multilingual_v2')
ROOT = pathlib.Path(__file__).resolve().parent
AUDIO = ROOT.parent.parent / 'assets' / 'audio'
OUTDIR = pathlib.Path('/tmp/bh365-eleven'); OUTDIR.mkdir(parents=True, exist_ok=True)

def _key():
    k = os.environ.get('ELEVENLABS_API_KEY')
    if not k: sys.exit('ELEVENLABS_API_KEY is not set')
    return k

def speak_mp3(text, mp3_path, stability=0.5, similarity=0.8, style=0.15):
    body = json.dumps({'text': text, 'model_id': MODEL,
                       'voice_settings': {'stability': stability, 'similarity_boost': similarity,
                                          'style': style, 'use_speaker_boost': True}}).encode()
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128'
    for attempt in range(4):
        req = urllib.request.Request(url, data=body, method='POST', headers={
            'xi-api-key': _key(), 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                pathlib.Path(mp3_path).write_bytes(r.read()); return
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='ignore')[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(4 * (attempt + 1)); continue
            raise SystemExit(f'ElevenLabs error {e.code}: {msg}')

def duration(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(p)]))

def tts(text, wav):
    """Drop-in replacement for make_films.tts: writes a WAV, returns its duration."""
    mp3 = pathlib.Path(str(wav)).with_suffix('.el.mp3')
    speak_mp3(text, mp3)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(mp3), '-ar', '22050', '-ac', '1', str(wav)], check=True)
    return duration(wav)

import re
def _clean(t):
    return re.sub(r'\s*\([^)]*[Pp]laceholder[^)]*\)', '', t).strip()

def _make(name, text):
    tmp = OUTDIR / name; out = AUDIO / name
    if not tmp.exists():
        speak_mp3(_clean(text), tmp)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-ac', '1', '-b:a', '96k', str(out)], check=True)
    print(out.name, round(duration(out), 1), 's', flush=True)

def clips():
    """24 grade-level exhibit narrations + 18 map-figure bios + 3 stage-book pages."""
    for ex in json.load(open(ROOT / 'exhibits.json')):
        for grade, text in ex['narratives'].items():
            _make(f"{ex['id']}-{grade}.mp3", f"{ex['title']}. {text}")
    extra = json.load(open(ROOT / 'extra.json'))
    for f in extra['figures']:
        _make(f"figure-{f['id']}.mp3", f['text'])
    for b in extra['book']:
        _make(f"stage-book-{b['id']}.mp3", b['text'])

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'test'
    if cmd == 'test':
        p = AUDIO.parent / 'audio' / '_voice-test.mp3'
        speak_mp3('Welcome to Black History 365, From Page to Presence.', p)
        print('ok', p, round(duration(p), 1), 's')
    elif cmd == 'clips':
        clips()
