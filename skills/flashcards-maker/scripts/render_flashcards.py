"""Assemble approved raster illustration files into a teacher-selected A4 deck.
Requires reportlab; no image generation or network occurs in this layout step.
Use the available native image tool first and inspect every source image.
"""
import argparse
import json
import math
from pathlib import Path
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

GRIDS={1:(1,1),2:(1,2),3:(1,3),4:(2,2),5:(2,3),6:(2,3),7:(3,3),8:(2,4),9:(3,3)}
MODES={'picture-word','picture-only','word-only'}

def grid(count,orientation):
    if type(count) is not int or count not in GRIDS: raise ValueError('Choose a whole number from 1 to 9 cards per A4 page.')
    if orientation not in ('portrait','landscape'): raise ValueError('Orientation: portrait or landscape')
    cols,rows=GRIDS[count]
    return (rows,cols) if orientation=='landscape' else (cols,rows)

def label_lines(label,maxwidth,base):
    # Prefer a large one-line label, then wrap into at most two readable lines.
    for size in range(base,15,-1):
        if stringWidth(label,'Helvetica-Bold',size)<=maxwidth:return size,[label]
        words=label.split()
        for split in range(1,len(words)):
            a,b=' '.join(words[:split]),' '.join(words[split:])
            if max(stringWidth(a,'Helvetica-Bold',size),stringWidth(b,'Helvetica-Bold',size))<=maxwidth:
                return size,[a,b]
    raise ValueError(f'Label {label!r} is too long for this density. Choose fewer cards per A4 page.')

def plan(cards,count,mode='picture-word',orientation='portrait',base_dir=Path('.')):
    cols,rows=grid(count,orientation)
    if mode not in MODES:raise ValueError('Choose picture-word, picture-only, or word-only')
    if not isinstance(cards,list) or not cards:raise ValueError('Supply a nonempty confirmed wordlist.')
    W,H=A4 if orientation=='portrait' else landscape(A4)
    M=12*mm; gap=4*mm; top=H-M-29;bottom=M+18
    cw=(W-2*M-(cols-1)*gap)/cols;ch=(top-bottom-(rows-1)*gap)/rows
    font=max(18,min(40,int(min(cw,ch)*.18)))
    out=[]
    for i,card in enumerate(cards):
        label=card.get('label') if isinstance(card,dict) else None
        if not isinstance(label,str) or not label.strip(): raise ValueError(f'Card {i+1} needs a label for asset mapping.')
        label=label.strip()
        if any('\u0600'<=c<='\u06ff' for c in label):raise ValueError('English-only pupil labels required.')
        lines=label_lines(label,cw-16,font) if mode!='picture-only' else (0,[])
        image=None
        if mode!='word-only':
            name=card.get('image')
            if not isinstance(name,str) or not name:raise ValueError(f'Missing approved image for {label}; do not substitute SVG.')
            path=Path(base_dir)/name
            if path.suffix.lower() not in {'.png','.jpg','.jpeg'} or not path.is_file():raise ValueError(f'Expected local PNG/JPEG artwork for {label}; do not substitute SVG.')
            image=ImageReader(str(path));iw,ih=image.getSize()
            if iw<1 or ih<1:raise ValueError(f'Invalid artwork for {label}')
        j=i%count; x=M+(j%cols)*(cw+gap); y=top-(j//cols+1)*ch-(j//cols)*gap
        out.append(dict(label=label,lines=lines,image=image,page=i//count+1,rect=(x,y,cw,ch)))
    return W,H,out

def render(cards,count,output,title='Flashcards',mode='picture-word',orientation='portrait',base_dir=Path('.')):
    W,H,items=plan(cards,count,mode,orientation,base_dir)
    if not isinstance(title,str) or not title.strip() or any('\u0600'<=c<='\u06ff' for c in title):raise ValueError('Use an English title.')
    # Validate layout before opening output; no partial output on invalid input.
    M=12*mm; total=math.ceil(len(items)/count)
    if stringWidth(title,'Helvetica-Bold',17)>W-2*M:raise ValueError('Use a shorter title.')
    c=canvas.Canvas(str(output),pagesize=(W,H));c.setTitle(title)
    for page in range(1,total+1):
        c.setFont('Helvetica-Bold',17);c.drawString(M,H-M-15,title)
        for item in items[(page-1)*count:page*count]:
            x,y,cw,ch=item['rect'];c.setLineWidth(.65);c.rect(x,y,cw,ch,stroke=1,fill=0)
            size,lines=item['lines']; leading=size*1.13
            reserved=(len(lines)*leading+13) if mode=='picture-word' else 0
            if item['image'] is not None:
                iw,ih=item['image'].getSize();avail_w=cw-14;avail_h=ch-reserved-14
                scale=min(avail_w/iw,avail_h/ih);dw,dh=iw*scale,ih*scale
                c.drawImage(item['image'],x+(cw-dw)/2,y+reserved+(ch-reserved-dh)/2,width=dw,height=dh,mask='auto')
            if lines:
                c.setFont('Helvetica-Bold',size)
                baseline=y+10+(len(lines)-1)*leading if mode=='picture-word' else y+ch/2+(len(lines)-1)*leading/2-size*.32
                for j,line in enumerate(lines):c.drawCentredString(x+cw/2,baseline-j*leading,line)
        c.setFont('Helvetica',9);c.drawString(M,M,'aitadz.pro | Teacher Agent Skills');c.drawRightString(W-M,M,str(page));c.showPage()
    c.save()
    return total

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('manifest',type=Path);ap.add_argument('output',type=Path);ap.add_argument('--cards-per-page',type=int,required=True);ap.add_argument('--orientation',choices=['portrait','landscape'],default='portrait');ap.add_argument('--mode',choices=sorted(MODES),default='picture-word');a=ap.parse_args()
    data=json.loads(a.manifest.read_text());print(f"Rendered {render(data['cards'],a.cards_per_page,a.output,data.get('title','Flashcards'),a.mode,a.orientation,a.manifest.parent)} A4 page(s).")
if __name__=='__main__':main()
