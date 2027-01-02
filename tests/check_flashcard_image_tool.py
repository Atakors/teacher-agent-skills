"""Check generated raster provenance and routing in the flashcard patch, not native client behavior."""
from pathlib import Path
from pypdf import PdfReader
from hashlib import sha256
import sys,tempfile,shutil
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
import build_phase3_samples as renderer
from build_starters import starter,LEVELS
n=0
def check(x,name):
 global n
 assert x,name
 n+=1;print('PASS:',name)
words=('book','bag','pen','chair')
skill=(R/'skills/flashcards-maker/SKILL.md').read_text()
check('invoke the **available AI image-generation tool**' in skill and 'Do not merely write prompts' in skill,'actual image tool default')
check('never silently replace the artwork with SVG or programmatic clip art' in skill and 'word-only deck' in skill,'honest unavailable-tool branch')
check('separately typeset layout elements' in skill and 'must not draw the pictured objects' in skill,'separate photo/art and layout')
check('host does not expose' in skill and 'No external provider/account or API charges unless separately requested' in skill,'no false tool or access promise')
for g in getattr(__import__('build_starters'),'ALL_LEVELS',LEVELS):
 s=(R/'starters'/f'{g}.txt').read_text()
 check(s==starter(g) and 'invoke the **available AI image-generation tool**' in s and 'never silently replace the artwork with SVG' in s,f'{g} exact regenerated starter')
art=R/'skills/flashcards-maker/examples/art'
hashes=[sha256((art/(word+'.jpg')).read_bytes()).hexdigest() for word in words]
check(len(set(hashes))==4,'four distinct generated source images')
def check_pdf(path):
 p=PdfReader(path).pages[0];x=p['/Resources']['/XObject'];order=[o[0][0] for o in p.get_contents().operations if o[1]==b'Do']
 check(len(order)==4 and len(x)==4 and all(x[k].get_object()['/Subtype']=='/Image' for k in order),'four raster image paint operations; no SVG object stream')
 check([sha256(x[k].get_object().get_data()).hexdigest() for k in order]==hashes,'exact JPEG bytes and book/bag/pen/chair order')
 check(all(x[k].get_object()['/Width']>=600 and x[k].get_object()['/Height']>=600 for k in order),'adequate raster source resolution')
 labels=[i.strip() for i in p.extract_text().splitlines() if i.strip() in words];check(labels==list(words),'four separate typed English labels in matching order')
check_pdf(R/'skills/flashcards-maker/examples/school-objects-flashcards.pdf')
with tempfile.TemporaryDirectory() as td:
 f=Path(td)/'sample.pdf';renderer.flashcards(f);check_pdf(f)
 original=renderer.ROOT;renderer.ROOT=Path(td)/'missing'
 try:
  try:renderer.flashcards(Path(td)/'must-not-exist.pdf')
  except FileNotFoundError as exc:check('do not substitute vector art' in str(exc),'missing artwork fails closed')
  else:raise AssertionError('missing artwork silently replaced')
 finally:renderer.ROOT=original
print(f'{n} flashcard-image-tool checks passed.')
