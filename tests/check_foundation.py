"""v1.2.2 deterministic QA. This script validates data, packaging, and fixed invariants;
it does not run an AI model, certify a lesson or test a native agent UI."""
from pathlib import Path
import re
import sys
import tempfile
import shutil
import yaml

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from build_starters import starter, LEVELS, SKILLS, VERSION
passed=0
def read(p): return (ROOT/p).read_text(encoding='utf-8')
def check(ok,label):
    global passed
    if not ok: raise AssertionError(label)
    passed+=1
    print('PASS:',label)
data=yaml.safe_load(read('curriculum/curriculum.yaml'))
# Matrix validates all 29 data records, not section-specific material accuracy.
keys=[]
for level in LEVELS:
    d=data['levels'][level]
    entries=[]
    if 'pre_sequence' in d:
        pre=d['pre_sequence']; entries.append((level,0,0,pre['name'],pre['themes']))
    for i,seq in enumerate(d['sequences'],1):
        for j,sec in enumerate(seq['sections'],1):
            entries.append((level,i,j,sec['name'],sec['objectives']))
    check(len(entries)=={'3PS':13,'4PS':10,'5PS':6}[level],f'{level} section count including introduction')
    for l,i,j,n,obj in entries:
        check(bool(n.strip()) and bool(obj),f'{l} S{i}.{j} {n}: objective record')
        keys.append((l,i,j))
    text=read(f'starters/{level}.txt')
    check(text==starter(level),f'{level} starter reproducible')
    check(text.startswith(f'Teacher Agent Skills v{VERSION} | {level}'),f'{level} version and grade')
    check(len(re.findall(r'^===== BEGIN skills/[^/]+/SKILL\.md =====$',text,re.M))==len(SKILLS),f'{level} complete skill blocks')
    check(text.count('===== BEGIN curriculum/GATE.md =====')==1,f'{level} shared gate embedded')
    check(text.count('===== BEGIN curriculum/curriculum.yaml (grade subset) =====')==1,f'{level} grade data bundled')
    s=text.split('===== BEGIN curriculum/curriculum.yaml (grade subset) =====\n',1)[1].split('\n===== END curriculum/curriculum.yaml (grade subset) =====',1)[0]
    check(set(yaml.safe_load(s)['levels'])=={level},f'{level} starter data isolated to correct grade')
check(len(keys)==len(set(keys))==29,'29 distinct section records')
gate=read('curriculum/GATE.md')
check('year-level inventory is a ceiling' in gate,'unknown section target must be verified')
check('Missing/unassessed evidence is not failure' in gate,'unassessed excluded from failure')
check('No can/can\'t in 3PS/4PS' in gate,'primary modal boundary')
p=read('skills/pronunciation-drill/SKILL.md')
check('no th in Arabic' not in p and 'If no error has been observed' in p,'observed pronunciation only')
sec_times=[int(m) for m in re.findall(r'\*\*[^*]+ \((\d+)s\):\*\*',p.split('## The 3-minute drill routine')[1].split('## Minimal-pair')[0])]
check(len(sec_times)==6 and sum(sec_times)==180,'exact three-minute skill routine')
example=read('examples/pronunciation-comfortable.md')
check(sum(int(n) for n in re.findall(r'^\| (\d+) s \|',example,re.M))==180 and '/ð/' in example and 'p. 66' in example,'curriculum example correct duration and target')
check(not re.search('[\u0600-\u06ff]',example),'pronunciation example English only')
cor=read('skills/correction-codes/SKILL.md')
note=cor.split('## Worked primary example')[1].split('## When NOT')[0]
check('this is my modher.' in note and 'Code count: 2' in note and 'Yesterday I' not in note,'primary correction fixture exact count')
ex=read('skills/exam-maker/SKILL.md')
check('Do not apply BEM parts' in ex and 'BEM-style practice (Algerian middle school, 4AM only)' in ex,'primary/BEM explicit split')
lp=read('skills/lesson-plan-dz/SKILL.md')
check('During 25 (rounds 15 + 10)' in lp and 'Post 15' in lp and 'reserve 3 = 60' in lp,'60-minute defaults')
check('During 20, Post 10, Wrap-up 2' in lp and 'reserve 3 = 45' in lp,'45-minute defaults')
x=read('examples/lesson-plan-4ps-school-there-is-are.md')
times=[(m[0],int(m[1])) for m in re.findall(r'^\| (Warm-up|Pre|During|Post|Wrap-up|Buffer) \| (\d+)\'',x,re.M)]
check(times==[('Warm-up',5),('Pre',10),('During',25),('Post',15),('Wrap-up',2),('Buffer',3)],'worked 60-minute order')
check(sum(t for _,t in times)==60,'worked 60-minute total')
with tempfile.TemporaryDirectory() as tmp:
    for platform in ('.claude','.cursor','.agents'):
        dest=Path(tmp)/platform
        for _ in range(2):
            shutil.copytree(ROOT/'skills',dest/'skills',dirs_exist_ok=True)
            shutil.copytree(ROOT/'curriculum',dest/'curriculum',dirs_exist_ok=True)
        for name in ('lesson-plan-dz','exit-ticket','worksheet-maker','pronunciation-drill','exam-maker','correction-codes'):
            target=dest/'skills'/name/'../../curriculum/GATE.md'
            check(target.resolve().is_file(),f'{platform}/{name} curriculum gate resolves')
        check(not (dest/'curriculum/curriculum').exists(),f'{platform} no nested curriculum')
print(f'{passed} foundation checks passed.')
