"""Inspect the built sample; fail visibly on functional defects.
SPDX-License-Identifier: Apache-2.0
"""
import argparse
from pathlib import Path
import re
import pymupdf as fitz

parser=argparse.ArgumentParser()
parser.add_argument('pdf')
parser.add_argument('--compatible',action='store_true')
opts=parser.parse_args()
path=Path(opts.pdf)
doc=fitz.open(path)
assert len(doc)>8, 'sample is incomplete'
texts=[p.get_text() for p in doc]
assert '摘要' in texts[1] and '目录' not in texts[1], 'abstract is not independent'
assert '目录' in texts[2] and not doc[2].get_images(), 'contents is not independent'
assert '课程概述' in texts[3] and '1.1' in texts[3], 'body did not begin after contents'
assert not doc[0].get_links(), 'cover contains unexpected links'
for p in doc:
    assert p.get_text().strip() or p.get_images(), f'blank page: {p.number+1}'
    blocks=p.get_text('dict')['blocks']
    images=[fitz.Rect(b['bbox']) for b in blocks if b['type']==1]
    for b in blocks:
        if b['type']!=0: continue
        for line in b['lines']:
            textrect=fitz.Rect(line['bbox'])
            for image in images:
                overlap=textrect & image
                assert overlap.is_empty or overlap.height<.5 or overlap.width<.5, f'text overlaps image on page {p.number+1}'
assert any(x[0]==3 for x in doc.get_toc()), 'third-level PDF bookmarks missing'
links=[l for p in doc for l in p.get_links() if l.get('page',-1)>=0]
assert len(links)>20, 'expected internal links missing'
fonts=sorted({font[3] for page in doc for font in page.get_fonts()})
if opts.compatible:
    assert any('FandolSong' in f for f in fonts)
    assert any('FandolHei' in f for f in fonts)
    assert any('FandolKai' in f for f in fonts)
    assert not any(any(name in f for name in ('SimSun','SimHei','KaiTi')) for f in fonts)
else:
    assert all(any(name in f for f in fonts) for name in ('SimSun','SimHei','KaiTi'))
log=path.with_suffix('.log').read_text(encoding='utf-8',errors='replace')
assert not re.search(r'Missing character:|undefined references|undefined on input line|Overfull \\[hv]box',log,re.I), 'compile log contains a defect'
assert '示例创作组' in doc.metadata.get('author',''), 'unexpected PDF author metadata'
print(f'PASS: {len(doc)} pages, {len(links)} internal links, {len(doc.get_toc())} bookmarks')
print('Fonts: '+', '.join(fonts))
