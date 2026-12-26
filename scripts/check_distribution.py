"""Check the exact staged/tracked distribution without printing sensitive data.
SPDX-License-Identifier: Apache-2.0
"""
from pathlib import Path
import re
import subprocess
import pymupdf as fitz

files=subprocess.check_output(['git','ls-files','--cached','-z']).decode().split('\0')
files=[f for f in files if f]
assert files, 'no staged/tracked files'
for name in files:
    path=Path(name)
    assert path.suffix.lower() not in {'.ttf','.ttc','.otf','.log','.aux','.xdv','.blend'}, f'forbidden file type: {name}'
    assert not name.startswith(('build/','tmp/','.git/')), f'temporary file staged: {name}'
    if path.suffix.lower()=='.pdf':
        assert name=='preview/example.pdf', f'unexpected PDF: {name}'
        doc=fitz.open(path)
        assert doc.metadata.get('author')=='示例创作组（虚构）'
    if path.suffix.lower() in {'.tex','.sty','.cls','.py','.md','.yml','.bib','.def','.bst'}:
        text=path.read_text(encoding='utf-8',errors='replace')
        assert not re.search(r'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9]{30,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)',text), f'possible secret in {name}'
        assert not re.search(r'[A-Z]:[\\/](?:Users|codex_computer_use_tasks)[\\/]',text), f'local path leaked in {name}'
print(f'PASS: reviewed {len(files)} staged/tracked files; only the intended sample PDF is distributed.')
