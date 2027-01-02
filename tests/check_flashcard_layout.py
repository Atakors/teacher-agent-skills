"""Test all 1–9 card densities, both orientations, and exact no-filler pagination."""
from pathlib import Path
import math,sys,tempfile
from pypdf import PdfReader
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'skills/flashcards-maker/scripts'))
from render_flashcards import grid,plan,render
n=0
def check(x,desc):
 global n
 assert x,desc
 n+=1;print('PASS:',desc)
art=R/'skills/flashcards-maker/examples/art'
# Label-only QA fixtures are deliberately not teaching materials.
words=[{'label':f'Fixture {i:02}'} for i in range(1,14)]
real=[{'label':w,'image':str(art/(w+'.jpg'))} for w in ('book','bag','pen','chair')]
with tempfile.TemporaryDirectory() as td:
 for orient in ('portrait','landscape'):
  for count in range(1,10):
   cols,rows=grid(count,orient);W,H,items=plan(words,count,'word-only',orient)
   check(cols*rows>=count and len(items)==len(words),f'{orient} {count}: valid capacity, no filler')
   check(all(x>=12*72/25.4-.01 and y>=12*72/25.4-.01 and x+w<=W-12*72/25.4+.01 and y+h<=H-12*72/25.4+.01 for x,y,w,h in (i['rect'] for i in items)),f'{orient} {count}: all rectangles inside margins')
   for p in range(1,math.ceil(len(words)/count)+1):
    rs=[i['rect'] for i in items if i['page']==p]
    assert len(rs)==min(count,len(words)-(p-1)*count)
    for i,(x,y,w,h) in enumerate(rs):
     for x2,y2,w2,h2 in rs[i+1:]:assert x+w<=x2 or x2+w2<=x or y+h<=y2 or y2+h2<=y
   f=Path(td)/f'{orient}-{count}.pdf';render(words,count,f,mode='word-only',orientation=orient)
   pdf=PdfReader(f);texts=[p.extract_text() for p in pdf.pages]
   check(len(texts)==math.ceil(len(words)/count) and all(abs(float(p.mediabox.width)-W)<.1 and abs(float(p.mediabox.height)-H)<.1 for p in pdf.pages),f'{orient} {count}: exact A4 pages')
   check(all([i['label'] for i in words[p*count:(p+1)*count]]==[s for s in txt.splitlines() if s.startswith('Fixture ')] for p,txt in enumerate(texts)),f'{orient} {count}: exact label order and partial last page')
 for count in range(1,10):
  f=Path(td)/f'actual-{count}.pdf';render(real,count,f,title='School objects')
  pdf=PdfReader(f);pops=[sum(op==b'Do' for _,op in p.get_contents().operations) for p in pdf.pages]
  check(pops==[min(count,len(real)-i) for i in range(0,len(real),count)],f'{count} picture-word: exact real-raster image placements')
  check([s for p in pdf.pages for s in p.extract_text().splitlines() if s in ('book','bag','pen','chair')]==['book','bag','pen','chair'],f'{count} picture-word: exact taught words, no repeats')
 f=Path(td)/'pictures-only.pdf';render(real,3,f,mode='picture-only');check(not any(w in p.extract_text().splitlines() for p in PdfReader(f).pages for w in ['book','bag','pen','chair']),'picture-only leaves labels off')
 for bad in (0,10,-1,2.5,True,'4'):
  try:grid(bad,'portrait')
  except ValueError:check(True,f'reject invalid density {bad!r}')
  else:raise AssertionError('invalid density accepted')
 try:render([{'label':'book','image':'fake.svg'}],4,Path(td)/'never.pdf')
 except ValueError:check(not (Path(td)/'never.pdf').exists(),'invalid non-raster image fails before file creation')
 else:raise AssertionError('SVG accepted')
skill=(R/'skills/flashcards-maker/SKILL.md').read_text()
check('Choose a whole number from 1 to 9' in skill and 'Wait for the answer before generating images' in skill,'ask and wait before creation')
check('If the teacher gives a valid number already, do not ask again' in skill and 'never silently choose a default' in skill,'skip repeated question for explicit density')
check('Do not add bordered blank cards' in skill and 'last partial page put only the remaining cards' in skill,'no padding or invented vocabulary')
check('do not change the number silently' in skill and '4 or 6 cards per page' not in skill,'chosen density persists, no legacy default')
for p in (R/'starters').glob('*.txt'):
 check('How many flashcards per A4 page? Choose a whole number from 1 to 9' in p.read_text(),f'{p.stem}: starter includes selection')
print(f'{n} flashcard-layout checks passed.')
