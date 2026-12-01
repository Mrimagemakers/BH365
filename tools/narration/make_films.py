import subprocess, json, pathlib, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from scripts import FILMS

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent.parent
STILLS = ROOT / 'stills'
WORK = pathlib.Path('/tmp/bh365-films/work'); WORK.mkdir(parents=True, exist_ok=True)
OUT = REPO / 'assets' / 'films'; OUT.mkdir(exist_ok=True)
PIPER = '/home/claude/tts/piper/piper'
VOICE = '/home/claude/tts/v-libritts-high/en-us-libritts-high.onnx'
SPEAKER = '161'
W, H, FPS = 1280, 720, 30
ORANGE = (247, 134, 30); CREAM = (255, 236, 214)
F = '/usr/share/fonts/opentype/inter/'
ARCHIVO = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
font = lambda f, s: ImageFont.truetype(f, s)

def tts(text, wav):
    subprocess.run([PIPER, '-m', VOICE, '-s', SPEAKER, '--length_scale', '1.08', '--sentence_silence', '0.25', '-f', str(wav)],
                   input=text.encode(), stderr=subprocess.DEVNULL, check=True)
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(wav)]))
    return d

import os
if os.environ.get('ELEVENLABS_API_KEY'):
    from eleven import tts  # Lamont Hightower voice via ElevenLabs

def cover(img, w=W, h=H):
    r = max(w / img.width, h / img.height)
    img = img.resize((int(img.width * r) + 1, int(img.height * r) + 1), Image.LANCZOS)
    x = (img.width - w) // 2; y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))

def wrap(draw, text, fnt, maxw):
    words, lines, line = text.split(), [], ''
    for w in words:
        t = (line + ' ' + w).strip()
        if draw.textlength(t, font=fnt) > maxw and line:
            lines.append(line); line = w
        else:
            line = t
    if line: lines.append(line)
    return lines

