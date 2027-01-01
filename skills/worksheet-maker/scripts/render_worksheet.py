"""Render an independently teacher-checked worksheet specification into A4 PDF.
Usage: python render_worksheet.py input.json output.pdf
Dependency: reportlab. No external network, fonts, files, or services.
Only supports explicit choice, match, write and the optional 2-row label map.
Rejects malformed data/overflow; does not certify curriculum or semantic answers.
"""
import argparse
import json
import random
import re
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

W,H=A4
M=16*mm
WIDE=W-2*M
def txt(c,x,y,value,sz=14,bold=False):
    name='Helvetica-Bold' if bold else 'Helvetica'
    c.setFont(name,sz)
    c.drawString(x,y,value)
def wrap(value, max_width, size=14, font='Helvetica'):
    lines=[]
    for par in value.splitlines() or ['']:
        line=''
        for word in par.split():
            if stringWidth(word,font,size)>max_width:raise ValueError('Word too wide: '+word)
            new=(line+' '+word).strip()
            if line and stringWidth(new,font,size)>max_width:
                lines.append(line); line=word
            else:line=new
        lines.append(line)
    return lines
def para(c,x,y,s,width=WIDE,sz=14,bold=False):
    lines=wrap(s,width,sz,'Helvetica-Bold' if bold else 'Helvetica')
    for l in lines:
        if y<M+24:raise ValueError('Page overflow. Shorten task content; do not shrink fonts.')
        txt(c,x,y,l,sz,bold); y-=sz+5
    return y
def validate(spec):
    def check_string(x):
        if not isinstance(x,str) or not x.strip():raise ValueError('Expected nonempty string')
        if re.search(r'[\u0600-\u06ff]',x):raise ValueError('Arabic text in English-only template')
        # Keep core fonts readable. Use ASCII/Latin-1, common punctuation only.
        for ch in x:
            if ord(ch)>255 and ch not in '“”‘’…–—→':raise ValueError(f'Unsupported character: {ch}')
    if not isinstance(spec,dict) or not 1<=len(spec.get('tasks',[]))<=5:raise ValueError('1 to 5 tasks required')
    for k in ('title','scope','teacher_note'):check_string(spec[k])
    if 'diagram' in spec:
        d=spec['diagram']
        if not 2<=len(d['top'])==len(d['bottom'])<=4:raise ValueError('Map requires equal rows of 2–4')
        labels=d['top']+d['bottom']
        for x in labels:check_string(x)
        if len(set(labels))!=len(labels):raise ValueError('Map labels must be distinct')
    for t in spec['tasks']:
        for k in ('label','instruction'):check_string(t[k])
        if len(t['instruction'].split())>8:raise ValueError('Primary instruction exceeds 8 words')
        kind=t['type']
        if kind in ('choice','write'):
            for k in ('prompt','answer'):check_string(t[k])
        if kind=='choice':
            opts=t['options']
            if not 2<=len(opts)<=4 or len(set(opts))!=len(opts) or t['answer'] not in opts:raise ValueError('Choice options/answer invalid')
            for x in opts:check_string(x)
        elif kind=='match':
            pairs=t['pairs']
            if not 2<=len(pairs)<=5 or any(len(p)!=2 for p in pairs):raise ValueError('2–5 match pairs')
            if len(set(a for a,b in pairs))!=len(pairs) or len(set(b for a,b in pairs))!=len(pairs):raise ValueError('Matching must be one-to-one')
            for p in pairs:
                for x in p:check_string(x)
        elif kind!='write':raise ValueError('Unsupported task type')
def shuffled_match(pairs,seed):
    right=[b for _,b in pairs]
    # Deterministically rotate by a nonzero offset, guaranteeing no straight-across answer.
    shift=random.Random(seed).randrange(1,len(right))
    return right[shift:]+right[:shift]
def footer(c,n):
    c.setStrokeColorRGB(.63,.63,.63);c.line(M,M+14,W-M,M+14)
    txt(c,M,M,'aitadz.pro · Teacher Agent Skills',10)
    c.setFont('Helvetica',10);c.drawRightString(W-M,M,str(n))
