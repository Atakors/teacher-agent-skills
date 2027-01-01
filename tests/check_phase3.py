"""Private v1.4 candidate QA: validate 12 workflows, package, source index,
anonymous remediation, sample PDF dimensions/keys and information gap.
Static and deterministic checks, not a claim of actual pupil performance.
"""
from pathlib import Path
import tempfile
import shutil
import importlib.util
import json
import re
import sys
import yaml
from pypdf import PdfReader
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
from build_starters import starter,SKILLS,LEVELS
from build_phase3_samples import OBJECTS,LISTEN,SPEAK,ROLE_LEDGER,flashcards,listening,speaking
sys.path.insert(0,str(R/'skills/remediation-planner/scripts'))
from summarise import plan
sys.path.insert(0,str(R/'skills/exit-ticket/scripts'))
from classify import summarise
new=('remediation-planner','flashcards-maker','listening-designer','speaking-missions')
passed=0
def check(ok,msg):
    global passed
    if not ok:raise AssertionError(msg)
    passed+=1
    print('PASS:',msg)
def read(p):return (R/p).read_text(encoding='utf-8')
check(len(SKILLS)==12 and len(set(SKILLS))==12 and set(new)<=set(SKILLS),'12 unique skill workflows')
for n in SKILLS:
    p=R/'skills'/n/'SKILL.md';x=p.read_text()
    meta=yaml.safe_load(x.split('---',2)[1])
    check(meta['name']==n and bool(meta['description']),f'{n} frontmatter')
for level in LEVELS:
    s=read(f'starters/{level}.txt')
    check(s==starter(level),f'{level} exact 12-workflow starter')
    check(len(re.findall(r'^===== BEGIN skills/[^/]+/SKILL\.md =====$',s,re.M))==12,f'{level} all 12 skill blocks')
    check('===== BEGIN WORKFLOW.md =====' in s,f'{level} workflow embedded')
    for name in new:check(f'===== BEGIN skills/{name}/SKILL.md =====' in s,f'{level} {name} embedded')
with tempfile.TemporaryDirectory() as tmp:
    for p in ('.claude','.cursor','.agents'):
        dest=Path(tmp)/p
        for _ in range(2):
            shutil.copytree(R/'skills',dest/'skills',dirs_exist_ok=True)
            shutil.copytree(R/'curriculum',dest/'curriculum',dirs_exist_ok=True)
        check(all((dest/'skills'/n/'SKILL.md').exists() for n in SKILLS),f'{p} simulated install 12 workflows')
        for n in new:
            check((dest/'skills'/n/'../../curriculum/GATE.md').resolve().is_file(),f'{p}/{n} gate link')
            check((dest/'skills'/n/'../../curriculum/section-targets.yaml').resolve().is_file(),f'{p}/{n} section index link')
        check(not (dest/'curriculum/curriculum').exists(),f'{p} no nested curriculum')
fixtures=[
    ([[True,True,True]]*20+[[True,False,True]]*6+[[False,False,False]]*4+[[True,None,None]]*5,'five_minute_reteach'),
    ([[True,True,True]]*35+[[False,False,False]]*9,'five_minute_reteach'),
    ([[False,True,True]]*4+[[False,False,False]],'move_on_with_retrieval'),
    ([[False,False,False]]*4,'reteach_differently'),
    ([[True,None,False]]*3,'collect_evidence'),([],'collect_evidence')]
for rows,expected in fixtures:
    x=summarise(rows);a=plan(x['counts'])
    check(a['decision']==x['decision']==expected and a['completed']==x['completed'] and a['achieved_percent']==x['achieved_percent'],f'aggregate agrees with classifier n={len(rows)} {expected}')
    check(sum(a['routine_minutes'])==5 and a['unassessed_follow_up']==x['counts']['unassessed'],'five-minute and missing evidence separate')
for bad in [{'names':['pupil']},{'achieved':1,'partial':False,'needs_support':0,'unassessed':0},{'achieved':-1,'partial':0,'needs_support':0,'unassessed':0}]:
    try:plan(bad)
    except ValueError:passed+=1;print('PASS: reject invalid aggregate')
    else:raise AssertionError('invalid aggregate accepted')
