"""Inline the compiled Tailwind CSS into index.html between the tailwind markers."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
css = (root / 'tools' / '.tailwind.out.css').read_text()
html = (root / 'index.html').read_text()
new = re.sub(r'/\* tailwind:start \*/.*?/\* tailwind:end \*/', lambda _: '/* tailwind:start */\n' + css + '\n/* tailwind:end */', html, flags=re.S)
(root / 'index.html').write_text(new)
print(f'Inlined {len(css):,} bytes of Tailwind CSS')