def render(spec,path):
    validate(spec)
    c=canvas.Canvas(str(path),pagesize=A4)
    c.setTitle(spec['title']+' - worksheet')
    c.setAuthor('aitadz')
    y=H-M
    y=para(c,M,y,spec['title'],WIDE,24,True)
    y=para(c,M,y-4,spec['scope'],WIDE,12)
    y=para(c,M,y-7,'Name: _______________________    Class: __________',WIDE,14)
    if 'diagram' in spec:
        y-=9
        d=spec['diagram'];cols=len(d['top']);cw=(WIDE-8*(cols-1))/cols
        h=36
        for j,row in enumerate((d['top'],d['bottom'])):
            bottom=y-h-j*70
            for i,label in enumerate(row):
                x=M+i*(cw+8)
                if stringWidth(label,'Helvetica-Bold',14)>cw-10:raise ValueError('Map label too wide')
                c.setStrokeColorRGB(.20,.20,.20);c.roundRect(x,bottom,cw,h,5)
                c.setFont('Helvetica-Bold',14);c.drawCentredString(x+cw/2,bottom+12,label)
        c.setFont('Helvetica',12);c.drawCentredString(W/2,y-56,'CORRIDOR')
        y-=124
    answers=[]
    for i,t in enumerate(spec['tasks'],1):
        y-=9
        y=para(c,M,y,str(i)+'. '+t['instruction'],WIDE,15,True)
        kind=t['type']
        if kind=='choice':
            y=para(c,M,y-2,t['prompt'])
            for opt in t['options']:
                if y<M+36:raise ValueError('Page overflow')
                c.rect(M+4,y-3,13,13,stroke=1,fill=0)
                y=para(c,M+27,y,opt,WIDE-27)
            answers.append(f'{i}. {t["answer"]}')
        elif kind=='match':
            pairs=t['pairs']; right=shuffled_match(pairs,i)
            lwidth=WIDE*.38; rx=M+WIDE*.53; rwidth=W-M-rx
            matched=[]
            for k,(left,correct) in enumerate(pairs):
                lefts=wrap(left,lwidth-15); rights=wrap(right[k],rwidth-28)
                rowheight=max(len(lefts),len(rights))*19+9
                if y-rowheight<M+36:raise ValueError('Page overflow')
                para(c,M+4,y,left,lwidth-15)
                c.circle(M+lwidth,y+4,2.7,stroke=1,fill=1)
                c.circle(rx-12,y+4,2.7,stroke=1,fill=1)
                para(c,rx,y,chr(65+k)+'. '+right[k],rwidth)
                y-=rowheight
                matched.append(f'{left} to {chr(65+right.index(correct))} ({correct})')
            answers.append(f'{i}. Match: '+ '; '.join(matched))
        else:
            y=para(c,M,y-2,t['prompt'])
            if y<M+75:raise ValueError('Page overflow')
            for _ in range(2):
                c.line(M,y-8,W-M,y-8);y-=30
            answers.append(f'{i}. {t["answer"]}')
    footer(c,1);c.showPage()
    y=H-M;y=para(c,M,y,'Teacher answer key',WIDE,24,True)
    y=para(c,M,y,spec['title'],WIDE,14)
    for ans in answers:y=para(c,M,y-8,ans.replace('→','to'))
    y=para(c,M,y-20,'Teacher note',WIDE,16,True)
    y=para(c,M,y,spec['teacher_note'],WIDE,13)
    footer(c,2);c.showPage();c.save()
def main():
    p=argparse.ArgumentParser();p.add_argument('spec',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    spec=json.loads(a.spec.read_text(encoding='utf-8'))
    # Use temporary output so a validation failure cannot replace a valid file.
    tmp=a.output.with_suffix('.tmp.pdf')
    try:
        render(spec,tmp);tmp.replace(a.output)
    finally:
        if tmp.exists():tmp.unlink()
if __name__=='__main__':main()