check(len(set(OBJECTS))==4 and set(OBJECTS)=={'book','bag','pen','chair'},'four actual source-listed objects')
for i,(ans,choices) in enumerate(LISTEN,1):
    check(ans in choices and len(choices)==len(set(choices))==3 and set(choices)<=set(OBJECTS),f'listening {i} one valid picture')
check([opts.index(a) for a,opts in LISTEN]==[1,0,2],'listening B/A/C answer positions')
check(set(SPEAK)=={1,2,3,4},'four speaking rounds')
check(all(v['asker']==v['ticker'] and v['holder']==v['speaker'] and v['holder']!=v['asker'] for v in ROLE_LEDGER.values()),'every asker ticks, other partner hides and speaks')
check([ROLE_LEDGER[r]['asker'] for r in range(1,5)]==['A','A','B','B'],'both partners ask two rounds and answer two rounds')
for r,(ans,choices) in SPEAK.items():
    check(ans in choices and set(choices)==set(OBJECTS) and len(choices)==4,f'round {r} one choice from same taught list')
check(SPEAK[3][0]==SPEAK[4][0]=='book','intentional repeated answer defeats one-of-each inference')
check([opts.index(a) for a,opts in SPEAK.values()]==[1,2,1,3],'speaking B/C/B/D answer positions')
with tempfile.TemporaryDirectory() as td:
    for n,build,pages,stored in [
      ('flashcards',flashcards,1,'skills/flashcards-maker/examples/school-objects-flashcards.pdf'),
      ('listening',listening,2,'skills/listening-designer/examples/school-objects-listening.pdf'),
      ('speaking',speaking,2,'skills/speaking-missions/examples/school-objects-speaking.pdf')]:
        outfile=Path(td)/f'{n}.pdf';build(outfile);r=PdfReader(str(outfile));old=PdfReader(str(R/stored))
        check(len(r.pages)==len(old.pages)==pages and all(abs(float(p.mediabox.width)-595.276)<.1 and abs(float(p.mediabox.height)-841.89)<.1 for p in r.pages),f'{n}: exact A4 physical page count')
        texts=[p.extract_text() for p in r.pages]
        check(texts==[p.extract_text() for p in old.pages],f'{n}: regenerated text matches sample')
        pupil=texts[0]
        check(not re.search('[\u0600-\u06ff]',pupil),f'{n}: English-only pupil text')
        if n=='flashcards':check(all(re.search(r'(?m)^'+x+r'$',pupil) for x in OBJECTS),'four typed labels')
        elif n=='listening':
            check("It's a pen." not in pupil and "It's a pen." in texts[1] and 'Key: B (pen)' in texts[1] and 'Key: A (book)' in texts[1] and 'Key: C (chair)' in texts[1],'listening script/key only on page 2')
        else:
            check('PARTNER A' in pupil and 'PARTNER B' in pupil and 'Teacher reveal key' not in pupil,'separate A/B cards and teacher key')
            check('pupil hides a chair picture. Teacher asks and ticks.' in texts[1], 'model asker and holder distinct')
            check(all(k in texts[1] for k in ['A asks B: bag','A asks B: pen','B asks A: book','Choice D.']),'speaking key confirms rounds')
            check(not any(x in pupil.lower() for x in ('bag','book','pen','chair')),'question cards contain pictures not written answer labels')
pkg=read('examples/3ps-school-objects-package.md')
stage=[int(m) for m in re.findall(r'\| (?:Warm-up|Pre|During A|During B|Post|Wrap-up|Reserve) \| (\d+) \|',pkg)]
check(stage==[5,10,15,10,15,2,3] and sum(stage)==60,'integrated 60 minutes exact')
exit_text=pkg.split('## Independent exit checks')[1].split('Teacher-only key:')[0]
check(len(re.findall(r'^\d\.',exit_text,re.M))==3,'integrated three independent exit checks')
check('unassessed' in pkg and 'Do not invent data' in pkg,'missing oral evidence not failure')
print(f'{passed} phase-3 checks passed.')
