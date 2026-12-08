"""Check publication integrity using only Python's standard library."""
from pathlib import Path
import hashlib
import json
import re
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'docs/provenance.json').read_text(encoding='utf-8'))
for entry in manifest['files']:
    content = (root / entry['path']).read_bytes()
    assert len(content) == entry['bytes'], entry['path']
    assert hashlib.sha256(content).hexdigest() == entry['sha256'], entry['path']
notebook = json.loads((root / 'notebooks/sqli_detection_comparative.ipynb').read_text(encoding='utf-8'))
assert notebook['nbformat'] == 4
assert len(notebook['cells']) == 129
assert all(cell['cell_type'] in {'code', 'markdown', 'raw'} for cell in notebook['cells'])
for name in ('comparaison-modeles', 'matrice-confusion'):
    assert (root / f'assets/{name}.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
for md in root.rglob('*.md'):
    for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', md.read_text(encoding='utf-8')):
        if re.match(r'[a-z]+://|#|mailto:', link):
            continue
        path = unquote(link.split('#')[0])
        assert (md.parent / path).exists(), f'{md.relative_to(root)}: {link}'
assert not list((root / 'data').glob('*.csv'))
print('OK: 129 cellules, fichiers originaux intacts, figures PNG et liens locaux valides.')
print('Aucun entraînement ni chargement joblib effectué par ce contrôle.')
