# -*- coding: utf-8 -*-
"""构建《轉注古音略》站点：book/k/*.md -> docs/k/NNN.html + 首页/叙/总目/待补。"""
import json, os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(ROOT, '..', 'book')
DOCS = os.path.join(ROOT, '..', 'docs')
K = os.path.join(DOCS, 'k')
SLUG = "zhuanzhuguyinlve"
SITE = 'https://q1z2q3-debug.github.io/daokedao-' + SLUG
TITLE = '润泽说 道可道之轉注古音略'
VER = open(os.path.join(ROOT, '..', 'VERSION'), encoding='utf-8').read().strip()

CSS = '''
@font-face{font-family:"RunzeSerif";src:url("assets/font/runze-serif.woff2") format("woff2");font-display:swap}
:root{--paper:#F7F4EE;--ink:#25211D;--zhe:#994433;--fade:#7C6D5C;--line:#D9CFBF}
body{background:var(--paper);color:var(--ink);font-family:"RunzeSerif","Noto Serif SC","Songti SC","Source Han Serif SC",serif;
margin:0;padding:0;line-height:1.95;font-size:17px}
.page{max-width:780px;margin:0 auto;padding:44px 26px 96px}
h1{font-size:26px;font-weight:700;letter-spacing:2px;line-height:1.6;margin:0 0 6px}
h2{font-size:17px;font-weight:700;letter-spacing:3px;color:var(--zhe);margin:38px 0 10px;
padding-left:12px;border-left:3px solid var(--zhe)}
p{margin:0 0 1.05em;text-align:justify;text-indent:0}
.meta{text-align:center;color:var(--fade);font-size:13px;letter-spacing:1.5px;margin:6px 0 26px}
figure{margin:26px 0 30px;text-align:center}
figure img{max-width:100%;border:1px solid var(--line);background:#fff}
figcaption{color:var(--fade);font-size:13px;letter-spacing:1px;margin-top:8px}
.foot{text-align:center;color:var(--fade);font-size:14px;margin-top:46px;
padding-top:18px;border-top:1px solid var(--line)}
.toc p{margin:0 0 6px}
.toc a{color:var(--ink);text-decoration:none;border-bottom:1px dotted var(--line)}
.vol-h{color:var(--zhe);font-size:15px;letter-spacing:2px;margin:24px 0 8px}
em{font-style:normal;color:var(--zhe);font-weight:700}
strong{font-weight:700;color:var(--ink)}
ul{margin:0 0 1.05em;padding-left:1.6em}
ul li{margin:0 0 .4em}
hr{border:0;border-top:1px solid var(--line);margin:30px 0}
'''

CSS_K = CSS.replace('url("assets/font', 'url("../assets/font')

