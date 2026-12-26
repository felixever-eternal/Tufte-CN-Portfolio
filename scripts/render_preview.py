"""Render real compiled pages for README and visual review.
SPDX-License-Identifier: Apache-2.0
"""
import argparse
from pathlib import Path
import shutil
import pymupdf as fitz
from PIL import Image, ImageDraw

parser=argparse.ArgumentParser()
parser.add_argument('pdf',nargs='?',default='main.pdf')
opts=parser.parse_args()
root=Path(__file__).resolve().parents[1]
doc=fitz.open(root/opts.pdf)
out=root/'build'/'visual'
out.mkdir(parents=True,exist_ok=True)
preview=root/'preview'
preview.mkdir(exist_ok=True)
for i,page in enumerate(doc):
    page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(out/f'page-{i+1:02}.png')
for start in range(0,len(doc),6):
    sheet=Image.new('RGB',(1050,1545),'#d5d5d5')
    draw=ImageDraw.Draw(sheet)
    for j in range(6):
        index=start+j
        if index>=len(doc): break
        im=Image.open(out/f'page-{index+1:02}.png')
        im.thumbnail((330,485))
        x=(j%3)*350+10
        y=(j//3)*770+28
        # Larger thumbnails retain text for inspection.
        im=Image.open(out/f'page-{index+1:02}.png')
        im.thumbnail((330,720))
        sheet.paste(im,(x,y))
        draw.text((x,y-18),f'PDF page {index+1}',fill='black')
    sheet.save(out/f'contact-{start//6+1}.png')
shutil.copy2(root/opts.pdf,preview/'example.pdf')
texts=[p.get_text() for p in doc]
toc_index=next(i for i,t in enumerate(texts) if '目录' in t and '1.1' in t)
chapter_index=next(i for i,t in enumerate(texts) if '1.1' in t and '把一束光' in t and len(doc[i].get_images())>0)
gallery_index=next(i for i,t in enumerate(texts) if '四个视角' in t)
wide_index=next(i for i,t in enumerate(texts) if '整体形态与空间留白' in t)
for name,index in [('cover',0),('contents',toc_index),('text-layout',chapter_index),
                   ('sidenotes',chapter_index),('gallery',gallery_index),('fullwidth',wide_index)]:
    doc[index].get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(preview/(name+'.png'))
print(f'Rendered all {len(doc)} pages. Preview pages: TOC {toc_index+1}, text {chapter_index+1}, gallery {gallery_index+1}.')
