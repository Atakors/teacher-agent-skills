"""Render the 3PS sample PDFs: flashcards use bundled, visually checked AI-generated JPEG artwork; listening and A/B retain the original line-art fixtures.
No network or generation required to reproduce these examples. Requires reportlab. Inspect rendered pages
and semantic keys before classroom use. These are educational examples, not commercial designs.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT=Path(__file__).resolve().parents[1]
W,H=A4;M=15*mm
OBJECTS=('book','bag','pen','chair')
LISTEN=[('pen',('book','pen','bag')),('book',('book','chair','pen')),('chair',('bag','pen','chair'))]
SPEAK={1:('bag',('book','bag','chair','pen')),2:('pen',('chair','book','pen','bag')),3:('book',('bag','book','pen','chair')),4:('book',('chair','pen','bag','book'))}
ROLE_LEDGER={r:{'asker':'A' if r<=2 else 'B','ticker':'A' if r<=2 else 'B','holder':'B' if r<=2 else 'A','speaker':'B' if r<=2 else 'A'} for r in SPEAK}

def text(c,x,y,s,sz=14,bold=False,center=False):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',sz)
    (c.drawCentredString if center else c.drawString)(x,y,s)
def footer(c,n):
    c.setStrokeColorRGB(.65,.65,.65);c.line(M,M+12,W-M,M+12);c.setStrokeColorRGB(0,0,0)
    text(c,M,M,'aitadz.pro - Teacher Agent Skills',10); c.setFont('Helvetica',10);c.drawRightString(W-M,M,str(n))
def title(c,s,sub):
    text(c,M,H-M,s,24,True)
    text(c,M,H-M-24,sub,13)
def icon(c,name,cx,cy,size):
    """Original recognisable B&W vector object in a 100x100 coordinate system."""
    c.saveState();c.translate(cx-size/2,cy-size/2);c.scale(size/100,size/100)
    c.setStrokeColorRGB(.10,.10,.10);c.setFillColorRGB(1,1,1);c.setLineWidth(3.4);c.setLineCap(1);c.setLineJoin(1)
    if name=='book':
        c.roundRect(15,16,69,67,4,stroke=1,fill=1)
        c.roundRect(20,20,64,63,2,stroke=1,fill=0)
        c.line(30,20,30,82);c.line(37,70,73,70);c.line(37,63,73,63)
        c.line(20,28,83,28);c.line(20,23,83,23)
        p=c.beginPath();p.moveTo(62,20);p.lineTo(62,10);p.lineTo(67,14);p.lineTo(72,10);p.lineTo(72,20);p.close()
        c.drawPath(p,stroke=1,fill=1)
    elif name=='bag':
        c.roundRect(22,16,58,62,17,stroke=1,fill=1)
        c.roundRect(42,77,18,11,5,stroke=1,fill=0)
        c.roundRect(29,19,44,26,7,stroke=1,fill=0)
        c.line(31,38,71,38);c.line(60,38,60,31)
        c.arc(15,17,39,77,90,170);c.arc(65,17,89,77,-80,170)
        c.line(25,57,77,57);c.line(60,57,60,49)
    elif name=='pen':
        c.saveState();c.translate(52,49);c.rotate(-42)
        c.roundRect(-8,-35,16,64,4,stroke=1,fill=1)
        c.roundRect(-10,6,20,26,4,stroke=1,fill=1)
        c.line(10,26,18,26);c.line(18,26,18,10);c.line(18,10,12,10)
        p=c.beginPath();p.moveTo(-8,-35);p.lineTo(0,-47);p.lineTo(8,-35);p.close();c.drawPath(p,stroke=1,fill=1)
        c.line(0,-47,0,-49);c.restoreState()
    elif name=='chair':
        c.roundRect(24,53,49,31,5,stroke=1,fill=1)
        c.line(25,53,25,41);c.line(72,53,72,41)
        p=c.beginPath();p.moveTo(24,42);p.lineTo(74,42);p.lineTo(84,33);p.lineTo(34,33);p.close();c.drawPath(p,stroke=1,fill=1)
        c.line(24,41,20,11);c.line(34,32,34,10);c.line(83,33,85,10);c.line(73,41,70,15)
        c.line(37,22,82,22)
    else:raise ValueError(name)
    c.restoreState()
def cut(c,x1,y1,x2,y2):
    c.saveState();c.setDash(4,4);c.setStrokeColorRGB(.55,.55,.55);c.line(x1,y1,x2,y2);c.restoreState()
def box(c,x,y,w,h):
    c.roundRect(x,y,w,h,5,stroke=1,fill=0)
def finish(c,n):footer(c,n);c.showPage();c.save()
def flashcards(path):
    c=canvas.Canvas(str(path),pagesize=A4);c.setTitle('3PS School Objects - flashcards')
    title(c,'School objects','3PS - four picture-word cards')
    x0=M; ytop=H-M-50; cw=(W-2*M-10)/2; ch=(ytop-M-45)/2
    for i,name in enumerate(OBJECTS):
        x=x0+(i%2)*(cw+10); y=ytop-(i//2+1)*ch-(i//2)*10
        box(c,x,y,cw,ch-8)
        asset=ROOT/"skills/flashcards-maker/examples/art"/(name+".jpg")
        if not asset.is_file():
            raise FileNotFoundError(f"Missing generated artwork {name}; do not substitute vector art")
        size=min(cw*.89,ch*.70)
        c.drawImage(str(asset),x+cw/2-size/2,y+ch*.59-size/2,width=size,height=size,preserveAspectRatio=True,anchor="c")
        text(c,x+cw/2,y+36,name,26,True,True)
    cut(c,W/2,M+40,W/2,ytop)
    cut(c,M,ytop-ch-4,W-M,ytop-ch-4)
    finish(c,1)
def listening(path):
    c=canvas.Canvas(str(path),pagesize=A4);c.setTitle('3PS School Objects - listen and tick')
    title(c,'Listen and tick.','Name: ______________________     Class: ________')
    ytop=H-M-80
    cell=(W-2*M-42)/3
    for i,(_,choices) in enumerate(LISTEN,1):
        y=ytop-i*150
        text(c,M, y+101,str(i)+'.',18,True)
        for j,name in enumerate(choices):
            x=M+30+j*(cell+4)
            box(c,x,y+18,cell-4,102)
            icon(c,name,x+(cell-4)/2,y+72,80)
            c.rect(x+(cell-4)/2-8,y-3,16,16,stroke=1,fill=0)
    footer(c,1);c.showPage()
    title(c,'Teacher script and key','3PS School Objects - practice only')
    y=H-M-70
    text(c,M,y,'Read each item twice. Allow 3-5 seconds to tick.',14)
    y-=37
    for i,(ans,choices) in enumerate(LISTEN,1):
        text(c,M,y,f"{i}. It's a {ans}.",18,True)
        text(c,M+18,y-23,f'Key: {chr(65+choices.index(ans))} ({ans})',14)
        y-=65
    text(c,M,y-8,'No printer? Draw the same rows on the board.',14)
    finish(c,2)
def choice_row(c,r,x,y,w):
    ans,choices=SPEAK[r]
    text(c,x,y+49,f'{r}.',15,True)
    col=(w-28)/4
    for j,name in enumerate(choices):
        xx=x+28+j*col
        icon(c,name,xx+col/2,y+32,50)
        c.rect(xx+col/2-6,y-8,12,12,stroke=1,fill=0)
def secret_row(c,r,x,y,w):
    name=SPEAK[r][0]
    box(c,x,y,w,63);text(c,x+9,y+38,f'{r}.',15,True)
    icon(c,name,x+w/2,y+33,53)
def card(c,who,x,y,w,h):
    box(c,x,y,w,h); text(c,x+12,y+h-25,f'PARTNER {who}',19,True)
    ask=[r for r,v in ROLE_LEDGER.items() if v['asker']==who]; secret=[r for r,v in ROLE_LEDGER.items() if v['holder']==who]
    # Left question choices; right hidden clue pictures. Cards must be cut apart.
    mid=x+w*.63
    c.line(mid,y+12,mid,y+h-36)
    text(c,x+12,y+h-54,'Ask. Listen. Tick.',14,True)
    text(c,mid+9,y+h-54,'Answer. Hide.',14,True)
    text(c,x+12,y+h-76,"What's this?",13)
    leftw=mid-x-18;rightw=x+w-mid-20
    for i,r in enumerate(ask):choice_row(c,r,x+10,y+h-142-i*79,leftw)
    for i,r in enumerate(secret):secret_row(c,r,mid+10,y+h-151-i*79,rightw)
    text(c,x+12,y+17,'Do not show your card.',12)
def speaking(path):
    c=canvas.Canvas(str(path),pagesize=A4);c.setTitle('3PS School Objects - partner cards')
    title(c,'Secret pictures','Cut two cards. Give one to each partner.')
    h=(H-2*M-86)/2; y1=H-M-57-h; y2=y1-h-14
    card(c,'A',M,y1,W-2*M,h)
    cut(c,M,y1-7,W-M,y1-7)
    card(c,'B',M,y2,W-2*M,h)
    footer(c,1);c.showPage()
    title(c,'Teacher reveal key','Use only after both partners ask and answer.')
    y=H-M-62
    text(c,M,y,"Model: pupil hides a chair picture. Teacher asks and ticks.",14);y-=24
    text(c,M,y,"Pupil: It's a chair. Reveal after the model.",14);y-=36
    for r,(ans,choices) in SPEAK.items():
        asker=f"{ROLE_LEDGER[r]['asker']} asks {ROLE_LEDGER[r]['holder']}"
        text(c,M,y,f'{r}. {asker}: {ans}',16,True)
        text(c,M+15,y-22,f'Choice {chr(65+choices.index(ans))}.',14);y-=55
    text(c,M,y,'Rounds 3 and 4 intentionally repeat the book.',14);y-=22
    text(c,M,y,'Two asks and two answers per pupil. Verify before reveal.',13)
    finish(c,2)

def main():
    flashcards(ROOT/'skills/flashcards-maker/examples/school-objects-flashcards.pdf')
    listening(ROOT/'skills/listening-designer/examples/school-objects-listening.pdf')
    speaking(ROOT/'skills/speaking-missions/examples/school-objects-speaking.pdf')
if __name__=='__main__':main()
