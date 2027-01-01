"""Phase 4 pilot fixtures and exhaustive near-threshold regression.
Not a language-model or classroom test."""
from pathlib import Path
from fractions import Fraction
import json,re,sys,yaml,itertools
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'skills/remediation-planner/scripts'))
sys.path.insert(0,str(R/'skills/exit-ticket/scripts'))
from summarise import plan
from classify import summarise,category
from collections import Counter
cases=json.loads((R/'pilot/cases.json').read_text())
checks=0
def check(x,name):
 global checks
 assert x,name
 checks+=1
 print('PASS:',name)
ids=[c['id'] for c in cases]
skills={p.parent.name for p in (R/'skills').glob('*/SKILL.md')}
check(len(ids)==len(set(ids))==16,'16 unique pilot scenarios')
check({c['skill'] for c in cases if c['skill']!='cross-skill'}==skills and len(skills)==12,'All 12 skills covered')
check(sum(len(c['checks']) for c in cases)==61,'61 independent reviewer criteria')
check(sum(len(c['critical']) for c in cases)==53,'53 critical criteria')
for c in cases:
 check(c['prompt'] and c['title'] and c['grade'] in ('3PS','4PS','5PS','All') and all(0<=i<len(c['checks']) for i in c['critical']) and len(set(c['critical']))==len(c['critical']),f"{c['id']} valid schema")
html=(R/'pilot/pilot-dashboard.html').read_text()
data=re.search(r'<script id="data" type="application/json">(.*?)</script>',html,re.S).group(1)
check(json.loads(data)==cases,'Dashboard embeds exact fixtures')
check(not re.search(r'<(?:script|link|img)\b[^>]*(?:src|href)\s*=\s*["\']https?:',html,re.I),'No remote dependencies')
check('fetch(' not in html and 'XMLHttpRequest' not in html and 'sendBeacon' not in html,'No outbound network code')
for lvl in ('3PS','4PS','5PS'):
 s=(R/'starters'/f'{lvl}.txt').read_text()
 check('do not run all twelve' in s and 'do not run all eight' not in s,f'{lvl} selection wording')
 check(s.startswith(f'Teacher Agent Skills v1.4.1 | {lvl}'),f'{lvl} pilot version')
for lvl,rubric in [('3PS','I Listen & Repeat'),('3PS','I Read & Discover'),('4PS','I Read & Discover'),('4PS','I Play Roles'),('5PS','I Read & Understand')]:
 check(rubric in (R/'curriculum'/f'{lvl.lower()}.md').read_text(),f'{lvl} selected rubric {rubric}')
# Enumerate complete class sizes 0..60, each count of achieved, and three
# missing-evidence variants where total <=60. Test independent rational rule.
n=0
for completed in range(61):
 for achieved in range(completed+1):
  for missing in (0,1,5):
   if completed+missing>60:continue
   partial=(completed-achieved)//2
   support=completed-achieved-partial
   rows=[[True,True,True]]*achieved+[[True,False,True]]*partial+[[False,False,True]]*support+[[True,None,False]]*missing
   counts=dict(achieved=achieved,partial=partial,needs_support=support,unassessed=missing)
   a=summarise(rows);b=plan(counts)
   ratio=Fraction(achieved,completed) if completed else None
   expected='collect_evidence' if ratio is None else 'move_on_with_retrieval' if ratio>=Fraction(4,5) else 'five_minute_reteach' if ratio>=Fraction(1,2) else 'reteach_differently'
   assert a['counts']==b['counts']==counts
   assert a['decision']==b['decision']==expected
   assert a['completed']==b['completed']==completed
   assert a['achieved_percent']==b['achieved_percent']==(None if ratio is None else round(float(ratio*100),1))
   assert a['missing_follow_up']==b['unassessed_follow_up']==missing
   n+=1
check(n>=5000,f'{n} class-count threshold/cross-helper fixtures agreed')
# Explicit role- and category-independent truth table.
for obs in itertools.product([False,True,None], repeat=3):
 expected='unassessed' if None in obs else 'achieved' if obs[1] and sum(obs)>=2 else 'needs_support' if not obs[0] and not obs[1] else 'partial'
 assert category(list(obs))==expected
check(True,'27 classification patterns match independent truth table')
check('Inspector-ready' not in (R/'README.md').read_text() and 'half the time' not in (R/'README.md').read_text(),'Unsupported marketing guarantees removed')
print(f'{checks} phase-4 assertions; {n} enumerated aggregate cases and 27 truth-table patterns')
