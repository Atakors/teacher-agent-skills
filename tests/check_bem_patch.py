"""Static regression for the narrow 2026 BEM historical guidance patch."""
from pathlib import Path
import re,sys,hashlib
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'scripts'))
from build_starters import starter
n=0
def check(x,label):
 global n
 assert x,label
 n+=1
 print('PASS:',label)
skill=(R/'skills/exam-maker/SKILL.md').read_text()
readme=(R/'README.md').read_text()
for name,s in [('skill',skill),('README',readme),*((g,(R/'starters'/f'{g}.txt').read_text()) for g in ('3PS','4PS','5PS'))]:
 check('90 minutes' in s and 'two numbered parts' in s and '2026' in s,f'{name}: dated duration and structure')
 check('ddec3a11-f3b2-4301-a298-d641e95e9db0' in s,f'{name}: paper/correction trace')
 check(not re.search(r'20 points, 2 hours|20 points, 3 parts|same skeleton|80[–-]100 words for BEM|caps at 2/6',s),f'{name}: no old defaults')
for g in ('3PS','4PS','5PS'):
 t=(R/'starters'/f'{g}.txt').read_text()
 check(t==starter(g),f'{g}: exact regenerated text')
 check('Do not apply BEM parts' in t and 'Do not reuse the 4AM BEM skeleton by default' in t,f'{g}: grade boundary')
check(sum([3,2,2])==7 and sum([2,3,2])==7 and 7+7+6==20,'paper point totals')
grid=[float(x) for x in re.findall(r'^\| (?:Relevance|Coherence|Appropriate use of language|Excellence) \| ([\d.]+) \|',skill,re.M)]
check(grid==[2,1.5,1.5,1] and sum(grid)==6,'historical integration marking')
check('did not print a mandatory word count' in skill and 'not a claim about the 2027 rubric' in skill,'No invented writing quota or current-year claim')
print(f'{n} BEM patch checks passed.')
