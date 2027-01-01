"""Produce self-contained pilot dashboard from checked fixtures."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
p=root/'pilot'
data=json.loads((p/'cases.json').read_text())
html=(p/'dashboard-template.html').read_text().replace('__CASES__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
(p/'pilot-dashboard.html').write_text(html,encoding='utf-8')
