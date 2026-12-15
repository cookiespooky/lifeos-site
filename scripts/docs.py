"""The knowledge base under /docs/: src/docs/<section folder>/<slug>.md becomes pages with a navigation by section.

Shared by this sample and the Life OS product site, which copies this file and src/docs/ from the Life OS code
(its scripts/sync-docs.sh): edit both here. A manual has `section: "N · Name"` (N orders the sections) and `order`
(its place in the section); the page with `type: home` is /docs/. Links between manuals are [[slug|text]]; inside
code spans and code blocks they stay as written. A manual's title must differ from every other page's title on the
site (Notepub resolves links by title and stops the build on a clash), its slug from every other slug.
"""
import html
import os
import re

CODE = re.compile(r'(```.*?```|`[^`\n]*`)', re.S)
WIKI = re.compile(r'\[\[([^]|]+)(?:\|([^]]+))?\]\]')


def outside_code(text, fn):
    parts = CODE.split(text)
    return ''.join(part if i % 2 else fn(part) for i, part in enumerate(parts))


def section_number(section):
    number = section.split(' · ', 1)[0]
    return int(number) if number.isdigit() else 0


def url(slug):
    return '/docs/' if slug == 'docs' else f'/docs/{slug}/'


def load(root, split, errors):
    docs_dir = os.path.join(root, 'src', 'docs')
    docs = []
    for folder, _, names in os.walk(docs_dir):
        for filename in sorted(names):
            if not filename.endswith('.md'):
                continue
            name = 'docs/' + os.path.relpath(os.path.join(folder, filename), docs_dir)
            front, body = split(open(os.path.join(folder, filename), encoding='utf-8').read(), name)
            slug = 'docs' if front.get('type') == 'home' else front.get('slug', '')
            if not slug:
                errors.append(f'{name}: no slug')
                continue
            docs.append({'name': name, 'slug': slug, 'front': front, 'body': body,
                         'section': front.get('section', ''), 'order': int(front.get('order') or 0)})
    docs.sort(key=lambda d: (d['slug'] != 'docs', section_number(d['section']), d['order'], d['slug']))
    return docs


def navigation(docs, current, title):
    groups = {}
    for d in docs:
        if d['slug'] != 'docs':
            groups.setdefault(d['section'], []).append(d)
    out = [f'<nav class="docs-nav"><a class="docs-nav__home" href="/docs/">{html.escape(title)}</a>']
    for section, items in groups.items():
        here = any(d['slug'] == current for d in items)
        out.append(f'<details class="docs-nav__group"{" open" if here else ""}>'
                   f'<summary>{html.escape(section.split(" · ", 1)[-1])}</summary>')
        for d in items:
            mark = ' aria-current="page"' if d['slug'] == current else ''
            out.append(f'<a href="{url(d["slug"])}"{mark}>{html.escape(d["front"].get("title", d["slug"]))}</a>')
        out.append('</details>')
    out.append('</nav>')
    return ''.join(out)


def pages(root, split, page, errors, title='Документация'):
    """{file name: page text} for every manual; broken [[links]] go to errors."""
    docs = load(root, split, errors)
    known = {d['slug'] for d in docs}
    files = {}
    for d in docs:
        def link(match, name=d['name']):
            target, text = match.group(1).strip(), (match.group(2) or match.group(1)).strip()
            if target not in known:
                errors.append(f'{name}: [[{target}]] — no manual with this slug')
            return f'[{text}]({url(target)})'
        body = outside_code(d['body'], lambda part: WIKI.sub(link, part))
        kind = 'docs-home' if d['slug'] == 'docs' else 'docs'
        files[f'docs-{d["slug"]}.md'] = page(kind, d['slug'], d['front'].get('title', ''), d['front'].get('description', ''),
                                            navigation(docs, d['slug'], title) + '\n\n' + body, d['front'].get('order') or None,
                                            kicker=d['section'].split(' · ', 1)[-1] if d['section'] else title)
    return files
