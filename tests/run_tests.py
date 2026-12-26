"""Build real XeLaTeX fixtures; validate pagination, fonts, links and references.

Run from the project root: python tests/run_tests.py
Dependencies: PyMuPDF, latexmk, XeLaTeX, pdffonts (optional).
SPDX-License-Identifier: Apache-2.0
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / 'build' / 'tests'
BUILD.mkdir(parents=True, exist_ok=True)
os.chdir(ROOT)
RESULTS = {}

def build(name, source, expect_failure=False):
    path = BUILD / (name+'.tex')
    path.write_text(source, encoding='utf-8')
    command = ['latexmk', '-gg', '-bibtex-', '-xelatex', '-interaction=nonstopmode', '-halt-on-error',
               '-file-line-error', '-outdir=build/tests', str(path.relative_to(ROOT))]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (BUILD/(name+'.console.txt')).write_bytes(result.stdout)
    log = (BUILD/(name+'.log')).read_text(encoding='utf-8', errors='replace')
    if expect_failure:
        assert result.returncode != 0, f'{name}: missing-font strict mode did not fail'
        normalized_log=re.sub(r'\s+','',log)
        expected=re.sub(r'\s+','','Required SimSun, SimHei or KaiTi is missing')
        if expected not in normalized_log:
            print(log[-7000:])
        assert expected in normalized_log, f'{name}: failed for an unexpected reason'
        assert 'Packagestyles/fontsError:' in normalized_log
        RESULTS[name] = {'expected_failure': True}
        return log, None
    if result.returncode != 0:
        print(result.stdout.decode('utf-8',errors='replace')[-7000:])
    assert result.returncode == 0, f'{name}: compilation failed; see {name}.console.txt'
    assert not re.search(r'Missing character:|undefined references|undefined on input line|Overfull \\[hv]box', log, re.I), f'{name}: unresolved warning'
    doc = fitz.open(BUILD/(name+'.pdf'))
    for p in doc:
        assert p.get_text().strip() or p.get_images(), f'{name}: empty page {p.number+1}'
    RESULTS[name] = {'pages':len(doc), 'bookmarks':len(doc.get_toc()),
                     'internal_links':sum(l.get('page',-1)>=0 for p in doc for l in p.get_links())}
    return log, doc

def fixture(abstract=False, extra='', body='', options='fontmode=compatible'):
    return r'''\documentclass['''+options+r''']{tufte-cn}
\PortfolioSetup{title={分页与组件测试},cover=text,toc-depth=3,'''+(
        r'abstract={ABSTRACTMARK 独立摘要页。},' if abstract else '')+r'''}
'''+extra+r'''
\begin{document}
\MakePortfolioCover\MakePortfolioAbstract\tableofcontents\PortfolioMainMatter
'''+(body or r'\chapter{正文测试}\section{编号与引用}\label{sec:test}BODYMARK 正文。参见第\ref{sec:test}节。')+r'''
\end{document}
'''

def locate(doc, text):
    pages=[p.number for p in doc if text in p.get_text()]
    assert pages, f'marker not found: {text}'
    return pages

for abstract in (False, True):
    name='abstract_on' if abstract else 'abstract_off'
    log,doc=build(name,fixture(abstract))
    assert len(doc)==(4 if abstract else 3), f'{name}: unexpected pagination'
    assert locate(doc,'BODYMARK')==[len(doc)-1]
    if abstract: assert locate(doc,'ABSTRACTMARK')==[1]
    toc_page=2 if abstract else 1
    assert '目录' in doc[toc_page].get_text()
    assert 'BODYMARK' not in doc[toc_page].get_text()
    assert RESULTS[name]['internal_links']>0
    assert any('正文测试' in x[1] for x in doc.get_toc())
    doc.close()

longtitle='长标题自动换行检查：在材料观察与制作过程之间建立能够反复核对的证据关系并为页码保留足够空间'
body=''
for ch in range(5):
    body+=r'\chapter{'+('第'+str(ch+1)+'组 '+longtitle if ch==0 else f'第{ch+1}组观察记录')+'}\n'
    for sec in range(8):
        body+=r'\section{'+(longtitle if sec==0 else f'样片{sec+1}的观察与比较')+'}\n'
        body+=r'\subsection{连接、尺寸和记录条件}中文标点，自动换行；English 2026。'+'\n'
body+=r'ENDMARK'
log,doc=build('multipage_contents',fixture(body=body))
toc_links=[p.number for p in doc if any(l.get('page',-1)>=0 for l in p.get_links())]
assert len(toc_links)>=3, 'contents did not extend over multiple pages'
assert len(doc.get_toc())>=85, 'third-level bookmarks missing'
# TOC should reach the original body+margin right edge, with page numbers reserved.
toc_right=max(w[2] for p in doc if p.number in toc_links for w in p.get_text('words'))
assert toc_right>520, 'contents did not use the full effective width'
doc.close()

smoke=r'''\chapter{组件测试}\section{旁注与图表}
BODYMARK 中文正文（含标点），中英文 mixed text 自动换行。
\sidenote{这是用于检查中文长旁注的测试段落。文字应当在边栏内自然换行，不超出页面边缘。它保留宋体并使用上游旁注字号。

第二段说明支持分段内容。}
\marginnote{无编号旁注。}
\begin{margintable}\begin{tabular}{ll}甲&乙\\1&2\end{tabular}\caption{边栏表}\end{margintable}
\clearpage
\MarginImage{images/detail.png}{边栏图}{fig:margin}
\BodyImage{images/front.png}{正文图}{fig:body}
\clearpage
\WideImage{images/hero.png}{全宽图}{fig:wide}
\clearpage
\begin{PhotoGrid}[2]{双图并排}{fig:pair}
\Photo{images/front.png}{正面}\Photo{images/side.png}{侧面}
\end{PhotoGrid}
\clearpage
\begin{fullwidth}全宽文字。\end{fullwidth}
\begin{ProcessStep}{自动编号}\label{step:test}步骤说明。\end{ProcessStep}
参见图\ref{fig:margin}、图\ref{fig:body}、图\ref{fig:wide}与步骤\ref{step:test}。
\[E=mc^2\]
'''
log,doc=build('components',fixture(body=smoke))
assert 'TCN-FONTS: compatible' in log
assert RESULTS['components']['internal_links']>=4
doc.close()

# Compare actual NFSS/fontspec font selections with the unchanged upstream class.
probe=r'''
\begin{document}
\begingroup\normalfont\typeout{PROBE-ROMAN: \fontname\font}
\sffamily\typeout{PROBE-SANS: \fontname\font}
\ttfamily\typeout{PROBE-MONO: \fontname\font}\endgroup
\setbox0=\hbox{$x+1=\alpha$}
\typeout{PROBE-MATH-ROMAN: \fontname\textfont0}
\typeout{PROBE-MATH-ITALIC: \fontname\textfont1}
\typeout{PROBE-MATH-SYMBOL: \fontname\textfont2}
The same Latin text: 0123456789. \textit{Italic}. \textbf{Bold}. $x+1=\alpha$.
\end{document}
'''
base,_=build('upstream_fonts',r'\documentclass[a4paper,oneside,openany,notoc]{tufte-book}'+probe)
cn,_=build('chinese_fonts',r'\documentclass[fontmode=compatible]{tufte-cn}'+probe)
latin=lambda text: re.findall(r'PROBE-(?:ROMAN|SANS|MONO|MATH-(?:ROMAN|ITALIC|SYMBOL)): (.*)',text)
assert latin(base)==latin(cn), 'Latin or math font configuration changed'
RESULTS['latin_equivalence']={'equal':True,'fonts':latin(cn)}

# Deterministically simulate a missing system font without uninstalling anything.
hide=r'''\documentclass[fontmode=auto,strictfonts]{tufte-cn}
\begin{document}never reached\end{document}'''
patch=r'''\RequirePackage{fontspec}
\let\OriginalFontExists\IfFontExistsTF
\renewcommand{\IfFontExistsTF}[3]{\ifstrequal{#1}{SimSun}{#3}{\OriginalFontExists{#1}{#2}{#3}}}
'''
# etoolbox must exist before the injected font check.
patch=r'\RequirePackage{etoolbox}'+patch
build('strict_missing',patch+hide,expect_failure=True)
fallback=patch+fixture(options='fontmode=auto')
log,doc=build('automatic_fallback',fallback)
assert 'fallingbacktoFandol' in re.sub(r'\s+','',log) and 'TCN-FONTS: compatible' in log
doc.close()

floatbody=r'''\chapter{前置内容}PREVIOUSMARK
\begin{figure*}[p]\includegraphics[width=.7\linewidth]{images/hero.png}\caption{PREVIOUSFLOAT}\end{figure*}
\tableofcontents
\chapter{后续正文}AFTERMARK'''
# This fixture invokes contents after a queued float as well as at the front.
log,doc=build('float_isolation',fixture(body=floatbody))
for p in doc:
    if '目录' in p.get_text() and p.number not in locate(doc,'PREVIOUSMARK'):
        assert not p.get_images(), 'a float entered a contents page'
doc.close()

(BUILD/'results.json').write_text(json.dumps(RESULTS,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(RESULTS,ensure_ascii=False,indent=2))
print('All functional checks passed.')
