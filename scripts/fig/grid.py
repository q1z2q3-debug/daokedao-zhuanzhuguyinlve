# -*- coding: utf-8 -*-
"""田字格 300×300。用法 python3 scripts/fig/grid.py [n...]"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
PAPER=(247,244,238); LINE=(190,170,150); ZHE=(153,68,51); INK=(37,33,29)
OUT=os.path.join(HERE,'..','..','docs','assets','tian')
SS=4; S=300*SS

def build(n,ch):
    img=Image.new('RGB',(S,S),PAPER); d=ImageDraw.Draw(img)
    d.rectangle([10*SS,10*SS,S-10*SS,S-10*SS],outline=LINE,width=2)
    d.line([(S/2,10*SS),(S/2,S-10*SS)],fill=ZHE,width=1)
    d.line([(10*SS,S/2),(S-10*SS,S/2)],fill=ZHE,width=1)
    for (x0,y0) in ((10,10),(150,10),(10,150),(150,150)):
        d.line([(x0*SS,(y0+140)*SS),((x0+140)*SS,y0*SS)],fill=(225,215,200),width=1)
    f=ImageFont.truetype(SERIF,150*SS,index=0)
    bb=d.textbbox((0,0),ch,font=f)
    tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.text(((S-tw)/2-bb[0],(S-th)/2-bb[1]),ch,font=f,fill=INK)
    img.resize((300,300),Image.LANCZOS).save(os.path.join(OUT,'%03d.png'%n))
    print('tian',n)

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    data=json.load(open(os.path.join(HERE,'data.json'),encoding='utf-8'))
    ns=[int(x) for x in sys.argv[1:]] or sorted(int(k) for k in data)
    for n in ns: build(n,data[str(n)]['h0'].replace('※',''))
