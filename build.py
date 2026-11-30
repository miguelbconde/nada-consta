# Monta o jogo: embute a fonte VT323 e gera duas versões:
#   dist/index.html            -> versão pública (Cloudflare), sem seletor de capítulos
#   dev/nada-consta-capitulos.html -> versão do CEO, com seletor de capítulos (não vai para o site)
import base64, hashlib, pathlib
root = pathlib.Path(__file__).parent
font = base64.b64encode((root / 'font' / 'vt323-latin-400-normal.woff2').read_bytes()).decode()
src = (root / 'src' / 'game.html').read_text(encoding='utf-8').replace('__FONT__', font)
pub = src.replace('const DEV=__DEV__;', 'const DEV=false;')
dev = src.replace('const DEV=__DEV__;', 'const DEV=true;').replace('<title>Nada Consta — uma aventura burocrática</title>', '<title>Nada Consta — versão com capítulos</title>')
(root / 'dist' / 'index.html').write_text(pub, encoding='utf-8')
(root / 'dev').mkdir(exist_ok=True)
(root / 'dev' / 'nada-consta-capitulos.html').write_text(dev, encoding='utf-8')
ver = hashlib.sha1(pub.encode()).hexdigest()[:10]
sw = (root / 'src' / 'sw.js').read_text(encoding='utf-8').replace('__VERSION__', ver)
(root / 'dist' / 'sw.js').write_text(sw, encoding='utf-8')
print('versão', ver, len(pub), 'bytes')
