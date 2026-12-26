# Hieu Nguyen — personal website

Static portfolio with professional career stories, independent project case studies, an interactive resume, and Human/Machine profiles.

The website uses a narrow personal reading column, first-person introduction, compact career links, and small project previews. A shared light/dark preference carries through the homepage, resume, and full stories. [Design and copy notes](DESIGN-NOTES.md) describe the reference review and content decisions.

Production: https://hieu-nguyen-nth.github.io/ — GitHub Pages serves the root of `main`. Publish through a feature-branch pull request after rebuilding and reviewing the static pages. Prepared HTML is checked in because Pages serves it directly; preview screenshots and caches stay ignored.

## Rebuild and preview

```sh
python3 scripts/refresh-local-preview.py
```

This rebuilds the website from the public JSON sources and updates `/tmp/hieu-website-preview`, the copy served at `http://127.0.0.1:4173/`. To serve the checkout directly, run `python3 -m http.server 4173 --bind 127.0.0.1` after stopping the existing preview job.

## Content and build

- `content/profile.json`: public profile, roles, education, and projects.
- `content/story-details.json`: original resume bullets, context, actions, decisions, and outcomes.
- `content/project-details.json`: project implementation, system flows, and limitations.
- `scripts/build-detail-pages.py`: builds project and story pages, then the resume and homepage.
- `scripts/build-playground.py`: builds the personal homepage and applies the shared reading theme to the resume and detail pages.
- `styles/human.css`: homepage layout and final shared reading styles; legacy detail styles remain underneath.
- `scripts/theme.js`: light/dark preference, remembered locally across pages. Dark is the default; the control stays hidden without JavaScript.

Keep achieved outcomes distinct from estimates and prototypes. Preserve original resume bullets, source qualifications, and professional/personal project boundaries. Use “resume” consistently. The homepage should communicate the work without requiring a click; full stories provide additional depth.
