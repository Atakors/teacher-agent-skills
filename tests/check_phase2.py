"""v1.3 private-candidate checks. Tests source index, generated packages,
anonymous classification, and actual PDF rendering. Not a certification of AI responses."""
from pathlib import Path
from itertools import product
import copy
import json
import re
import sys
import tempfile
import yaml
from pypdf import PdfReader
from docx import Document

R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
sys.path.insert(0,str(R/'skills/exit-ticket/scripts'))
sys.path.insert(0,str(R/'skills/worksheet-maker/scripts'))
from build_starters import starter, LEVELS
from classify import category,summarise
from render_worksheet import render, validate, shuffled_match
passed=0
def check(ok,label):
    global passed
    if not ok:raise AssertionError(label)
    passed+=1
    print('PASS:',label)
def read(p):return (R/p).read_text(encoding='utf-8')
d=yaml.safe_load(read('curriculum/curriculum.yaml'))['levels']
t=yaml.safe_load(read('curriculum/section-targets.yaml'))
for grade in LEVELS:
    section_order=([d[grade]['pre_sequence']['name']] if grade=='3PS' else [])+[s['name'] for seq in d[grade]['sequences'] for s in seq['sections']]
    check([a['section'] for a in t[grade]]==section_order,f'{grade} source index order')
    check(all(all(e[k] for k in ('id','section','lexis','grammar','phonics','literacy')) for e in t[grade]),f'{grade} section targets complete')
    for n,e in enumerate(t[grade]):
        if grade=='3PS' and n==0:
            check('pages' not in e and 'Maintainer' in e['source'],'pre-sequence not mislabelled as guide section')
        else:
            expected=[32+n] if grade=='3PS' else [63+n] if grade=='4PS' else [58+2*n,59+2*n]
            check(e['pages']==expected,f'{grade} {e["section"]}: exact printed page(s)')
    pack=read(f'starters/{grade}.txt')
    check(pack==starter(grade),f'{grade} regenerated starter exact')
    part=pack.split('===== BEGIN curriculum/section-targets.yaml (grade subset) =====\n')[1].split('\n===== END')[0]
    check(yaml.safe_load(part)=={grade:t[grade]},f'{grade} embedded section index exact')
    check('===== BEGIN skills/lesson-plan-dz/assets/lesson-plan-template.md =====' in pack,f'{grade} embedded editable template')
check(len({e['id'] for lev in t.values() for e in lev})==29,'unique section IDs')
check([e['handwriting'].split('case ')[-1].split(';')[0] for e in t['3PS'][1:]]==['i j l t u','I J L T U','b h k m','B H K M','n p r','N P R','c a d e g','C A D E G','o q f s','O Q F S','v w x y z','V W X Y Z'],'12 exact print letter groups')
check([e['reading_words'] for e in t['4PS']]==[30,30,30,30,35,35,35,35,40,40],'4PS section reading targets')
check([e['reading_words'] for e in t['5PS']]==[20,20,30,30,40,40],'5PS reading objective progression')
check([e['writing_words'] for e in t['5PS']]==[10,10,15,15,20,20],'5PS writing objective progression')
check('request-only can' in t['5PS'][3]['grammar'] and 'present continuous' in t['5PS'][4]['grammar'],'5PS distinct Directions/Holidays chunks')
check('/ɚ/' in t['4PS'][6]['phonics'] and 'verify' in t['4PS'][6]['phonics'],'ambiguous Food notation caveat')
check('/ð/' in t['4PS'][3]['phonics'] and '/ʊ/' in t['4PS'][2]['phonics'],'Facilities and Mapping distinct')
# Exhaustive observations: check exactly 27 valid patterns, 19 incomplete and 8 complete.
rows=[list(p) for p in product((True,False,None),repeat=3)]
expected={(True,True,True):'achieved',(True,True,False):'achieved',(True,False,True):'partial',
          (True,False,False):'partial',(False,True,True):'achieved',(False,True,False):'partial',
          (False,False,True):'needs_support',(False,False,False):'needs_support'}
for row in rows:
    expect='unassessed' if None in row else expected[tuple(row)]
    check(category(row)==expect,f'anonymous pattern {row}')
