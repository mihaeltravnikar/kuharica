"""Zgradi index.html iz src/index.tpl.html in src/base.json.
Uporaba (iz korena repozitorija): python3 src/build.py"""
from pathlib import Path
root=Path(__file__).resolve().parent.parent
tpl=(root/'src/index.tpl.html').read_text(encoding='utf8')
base=(root/'src/base.json').read_text(encoding='utf8').replace('<','\\u003c')
(root/'index.html').write_text(tpl.replace('/*BASE*/',base),encoding='utf8')
print('index.html zgrajen')
