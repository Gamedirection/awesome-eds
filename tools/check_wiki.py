"""Check local GitHub Wiki page, anchor and image links (not external URLs)."""
import re, sys
from pathlib import Path
WIKI = Path(__file__).resolve().parents[1] / 'wiki'
errors = []
for p in sorted(WIKI.glob('*.md')):
    content = p.read_text(encoding='utf-8')
    # The Wiki uses flat page slugs and record ID anchors.
    for link in re.findall(r'\]\(([^)\s]+)\)', content):
        if link.startswith(('https://', 'http://', 'mailto:')):
            continue
        target, _, anchor = link.partition('#')
        if not target:
            dest = p
        elif target.startswith('images/'):
            dest = WIKI / target
        else:
            dest = WIKI / (target if target.endswith('.md') else target + '.md')
        if not dest.is_file():
            errors.append(f'{p.name}: missing {link}')
        elif anchor and dest.suffix == '.md':
            headings = {re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+\s+(.+)$', dest.read_text(encoding='utf-8'), re.M)}
            if anchor not in headings:
                errors.append(f'{p.name}: missing anchor {link}')
if errors:
    sys.exit('\n'.join(errors))
print(f'Validated local links across {len(list(WIKI.glob("*.md")))} Wiki Markdown files.')
