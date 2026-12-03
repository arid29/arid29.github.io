# Arindam Dutta's academic website

Static academic portfolio prepared for **https://arid29.github.io/**. Published from `arid29/arid29.github.io` using GitHub Pages.

## Preview

Open `index.html` directly in a browser. Alternatively, run `python3 -m http.server 8000` from this directory and visit `http://localhost:8000` on the same computer. `website-preview.zip`, when present, contains only the public site files and can be copied to another computer and opened there.

## Edit

- `template.html`: biography, research, highlights, experience, education, and contact details.
- `publications.json`: publication titles, authors, venues, paper-page URLs, and images. The WACV 2027 statuses and under-review entries come from the supplied CV.
- `styles.css`: responsive layout on a permanent white background. The page does not need JavaScript.
- `assets/`: publication figures, local fonts, favicon, and the supplied portrait (`profile.jpeg`). The portrait uses the original image with its natural proportions.
- `ArindamDutta_CurriculumVitae.pdf`: the latest CV uploaded on December 2, 2026, published unchanged. The webpage's expected Ph.D. completion year is 2027, matching this CV.

Under-review papers appear first, followed by publication years in descending order. First-author and coauthored work share the same list. Publication titles link directly to paper pages when a public URL is available. Entries show images, authors, and venues, with no extra link rows, summaries, or BibTeX.

Set `"hidden": true` on a publication to omit it from the website while preserving its source entry. LEAPS is currently hidden; remove that flag to restore it. Author lists wrap between people, keeping each full name and its following comma together.

After edits, run:

```bash
python3 build.py
```

This generates `index.html` and rebuilds `_site/` from an explicit list of public files. No third-party Python packages or JavaScript build tools are needed. `_site/` is generated and ignored by Git.

## GitHub Pages

The workflow in `.github/workflows/pages.yml` builds and publishes `_site/` on pushes to `main`. In the intended repository, configure **Settings > Pages > Source > GitHub Actions**. Creating the repository and publishing require authenticated access to the `arid29` account. Existing project repositories, including SPINS, should remain separate.

Reference: [GitHub's custom Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## Content and assets

- Multi-modal Pose Diffuser thumbnail: Figure 1 from [the supplied arXiv paper](https://arxiv.org/abs/2410.14540), rendered from its first page. Copyright remains with the respective authors/publishers.

- POSTURE thumbnail and full figure: Figure 1 from [the supplied arXiv paper](https://arxiv.org/pdf/2407.03549), rendered directly from its first page. Copyright remains with the respective authors/publishers.

- Biography, appointments, education, awards, service, publication selection, and acceptance statuses: the CV supplied by Arindam Dutta on November 22, 2026. Contact email follows the user's subsequent correction.
- Published-paper titles, author ordering, and paper links: the individual official CVF pages linked in `publications.json`. Figures are rendered from the corresponding papers' first-page figures as lossless PNGs. Some thumbnails show a focused qualitative excerpt; the linked complete figures are in `assets/figures/`. Copyright remains with the respective authors/publishers.
- SPINS figure and summary: [Arindam's SPINS repository](https://github.com/arid29/SPINS), `main/assets/figures/SPINS_teaser.png` and README.
- Lato font: distributed under the SIL Open Font License, included in `assets/OFL-Lato.txt`.
- Layout references: [Sarosij Bose](https://sarosijbose.github.io/), [Jon Barron](https://jonbarron.info/), and [Chung Min Kim](https://chungmin99.github.io/). The implementation is original; reference sites' text, profile images, and analytics were not copied.

## Validation

Checked in Chromium on desktop and mobile layouts. Verified chronological publication ordering, paper-title links, thumbnail loading, corrected email and CV download, local file/anchor integrity, no-JavaScript content, reduced-motion behavior, and absence of browser errors. The background remains white even when the browser prefers dark mode. Google Scholar blocks automated access, and LinkedIn was not checked automatically.
