# Monta o jogo: embute a fonte VT323 no HTML e gera dist/ pronto para o Cloudflare Pages.
import base64, hashlib, pathlib
root = pathlib.Path(__file__).parent
font = base64.b64encode((root / 'font' / 'vt323-latin-400-normal.woff2').read_bytes()).decode()
html = (root / 'src' / 'game.html').read_text(encoding='utf-8').replace('__FONT__', font)
dist = root / 'dist'
(dist / 'index.html').write_text(html, encoding='utf-8')
ver = hashlib.sha1(html.encode()).hexdigest()[:10]
sw = (root / 'src' / 'sw.js').read_text(encoding='utf-8').replace('__VERSION__', ver)
(dist / 'sw.js').write_text(sw, encoding='utf-8')
print('versão', ver, len(html), 'bytes')