allres=summarise(rows)
check(allres['completed']==8 and allres['counts']['unassessed']==19,'unassessed not in denominator')
check(summarise([])['decision']=='collect_evidence','no data no decision')
check(summarise([[True,True,True]]*4+[[False,False,False]])['decision']=='move_on_with_retrieval','80% threshold inclusive')
check(summarise([[True,True,True]]*35+[[False,False,False]]*9)['decision']=='five_minute_reteach','35/44 fractional 79.55% stays below 80%')
check(summarise([[True,None,False]]*3)['decision']=='collect_evidence','zero completed observations despite partial attempts')
check(summarise([[True,True,True],[False,False,False]])['decision']=='five_minute_reteach','50% threshold inclusive')
check(summarise([[True,True,True]]+[[False,False,False]]*2)['decision']=='reteach_differently','below 50%')
fixture=[[True,True,True]]*20+[[True,False,True]]*6+[[False,False,False]]*4+[[True,None,None]]*5
res=summarise(fixture)
check(res['completed']==30 and res['achieved_percent']==66.7 and res['counts']=={'achieved':20,'partial':6,'needs_support':4,'unassessed':5},'aggregate fixture 35 pupils; 30 assessed')
try:category([1,True,None])
except ValueError: passed+=1;print('PASS: reject non-boolean field')
else:raise AssertionError('integer accepted')
# Worksheet input and actual output.
sp=json.loads(read('skills/worksheet-maker/examples/4ps-mapping.json'));validate(sp)
pairs=sp['tasks'][1]['pairs']
for n in range(2,6):
    ps=[[f'L{i}',f'R{i}'] for i in range(n)]
    for seed in range(50):
        right=shuffled_match(ps,seed)
        assert sorted(right)==sorted(b for a,b in ps) and all(b!=right[i] for i,(a,b) in enumerate(ps))
    check(True,f'matching derangement length {n}, 50 seeds')
# Solve from the map separately, without reading key.
top=sp['diagram']['top'];bot=sp['diagram']['bottom']
check(sp['tasks'][0]['answer'].lower()=='schoolyard' and abs(bot.index('Schoolyard')-bot.index('Canteen'))==1,'choice solved from positions')
for left,right in pairs:
    check(right=='opposite the '+bot[top.index(left)].lower(),f'match {left} solved against map')
check(abs(bot.index('Toilets')-bot.index('Canteen'))==1 and 'next to the canteen' in sp['tasks'][2]['answer'],'written key solved')
for mut in ['wrong_choice','duplicate_match','arabic']:
    bad=copy.deepcopy(sp)
    if mut=='wrong_choice':bad['tasks'][0]['answer']='missing'
    elif mut=='duplicate_match':bad['tasks'][1]['pairs'][0][1]=bad['tasks'][1]['pairs'][1][1]
    else:bad['title']='مرحبا'
    try:validate(bad)
    except ValueError:passed+=1;print('PASS: rejects',mut)
    else:raise AssertionError(mut)
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'worksheet.pdf';render(sp,out);r=PdfReader(str(out))
    check(len(r.pages)==2 and all(abs(float(p.mediabox.width)-595.276)<.1 and abs(float(p.mediabox.height)-841.89)<.1 for p in r.pages),'actual A4 learner page + separate key')
    pp,kk=(p.extract_text() for p in r.pages)
    check('Teacher answer key' not in pp and 'Teacher answer key' in kk,'teacher key separate')
    check('Library to C' in kk and 'Classroom to A' in kk and 'Staffroom to B' in kk,'key follows shuffled order')
    doc=Document(R/'skills/lesson-plan-dz/assets/lesson-plan-template.docx')
    check(len(doc.tables)==3 and any('60 / 45' in c.text for row in doc.tables[0].rows for c in row.cells),'Word contains native editable tables')
    field=doc.tables[0].rows[1].cells[2];field.text='Greet and retrieve familiar school words.'
    copyfile=Path(tmp)/'filled-copy.docx';doc.save(copyfile)
    check(Document(copyfile).tables[0].rows[1].cells[2].text=='Greet and retrieve familiar school words.','programmatic edit/save/reopen Word copy')
reading=read('examples/5ps-holidays-reading.md')
excerpt=reading.split('## Pupil text (40 words)\n\n',1)[1].split('\n\nRead and answer.',1)[0]
check(len(excerpt.split())==40,'5PS original passage word count')
model=re.search('Model for teacher eyes only, do not reveal as the pupil.s answer: “([^”]+)”',reading).group(1)
check(len(model.split())==20,'5PS teacher-only writing model count')
check('Lina' in excerpt and 'beach' in excerpt and 'Omar is going to the mountain in spring' in excerpt and 'Sara is going to the hotel in summer' in excerpt,'5PS separate person-destination pairs')
print(f'{passed} phase-2 checks passed.')
