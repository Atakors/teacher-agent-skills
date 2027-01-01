"""Read anonymous aggregate counts and return a transparent decision.
No names, network, storage or personal data; counts and suggestions only.
Usage: python summarise.py counts.json
Expected keys: achieved, partial, needs_support, unassessed (nonnegative integers).
"""
import argparse,json
from pathlib import Path
KEYS=('achieved','partial','needs_support','unassessed')
def plan(counts):
    if not isinstance(counts,dict) or set(counts)!=set(KEYS) or any(type(counts[k]) is not int or counts[k]<0 for k in KEYS):
        raise ValueError('Provide exactly four nonnegative integer counts; no identifying information.')
    completed=sum(counts[k] for k in KEYS[:3])
    a=counts['achieved']
    if completed==0: decision='collect_evidence'
    elif 100*a>=80*completed:decision='move_on_with_retrieval'
    elif 100*a>=50*completed:decision='five_minute_reteach'
    else:decision='reteach_differently'
    return {'counts':dict(counts),'total':sum(counts.values()),'completed':completed,
            'achieved_percent':round(100*a/completed,1) if completed else None,
            'decision':decision,'unassessed_follow_up':counts['unassessed'],
            'routine_minutes':[1,2,1,1],
            'note':'Teacher selects the observed taught gap and rechecks; counts alone do not diagnose pupils.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('counts',type=Path);a=p.parse_args()
    print(json.dumps(plan(json.loads(a.counts.read_text())),indent=2))
if __name__=='__main__':main()
