# -*- coding: utf-8 -*-
"""图二：义理 SVG 760×400。用法 python3 scripts/fig/fig2.py [n...]"""
import os, sys, json, math
HERE=os.path.dirname(os.path.abspath(__file__))
PAPER='#F7F4EE'; INK='#25211D'; FADE='#7C6D5C'; ZHE='#994433'; LINE='#D9CFBF'
OUT=os.path.join(HERE,'..','..','docs','assets','fig2')
FONT='RunzeSerif,Noto Serif SC,Songti SC,serif'

def T(x,y,s,size=15,col=INK,anchor='middle',bold=False):
    w=' font-weight="700"' if bold else ''
    return '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,FONT,size,col,anchor,w,s)
def C(cx,cy,r,col=INK,sw=1,fill='none'):
    return '<circle cx="%s" cy="%s" r="%s" stroke="%s" stroke-width="%s" fill="%s"/>'%(cx,cy,r,col,sw,fill)

def wrap(s,w=22):
    import re
    out=[]; line=''
    for tok in re.findall(r'\d+|[^\d]', s):
        if line and len(line)+len(tok)>w:
            out.append(line); line=''
        line+=tok
    if line: out.append(line)
    # 行首避頭點：標點不入行首，併入上一行
    PUNC = '；，。、：？！）」』'
    i = 1
    while i < len(out):
        while out[i] and out[i][0] in PUNC and i > 0:
            out[i - 1] += out[i][0]
            out[i] = out[i][1:]
        i += 1
    return [l for l in out if l]

def build_svg(d,n):
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">',
       '<rect width="760" height="400" fill="%s"/>'%PAPER,
       '<rect x="22" y="22" width="716" height="356" fill="none" stroke="%s" stroke-width="1"/>'%LINE,
       '<rect x="34" y="34" width="692" height="332" fill="none" stroke="%s" stroke-width="0.6"/>'%LINE]
    s.append(T(760/2,62,d['vol']+'　'+d['sub'],13,FADE))
    s.append(T(760/2,96,d['h0'],34,INK,bold=True))
    # 环
    ring=d['ring'][:8]; k=len(ring)
    cx,cy,rx,ry=245,225,112,56
    s.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-width="0.8"/>'%(cx,cy,rx,ry,LINE))
    for i,ch in enumerate(ring):
        a=2*math.pi*i/k - math.pi/2
        s.append(T(cx+rx*math.cos(a), cy+ry*math.sin(a)+5, ch, 17, INK))
    # 中大字
    s.append(C(250,225,44,ZHE,1.2))
    s.append(T(250,225,7,'切',24,ZHE,bold=True) if False else '')
    s.append(T(250,232,d['h0'],30,ZHE,bold=True))
    # 断语
    lines=wrap(d['verdict'],13)
    yy=170-((len(lines)-1)*24)/2
    for i,l in enumerate(lines):
        s.append(T(530,yy+i*28,l,15,ZHE))
    s.append(T(530,300,'斷　語',12,FADE))
    # 印
    s.append('<rect x="654" y="300" width="48" height="48" fill="%s"/>'%ZHE)
    s.append(T(678,320,'潤',13,'#F7F4EE',bold=True))
    s.append(T(678,338,'澤',13,'#F7F4EE',bold=True))
    s.append('</svg>')
    return ''.join(s)

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    data=json.load(open(os.path.join(HERE,'data.json'),encoding='utf-8'))
    ns=[int(x) for x in sys.argv[1:]] or sorted(int(k) for k in data)
    for n in ns:
        open(os.path.join(OUT,'%03d.svg'%n),'w',encoding='utf-8').write(build_svg(data[str(n)],n))
    print('fig2',len(ns))
