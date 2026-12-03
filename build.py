"""Generate the static publication list and a deployment folder. No dependencies."""
import html
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent


def render_publication(paper):
    esc = html.escape
    title = esc(paper['title'])
    if paper.get('paper_url'):
        title = '<a href="{}">{}</a>'.format(esc(paper['paper_url'], quote=True), title)
    names = [name.strip() for name in paper['authors'].split(',')]
    author_spans = []
    for i, name in enumerate(names):
        label = '<strong>{}</strong>'.format(esc(name)) if name == 'Arindam Dutta' else esc(name)
        comma = ',' if i < len(names) - 1 else ''
        author_spans.append('<span class="author-name">{}{}</span>'.format(label, comma))
    authors = ' '.join(author_spans)
    if paper.get('image'):
        image = '<div class="paper-image"><img src="{}" alt="{}" width="{}" height="{}" loading="lazy"></div>'.format(esc(paper['image'], quote=True), esc(paper['image_alt'], quote=True), paper['image_width'], paper['image_height'])
    else:
        image = ''
    award = '<span class="distinction">{}</span>'.format(esc(paper['award'])) if paper.get('award') else ''
    return '''<article class="publication{modifier}" id="pub-{id}">
{image}<div class="paper-info"><h4>{title}</h4><p class="authors">{authors}</p><p class="venue">{venue}{award}</p></div></article>'''.format(
        id=esc(paper['id']), modifier='' if image else ' text-only', image=image,
        title=title, authors=authors, venue=esc(paper['venue']), award=award)


def main():
    papers = [paper for paper in json.loads((ROOT / 'publications.json').read_text())
              if not paper.get('hidden', False)]
    groups = []
    for year in ['Under review', '2027', '2026', '2025', '2024', '2023']:
        entries = [p for p in papers if p['year'] == year]
        if entries:
            groups.append('<div class="publication-group"><h3 class="year-heading">{}</h3>{}</div>'.format(year, '\n'.join(render_publication(p) for p in entries)))
    content = (ROOT / 'template.html').read_text().replace('<!-- PUBLICATIONS -->', '\n'.join(groups))
    (ROOT / 'index.html').write_text(content)
    target = ROOT / '_site'
    if target.exists():
        shutil.rmtree(target)
    target.mkdir()
    for name in ['index.html', 'styles.css', '.nojekyll', 'ArindamDutta_CurriculumVitae.pdf']:
        shutil.copy2(ROOT / name, target / name)
    shutil.copytree(ROOT / 'assets', target / 'assets')
    print('Built {} publications. GitHub Pages files: {}'.format(len(papers), target))


if __name__ == '__main__':
    main()
