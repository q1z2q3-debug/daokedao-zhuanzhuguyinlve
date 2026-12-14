#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重建站内宋体子集：docs/assets/font/runze-serif.woff2。

字符集 = book/k/*.md + book/*.json + book/體例.md + book/叙.md + scripts/build_site.py
        + ASCII + 常用中西标点；建完用 fontTools 复核 miss 必须为 0。

用法：python3 scripts/mkfont.py
"""
import glob, os, subprocess, sys

TTC = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
NUM = 2                      # 2 = SC
OUT = 'docs/assets/font/runze-serif.woff2'
EXTRA = ''.join(chr(c) for c in range(0x20, 0x7F)) + '　、。，．；：？！「」『』（）〔〕【】《》〈〉·—…～﹏＄％＆＊＋－／＝'
EXTRA += '　０１２３４５６７８９·※←→↑↓○●□■△▲▽▼◆◇★☆'


def charset():
    files = sorted(glob.glob('book/k/*.md')) + sorted(glob.glob('book/*.json'))
    files += ['book/體例.md', 'book/叙.md', 'scripts/build_site.py']
    files += sorted(glob.glob('docs/**/*.html', recursive=True))
    files += sorted(glob.glob('docs/assets/fig2/*.svg'))
    buf = []
    for p in files:
        if os.path.exists(p):
            buf.append(open(p, encoding='utf-8').read())
    text = ''.join(buf) + EXTRA
    return ''.join(sorted(set(text)))


def main():
    text = charset()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = '/tmp/gy_font_chars.txt'
    open(tmp, 'w', encoding='utf-8').write(text)
    subprocess.run(['pyftsubset', TTC, '--font-number=%d' % NUM,
                    '--flavor=woff2', '--layout-features=', '--no-hinting',
                    '--text-file=%s' % tmp, '--output-file=%s' % OUT], check=True)
    from fontTools.ttLib import TTFont
    cmap = TTFont(OUT).getBestCmap()
    miss = [c for c in set(text) if ord(c) not in cmap and c.strip()]
    print('字集 %d 字；缺 %d：%s；%.2f MB'
          % (len(set(text)), len(miss), ''.join(miss[:20]), os.path.getsize(OUT) / 1048576))
    if miss:
        sys.exit(1)


if __name__ == '__main__':
    main()
