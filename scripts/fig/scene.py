# -*- coding: utf-8 -*-
"""图一：纸本 1328×699，Pillow 分层手绘。用法 python3 scripts/fig/scene.py [n...]"""
import os, sys, json, random
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
KAI='/usr/share/fonts/truetype/arphic/ukai.ttc'
W,H,SS=1328,699,2
PAPER=(245,238,222); INK=(52,48,44); FADE=(118,112,102); ZHE=(164,92,48); WHITE=(250,247,240)
OUT=os.path.join(HERE,'..','..','docs','assets','fig1')

def canvas():
    img=Image.new('RGB',(W*SS,H*SS),PAPER); d=ImageDraw.Draw(img)
    rnd=random.Random(20261214)
    for _ in range(11000):
        x,y=rnd.randrange(img.width),rnd.randrange(img.height)
        c=rnd.randrange(16); d.point((x,y),fill=(236-c,229-c,212-c))
    for _ in range(220):
        x,y=rnd.randrange(img.width),rnd.randrange(img.height)
        r=rnd.randrange(70,220)
        d.ellipse([x-r,y-r,x+r,y+r],outline=(238,231,214))
    return img,d

def F(sz,bold=False,kai=False):
    return ImageFont.truetype(KAI if kai else (BOLD if bold else SERIF), sz*SS, index=0)

def txt(d,x,y,s,sz,col=INK,bold=False,kai=False,anchor='la'):
    f=F(sz,bold,kai); bb=d.textbbox((0,0),s,font=f)
    if anchor=='center': x=x-(bb[0]+bb[2])/2
    elif anchor=='right': x=x-bb[2]
    d.text((x*SS,y*SS-bb[1]),s,font=f,fill=col)

def build(n,d0):
    img,d=canvas()
    # 双细框
    for (inset,wd,cl) in ((34,3,INK),(46,1,FADE)):
        d.rectangle([inset*SS,inset*SS,(W-inset)*SS,(H-inset)*SS],outline=cl,width=wd)
    # 竖线分栏
    d.line([(470*SS,80*SS),(470*SS,(H-90)*SS)],fill=FADE,width=1)
    # 大字（先着色再按墨迹定心贴上）
    ch=d0['h0']; sz=170 if len(ch)==1 else 110
    lay=Image.new('RGBA',(300*SS,300*SS),(0,0,0,0)); dl=ImageDraw.Draw(lay)
    f=F(sz,bold=True)
    dl.text((80*SS,60*SS),ch,font=f,fill=INK)
    bb=lay.getbbox()
    gl=lay.crop(bb)
    cx,cy=255,352
    img.paste(gl,(int(cx*SS-gl.width/2),int(cy*SS-gl.height/2)),gl)
    d.ellipse([(cx-112)*SS,(cy-46)*SS,(cx+112)*SS,(cy+150)*SS],outline=ZHE,width=2)
    # 右栏文字
    x0=520; y=130
    txt(d,x0,y,'卷次　'+d0['vol'].replace('　','／'),20,FADE); y+=46
    txt(d,x0,y,d0['sub'],22,INK); y+=54
    if d0.get('count'):
        txt(d,x0,y,d0.get('clab','字數')+'　%d'%d0['count'],22,INK); y+=54
    if d0.get('head'):
        txt(d,x0,y,d0.get('lab','首字')+'　'+d0['head'],22,INK); y+=54
    if d0.get('keep'):
        txt(d,x0,y,'所合　'+d0['keep'],20,FADE); y+=64
    txt(d,x0,(H-120),'潤澤説　道可道之轉注古音略　第%03d課'%n,16,FADE)
    # 朱印
    sx,sy,ss=1140,560,92
    d.rectangle([sx*SS,sy*SS,(sx+ss)*SS,(sy+ss)*SS],fill=ZHE)
    for i,c in enumerate('潤澤'):
        txt(d,sx+14,sy+12+i*40,c,26,WHITE,kai=True)
    img.resize((W,H),Image.LANCZOS).save(os.path.join(OUT,'%03da-tu1.jpg'%n),quality=90)
    print('fig1',n)

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    data=json.load(open(os.path.join(HERE,'data.json'),encoding='utf-8'))
    ns=[int(x) for x in sys.argv[1:]] or sorted(int(k) for k in data)
    for n in ns: build(n,data[str(n)])
