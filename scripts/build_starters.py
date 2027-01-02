"""Build deterministic, grade-specific single-file ChatGPT context packs.
Run python scripts/build_starters.py; --check verifies checked-in artifacts.
Requires PyYAML (same dependency as curriculum QA).
"""
import argparse
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[1]
VERSION='1.4.3'
SKILLS=('lesson-plan-dz','exit-ticket','worksheet-maker','pronunciation-drill',
        'correction-codes','classroom-management','teacher-content','exam-maker',
        'remediation-planner','flashcards-maker','listening-designer','speaking-missions')
LEVELS=('3PS','4PS','5PS')
PROMPTS={
    '3PS':'3PS Term 1, Family & Friends, Family: create three exit checks on taught family words, with an answer key.',
    '4PS':'4PS Term 1, School, Mapping: create a 60-minute board-and-notebook lesson on the confirmed chunks next to and opposite only, with differentiation, voiced /ð/, three exit checks and an answer key.',
    '5PS':'5PS Term 2, Hometown Amenities and Directions: create a 45-minute Directions and Signs lesson on the taught directions, with a board map and three exit checks.',
}
def read(path):
    return (ROOT/path).read_text(encoding='utf-8').strip()

def block(name,body):
    return f'\n===== BEGIN {name} =====\n{body}\n===== END {name} =====\n'

def starter(level):
    data=yaml.safe_load(read('curriculum/curriculum.yaml'))
    grade=data['levels'][level]
    levelset=dict(meta=data['meta'],levels={level:grade})
    prior='\n'.join(f'{p} prior scope (only recycle if taught): '+ '; '.join(data['levels'][p]['grammar_scope']) for p in LEVELS[:LEVELS.index(level)])
    plan=f"""Teacher Agent Skills v{VERSION} | {level} | aitadz.pro
One-file ordinary ChatGPT starter (manual context, not native installation).

TEACHER: Attach this TXT once or paste its text. Start a normal request below:
{PROMPTS[level]}
Use a different starter when changing grades. An AI response is a draft, not an official document. Do not include pupil identifiers.

INSTRUCTIONS FOR THE AI:
This file contains the grade-specific curriculum, the shared curriculum gate and the twelve skill workflows. Use the selected workflow for the teacher's actual request; do not run all twelve unless asked. The shared gate and confirmed section take precedence over generic examples. Relative file references in the embedded instructions refer to the corresponding labelled content below; use the embedded grade file and grade-specific YAML rather than assuming access to a filesystem or the internet. If a needed source, target or another grade is missing, ask or offer a labelled in-scope alternative. Do not claim native installation, a real PDF or generated picture without tools and verified output. PDF binaries referenced below are in the extracted full pack; a pasted TXT alone does not attach those assets. Primary pupil-facing work is English-only; teacher content and management can use teacher-requested language. Primary assessments do not use BEM scoring. If only using one excerpt, include the shared gate and relevant grade section.
"""
    if prior:plan+='\n'+prior+'\n'
    plan+=block('curriculum/GATE.md',read('curriculum/GATE.md'))
    plan+=block('WORKFLOW.md',read('WORKFLOW.md'))
    targets=yaml.safe_load(read('curriculum/section-targets.yaml'))
    plan+=block('curriculum/section-targets.yaml (grade subset)',yaml.safe_dump({level:targets[level]},sort_keys=False,allow_unicode=True).strip())
    plan+=block(f'curriculum/{level.lower()}.md',read(f'curriculum/{level.lower()}.md'))
    plan+=block('curriculum/curriculum.yaml (grade subset)',yaml.safe_dump(levelset,sort_keys=False,allow_unicode=True).strip())
    for name in SKILLS:
        path=f'skills/{name}/SKILL.md'
        plan+=block(path,read(path))
    plan+=block('skills/lesson-plan-dz/assets/lesson-plan-template.md',read('skills/lesson-plan-dz/assets/lesson-plan-template.md'))
    if level=='3PS':
        plan+=block('examples/3ps-school-objects-package.md',read('examples/3ps-school-objects-package.md'))
    if level=='4PS':
        plan+=block('skills/worksheet-maker/examples/4ps-mapping.json',read('skills/worksheet-maker/examples/4ps-mapping.json'))
    return plan

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    dest=ROOT/'starters'
    dest.mkdir(exist_ok=True)
    for level in LEVELS:
        path=dest/f'{level}.txt'
        data=starter(level)
        if args.check:
            assert path.read_text(encoding='utf-8')==data,f'Stale {path.name}'
        else:
            path.write_text(data,encoding='utf-8')
        print(f'{level}: {len(data.encode())} bytes')
if __name__=='__main__': main()
