"""Teacher Agent Skills v1.2.1 static and install-layout regression checks.

Run: python -m pip install pyyaml
     python tests/check_curriculum.py
These checks do not run a language model or certify generated lesson outputs.
"""
from pathlib import Path
import re
import shutil
import tempfile
import yaml

root = Path(__file__).resolve().parents[1]
skills = ("lesson-plan-dz", "exit-ticket", "correction-codes", "pronunciation-drill",
          "worksheet-maker", "classroom-management", "teacher-content", "exam-maker")
gated = ("lesson-plan-dz", "exit-ticket", "pronunciation-drill", "worksheet-maker", "exam-maker")
def read(path):
    return (root / path).read_text(encoding="utf-8")

passed = 0
def check(condition, name):
    global passed
    if not condition:
        raise AssertionError(name)
    passed += 1
    print("PASS:", name)

for skill in skills:
    body = read(f"skills/{skill}/SKILL.md")
    front = yaml.safe_load(body.split("---", 2)[1])
    check(front["name"] == skill and bool(front["description"]), f"{skill} frontmatter")

d = yaml.safe_load(read("curriculum/curriculum.yaml"))
for level, n in [("3PS", 6), ("4PS", 5), ("5PS", 3)]:
    spec = d["levels"][level]
    seq = spec["sequences"]
    check(len(seq) == n and all(len(s["sections"]) == 2 for s in seq), f"{level} sequence and section count")
    check([name for t in (1,2,3) for name in spec["terms"][t]] == [s["name"] for s in seq], f"{level} term map resolves to exact sequence names")
    check(spec["timing"]["session_minutes"] == (45 if level=="5PS" else 60), f"{level} session duration")

school = next(s for s in d["levels"]["4PS"]["sequences"] if s["name"] == "School")
check(school["sections"][0]["phonics"] == ["/ʊ/", "/uː/"] and school["sections"][0]["guide_page"] == 65, "Facilities phonics")
check(school["sections"][1]["phonics"] == ["/ð/"] and school["sections"][1]["guide_page"] == 66, "Mapping phonics")
check("Gloss any word" not in read("curriculum/README.md"), "common English-only guidance")
x = read("examples/lesson-plan-4ps-school-there-is-are.md")
check(not re.search("[\u0600-\u06ff]", x), "School Mapping example no Arabic")
check("/ð/) | Duration: 60 min" in x and "/ʊ/" not in x.split("Curriculum note:")[0], "Example correct section sound")
stages = list(map(int, re.findall(r"\| (?:Warm-up|Pre|During|Post|Buffer|Wrap-up) \| (\d+)'", x)))
check(len(stages) == 6 and sum(stages)==60, "Example 60-minute timing")
check(len(re.findall(r"^\d\.", x.split("Assessment (exit check):")[1].split("Homework:")[0], re.M))==3 and "Answer key: 1. There is. 2. next to." in x, "Three exit checks and matching key")
check("I can … but I can't" not in read("skills/exit-ticket/SKILL.md"), "Exit Ticket ability starter removed")
w = read("skills/worksheet-maker/SKILL.md")
check("Today I practise: can / can't" not in w and "negative / a question / past tense" not in w, "Worksheet defaults scoped")
check(all(n in read("QA-v1.2.1.md") for n in skills), "Eight manual smoke scenarios")
with tempfile.TemporaryDirectory() as tmp:
    for platform in (".claude", ".cursor", ".agents"):
        dest = Path(tmp) / platform
        for iteration in range(2):
            shutil.copytree(root / "skills", dest / "skills", dirs_exist_ok=True)
            shutil.copytree(root / "curriculum", dest / "curriculum", dirs_exist_ok=True)
        check(all((dest / "skills" / n / "SKILL.md").is_file() for n in skills), f"{platform} eight installed skills")
        check(all((dest / "skills" / n / "../../curriculum/README.md").resolve().is_file() for n in gated), f"{platform} relative curriculum links")
        check(not (dest / "curriculum/curriculum").exists(), f"{platform} update does not nest curriculum")
print(f"{passed} checks passed.")