def caption_overlay(text, path):
    """Transparent full-frame PNG with a lower-third caption bar."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fnt = font(F + 'Inter-Medium.otf', 30)
    lines = wrap(d, text, fnt, W - 220)
    lh = 40; bh = lh * len(lines) + 36; y0 = H - bh - 34
    d.rounded_rectangle((70, y0, W - 70, y0 + bh), 18, fill=(8, 6, 5, 205), outline=ORANGE + (180,), width=2)
    for i, ln in enumerate(lines):
        d.text((W / 2, y0 + 18 + i * lh + lh / 2), ln, font=fnt, fill=(255, 255, 255, 255), anchor='mm')
    im.save(path)

def brand(d):
    d.rectangle((0, 0, W // 3, 8), fill=ORANGE); d.rectangle((W // 3, 0, 2 * W // 3, 8), fill=(10, 10, 10)); d.rectangle((2 * W // 3, 0, W, 8), fill=(255, 255, 255))

def title_card(film, path):
    bg = Image.open(STILLS / 'rotunda_wide.jpg').convert('RGB')
    bg = bg.crop((260, 90, bg.width - 260, bg.height - 70))
    bg = cover(bg).filter(ImageFilter.GaussianBlur(3)); bg = ImageEnhance.Brightness(bg).enhance(0.38)
    d = ImageDraw.Draw(bg); brand(d)
    d.text((90, 210), f'EXHIBIT {film["num"]}', font=font(F + 'Inter-Bold.otf', 30), fill=ORANGE)
    y = 260
    for ln in wrap(d, film['title'], font(ARCHIVO, 64), W - 180):
        d.text((90, y), ln, font=font(ARCHIVO, 64), fill=(255, 255, 255)); y += 82
    d.text((92, y + 10), film['years'], font=font(F + 'Inter-Medium.otf', 32), fill=CREAM)
    d.text((92, H - 70), 'BH365 × PenGame Publishing • Immersive Learning Companion', font=font(F + 'Inter-Medium.otf', 22), fill=(200, 190, 180))
    bg.save(path)

def quote_card(film, path):
    im = Image.new('RGB', (W, H), (10, 8, 7)); d = ImageDraw.Draw(im); brand(d)
    d.text((W / 2, 150), 'PRIMARY SOURCE', font=font(F + 'Inter-Bold.otf', 26), fill=ORANGE, anchor='mm')
    q, attr = film['quote']
    size = 44 if len(q) < 120 else 36
    fq = font(F + 'Inter-Italic.otf', size)
    lines = wrap(d, q.strip('“”'), fq, W - 260)
    y = 230
    d.text((110, y - 40), '“', font=font(ARCHIVO, 110), fill=ORANGE)
    for ln in lines:
        d.text((W / 2, y + 20), ln, font=fq, fill=(255, 255, 255), anchor='mm'); y += int(size * 1.45)
    d.text((W / 2, y + 60), '— ' + attr, font=font(F + 'Inter-Medium.otf', 26), fill=CREAM, anchor='mm')
    im.save(path)

def end_card(film, path):
    im = Image.new('RGB', (W, H), (10, 8, 7)); d = ImageDraw.Draw(im); brand(d)
    d.text((W / 2, 250), 'Explore this exhibit in 3D, AR & VR', font=font(ARCHIVO, 50), fill=(255, 255, 255), anchor='mm')
    d.text((W / 2, 320), 'mrimagemakers.github.io/BH365', font=font(F + 'Inter-Medium.otf', 30), fill=ORANGE, anchor='mm')
    small = font(F + 'Inter-Regular.otf', 20)
    for i, t in enumerate([
        'Independent concept demonstration by PenGame Publishing, LLC — not an official BH365 publication.',
        '3D models: PenGame Publishing (made with Meshy AI). Narration voice: Piper “LibriTTS” (CC BY 4.0).',
        'Artifacts shown are artist’s models, not museum objects.']):
        d.text((W / 2, 520 + i * 32), t, font=small, fill=(190, 180, 170), anchor='mm')
    im.save(path)

def segment(img_path, cap_path, wav, dur, out, zoom=True):
    frames = int((dur + 0.7) * FPS)
    vf = (f"[0:v]scale=1600:900,zoompan=z='min(zoom+0.0007,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}" if zoom
          else f"[0:v]scale={W}:{H},loop=loop={frames}:size=1:start=0,fps={FPS}")
    vf += f",fade=t=in:st=0:d=0.35,fade=t=out:st={(frames / FPS) - 0.35:.2f}:d=0.35[bg]"
    inputs = ['-loop', '1', '-t', f'{frames / FPS:.2f}', '-i', str(img_path)]
    if cap_path:
        inputs += ['-i', str(cap_path)]; vf += ';[bg][1:v]overlay=0:0[v]'; amap = 2
    else:
        vf += ';[bg]null[v]'; amap = 1
    inputs += ['-i', str(wav)]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', vf, '-map', '[v]', '-map', f'{amap}:a',
                    '-af', 'apad', '-t', f'{frames / FPS:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
                    '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '96k', '-ar', '44100', '-ac', '1', str(out)], check=True)

for ex, film in FILMS.items():
    if len(sys.argv) > 1 and ex not in sys.argv[1:]: continue
    wd = WORK / ex; wd.mkdir(exist_ok=True)
    title_card(film, wd / 'title.jpg'); quote_card(film, wd / 'quote.jpg'); end_card(film, wd / 'end.jpg')
    parts = []
    for i, (vis, text) in enumerate(film['segments']):
        if vis == 'quote' and text is None:
            q, attr = film['quote']; who = attr.split(',')[0]
            text = f'{who} said: {q}'
        wav = wd / f'seg{i}.wav'; dur = tts(text, wav)
        if vis in ('title', 'quote', 'end'):
            img = wd / f'{vis}.jpg'; cap = None
        else:
            img = STILLS / f'{ex}_{vis}.jpg'
            cap = wd / f'cap{i}.jpg'; caption_overlay(text, cap)
        seg = wd / f'seg{i}.mp4'; segment(img, cap, wav, dur, seg, zoom=vis not in ('quote', 'end'))
        parts.append(seg)
    (wd / 'list.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
    out = OUT / f'{ex}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(wd / 'list.txt'), '-c', 'copy', '-movflags', '+faststart', str(out)], check=True)
    # poster frame for the video screen before playback
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '1.2', '-i', str(out), '-frames:v', '1', '-q:v', '4', str(OUT / f'{ex}.jpg')], check=True)
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(out)]))
    print(ex, f'{d:.1f}s', out.stat().st_size // 1024, 'KB')
