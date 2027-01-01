"""Classify anonymous exit-ticket observations, not identities or marks.
Input: JSON array of 3-element arrays, true/false/null = correct/wrong/unobserved.
Output: aggregate category counts and an optional next-lesson decision.
No pupil names, input storage, network or scoring of ambiguous answers.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

def category(row):
    if not isinstance(row,list) or len(row)!=3 or any(v is not None and type(v) is not bool for v in row):
        raise ValueError('Each anonymous observation must be exactly three true/false/null values.')
    if None in row:return 'unassessed'
    q1,q2,q3=row
    if q2 and sum(row)>=2:return 'achieved'
    if not q1 and not q2:return 'needs_support'
    return 'partial'

def summarise(rows):
    if not isinstance(rows,list):raise ValueError('Expected an array of anonymous observations.')
    count=Counter(category(row) for row in rows)
    counts={k:count[k] for k in ('achieved','partial','needs_support','unassessed')}
    completed=len(rows)-counts['unassessed']
    pct=round(100*counts['achieved']/completed,1) if completed else None
    if completed==0: decision='collect_evidence'
    elif 100*counts['achieved']>=80*completed:decision='move_on_with_retrieval'
    elif 100*counts['achieved']>=50*completed:decision='five_minute_reteach'
    else:decision='reteach_differently'
    return {'counts':counts,'total':len(rows),'completed':completed,'achieved_percent':pct,'decision':decision,
            'missing_follow_up':counts['unassessed']}

def main():
    p=argparse.ArgumentParser();p.add_argument('anonymous_json',type=Path);a=p.parse_args()
    print(json.dumps(summarise(json.loads(a.anonymous_json.read_text())),indent=2))
if __name__=='__main__':main()
