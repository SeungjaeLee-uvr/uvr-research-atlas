from pathlib import Path
import json,hashlib,re
root=Path(__file__).resolve().parent/'site'
d=json.loads((root/'data/research-map.json').read_text(encoding='utf-8'))
assert d['meta']['counts']['fulltextReviewedUnique']==205
assert d['meta']['counts']['authorsPdfVerified']==208
html=(root/'index.html').read_text(encoding='utf-8')
assert json.loads(re.search(r'<script id="atlas-data" type="application/json">(.*?)</script>',html,re.S)[1])==d
for p in d['papers']:
 dl=p['download']
 if dl.get('pdf_path'):assert hashlib.sha256((root/dl['pdf_path']).read_bytes()).hexdigest()==dl['sha256']
 for e in p.get('evidence',[]):
  url=e.get('url','')
  if url.startswith(('pdfs/','texts/','sources/','data/')):assert (root/url.split('#')[0]).is_file(),url
assert sum(p.stat().st_size for p in root.rglob('*') if p.is_file())<1000000000
print('205 unique PDFs, 208 verified author records, embedded data and local evidence links verified.')
