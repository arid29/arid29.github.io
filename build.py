"""Generate the static publication list and a deployment folder. No dependencies."""
import html
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent


def render_publication(paper):
    esc = html.escape
    title = esc(paper['title'])
    if paper.get('links'):
        title = '<a href="{}">{}</a>'.format(esc(paper['links'][0][1], quote=True), title)
    authors = esc(paper['authors']).replace('Arindam Dutta', '<strong>Arindam Dutta</strong>')
    if paper.get('image'):
        image = '<a class="paper-image" href="{}" target="_blank" rel="noopener" aria-label="View full-size figure for {}"><img src="{}" alt="{}" width="{}" height="{}" loading="lazy"></a>'.format(esc(paper.get('image_full', paper['image'])), esc(paper['short']), esc(paper['image']), esc(paper['image_alt']), paper['image_width'], paper['image_height'])
    else:
        image = ''
    links = ''.join('<a href="{}">{}</a>'.format(esc(url, quote=True), esc(label)) for label, url in paper.get('links', []))
    citation = ''
    if paper.get('bibtex'):
        citation = '<details class="citation"><summary>BibTeX<span class="sr-only"> for {}</span></summary><pre>{}</pre></details>'.format(esc(paper['short']), esc(paper['bibtex']))
    award = '<span class="distinction">{}</span>'.format(esc(paper['award'])) if paper.get('award') else ''
    summary = '<p class="paper-summary">{}</p>'.format(esc(paper['summary'])) if paper.get('summary') else ''
    return '''<article class="publication{modifier}" id="pub-{id}">
{image}<div class="paper-info"><h4>{title}</h4><p class="authors">{authors}</p><p class="venue">{venue}{award}</p><div class="paper-links">{links}</div>{summary}{citation}</div></article>'''.format(
        id=esc(paper['id']), modifier='' if image else ' text-only', image=image,
        title=title, authors=authors, venue=esc(paper['venue']), award=award,
        links=links, summary=summary, citation=citation)


def main():
    papers = json.loads((ROOT / 'publications.json').read_text())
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
