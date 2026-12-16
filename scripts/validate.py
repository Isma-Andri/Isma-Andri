"""Check every local README image and SVG syntax; no dependencies."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from art import ROOT, ASSETS

for file in sorted(ASSETS.glob('*.svg')):
    root=ET.parse(file).getroot()
    assert root.tag == '{http://www.w3.org/2000/svg}svg', file
    assert root.find('{http://www.w3.org/2000/svg}title') is not None, file
    assert not root.findall('.//{http://www.w3.org/2000/svg}script'), file
for link in re.findall(r'(?:src|srcset)="(assets/[^\"]+)"',(ROOT/'README.md').read_text(encoding='utf-8')):
    assert (ROOT/link).is_file(), link
print('SVG syntax and local README image references: OK')