SHELL = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<style>{css}</style></head>
<body><div class="page">
{body}
<div class="foot">{foot}</div>
</div></body></html>
'''


def load_ch():
    return json.load(open(os.path.join(BOOK, 'chapters.json'), encoding='utf-8'))['items']


def inline(s):
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s


def md2html(md):
    lines = md.split('\n')
    out, ul = [], []

    def flush():
        nonlocal ul
        if ul:
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in ul))
            ul = []
    for ln in lines:
        s = ln.rstrip()
        if s.startswith('# '):
            flush(); out.append('<h1>%s</h1>' % inline(s[2:].strip()))
        elif s.startswith('## '):
            flush(); out.append('<h2>%s</h2>' % inline(s[3:].strip()))
        elif s.startswith('- '):
            ul.append(s[2:].strip())
        elif s.strip():
            flush(); out.append('<p>%s</p>' % inline(s.strip()))
        else:
            flush()
    flush()
    return '\n'.join(out)


def build_ke():
    os.makedirs(K, exist_ok=True)
    chs = load_ch()
    cnt = 0
    for c in chs:
        p = os.path.join(BOOK, 'k', c['file'])
        if not os.path.exists(p):
            continue
        md = open(p, encoding='utf-8').read()
        body = md2html(md)
        n = c['no']
        fig1 = 'assets/fig1/%03da-tu1.jpg' % n
        fig2 = 'assets/fig2/%03d.svg' % n
        tian = 'assets/tian/%03d.png' % n
        fig = ('<figure><img src="../%s" alt="图一 纸本"><figcaption>图一　纸本（所训之象）</figcaption></figure>'
               % fig1)
        tail_html = ('<figure><img src="../%s" alt="图二 义理"><figcaption>图二　义理（所立之界）</figcaption></figure>'
                     '<figure><img src="../%s" alt="田字格" style="max-width:300px"><figcaption>田字格 正字「%s」</figcaption></figure>'
                     % (fig2, tian, c.get('char', '')))
        i = body.find('<h2>')
        body = body[:i] + fig + body[i:] if i > 0 else body + fig
        body += tail_html
        foot = '%s　第 %d 课' % (c['title'], n)
        open(os.path.join(K, '%03d.html' % n), 'w', encoding='utf-8').write(
            SHELL.format(title='第%03d课　%s ｜ %s' % (n, c['title'], TITLE),
                         desc='五卷　百五韻　轉注古音　以詩爲證',
                         canonical=SITE + '/k/%03d.html' % n, css=CSS_K, body=body, foot=foot))
        cnt += 1
    return cnt, chs


HEAD_TXT = ('<h1>韵課总目</h1><div class="meta">五卷　百五韻 · 立课百十三</div>'
            '<p>《轉注古音略》之骨在證：明楊慎撰，五卷，不錄全韵之字，只取古音可轉注者，一字一音一證，證出《毛詩》《楚辭》，而以沈約之部為敵。本编立卷首五課、韵課百五、附錄三課。</p>'
            '<p style="color:#7C6D5C;font-size:14px">與《五音集韻》互為體用：彼以母等排今音之字，此以叶音證古音之轉。</p>')


def build_pages(cnt, chs):
    md = open(os.path.join(BOOK, '叙.md'), encoding='utf-8').read()
    open(os.path.join(DOCS, 'intro.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='叙 ｜ ' + TITLE, desc='五卷　以詩證音',
                     canonical=SITE + '/intro.html', css=CSS, body=md2html(md),
                     foot=TITLE + ' · v' + VER))
    items = load_ch()
    blocks, cur = [], None
    for it in items:
        if it['vol'] != cur:
            cur = it['vol']
            blocks.append('<div class="vol-h">%s</div>' % cur)
        if os.path.exists(os.path.join(K, '%03d.html' % it['no'])):
            blocks.append('<p><a href="k/%03d.html">第%03d课　%s</a></p>'
                          % (it['no'], it['no'], it['title']))
        else:
            blocks.append('<p style="color:#7C6D5C">第%03d课　%s　（待补）</p>' % (it['no'], it['title']))
    mulu = HEAD_TXT + '<div class="toc">%s</div>' % ''.join(blocks)
    open(os.path.join(DOCS, 'mulu.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='总目 ｜ ' + TITLE, desc='韵課总目', canonical=SITE + '/mulu.html',
                     css=CSS, body=mulu, foot=TITLE + ' · v' + VER))
    landed = len([it for it in items if os.path.exists(os.path.join(K, '%03d.html' % it['no']))])
    dbody = ('<h1>待补</h1><div class="meta">已落 %d 课／共 %d 课</div>' % (landed, len(items)) +
             '<p style="text-align:center;color:#7C6D5C">逐韵落盘，双图与田字格随课同出。</p>')
    open(os.path.join(DOCS, 'daihu.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='待补 ｜ ' + TITLE, desc='待补之课', canonical=SITE + '/daihu.html',
                     css=CSS, body=dbody, foot=TITLE + ' · v' + VER))
    recent = ''.join('<p><a href="k/%03d.html">第%03d课　%s</a></p>' % (c['no'], c['no'], c['title'])
                     for c in chs[:4] if os.path.exists(os.path.join(K, '%03d.html' % c['no'])))
    body = ('<h1>%s</h1>'
            '<div class="meta">五卷 · 百五韵 · 一字一音一證 · v%s</div>'
            '<p style="text-align:center;font-size:14px"><a href="intro.html">叙</a> · '
            '<a href="mulu.html">韵課总目</a> · <a href="daihu.html">待补</a> · '
            '已落 <em>%d</em> 课</p>%s<hr><div class="toc">%s</div>') % (TITLE, VER, cnt, apk_block(VER), recent)
    open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8').write(
        SHELL.format(title=TITLE, desc='五卷　百五韻　轉注古音　以詩爲證',
                     canonical=SITE + '/', css=CSS, body=body,
                     foot=TITLE + ' · v%s · CC BY-NC-SA 4.0' % VER))
    print('built %d ke; version %s' % (cnt, VER))


def apk_block(ver):
    name = 'daokedao-%s-v%s.apk' % (SLUG, ver)
    path = os.path.join(DOCS, 'dl', name)
    if not os.path.exists(path):
        return ''
    size = '%.1f MB' % (os.path.getsize(path) / 1048576.0)
    return ('<!-- apk-dl:start --><p style="text-align:center;font-size:14px;margin:10px 0">'
            '安卓版：<a href="dl/%s">下载 APK（%s，离线可读 · 零权限）</a></p><!-- apk-dl:end -->'
            % (name, size))


def main():
    cnt, chs = build_ke()
    build_pages(cnt, chs)


if __name__ == '__main__':
    main()
