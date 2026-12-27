# Personal reading layout

The current draft follows [Gonza Vasquez](https://gonzavasquez.vercel.app/): a centered reading layout, a first-person introduction, understated navigation, compact work history, and small project entries. It replaces the previous fixed turmeric sidebar, timeline, and employer/result table. Warm graphite and cream reading themes use turmeric only as an accent. The theme preference persists across the homepage, resume, and full stories.

The opening introduces the broader commercial and technical product strengths across three employers, then the habit of building working tools for familiar problems. The final paragraph draws on public GitHub work including networking, a local knowledge wiki, and customer-feedback analysis. It no longer singles out one Fundiin metric or Afield in the introduction. No portrait, email address, new accomplishment, or decorative software interaction has been invented. The homepage shows all 15 career story links directly; none require nested disclosure. Projects use real previews and distinguish personal proofs of concept, saved analysis, and fictional reference material.

Earlier references remain useful: [Anna Joung](https://annajoung.com/resume/) informs the original-bullet-to-detailed-story interaction, [MJ Kang](https://mj-kang.com/) informs the Human/Machine profile formats, and [Nikhil Devgan](https://www.nikhildevgan.com/) informs the separation of professional experience and project evidence. TypeUI’s kinetic, cypherpunk, and neobrutalism references informed the earlier design exploration; the current draft prioritizes a small personal document over decorative controls.

## Content boundaries

The latest user-supplied resume replaces the earlier career bullets and metrics across every public format. All 15 supplied bullets are preserved verbatim in the resume, with selective neutral typographic emphasis in five bullets. Three new stories cover AI payment adoption, the National Credit Bureau partnership, and PM/partner leadership. The first customer-facing AI roadmap is separate from the 500K-transaction adoption story. New reporting includes 1M MAUs for Risk, 6K+ investment accounts in one month, estimated $100K annual uplift, 20% value-added services revenue growth, tripled QR MAUs, 4× core revenue volume, 30+ remittance team members, and conversion work across 15+ partners with 30+ interviews.

The credit-bureau work retains “contributed to” for the 70% bad-debt reduction; investment revenue remains estimated, and enterprise results describe the portfolio rather than every partner individually. Data Science ownership stays explicit in the ML story. The analytics narrative preserves the user’s goals-first collection and self-service context. New story details are limited to the supplied resume and previously provided context; no award name, press outlet, transaction measurement period, BI vendor, or model-development claim is invented.

Turmeric marks section headings and active interactions. Only three homepage results and five resume bullets receive neutral typographic emphasis. The credit-bureau bullet emphasizes the first fintech partnership and ten subsequent institution partnerships; the leadership bullet emphasizes mentoring five PMs. Section width increases to 920px while the introduction stays bounded. Four project entries share two columns at desktop/tablet widths and stack below 800px. Work-link line spacing is tighter; text remains 16–17px. Project summaries and the machine-readable profile use the same source material.

## Preview and review

Run `python3 scripts/refresh-local-preview.py` to rebuild all 20 pages and refresh the copy served at `http://127.0.0.1:4173/`. The existing `local.hieu.website-preview` launch job serves that copy independently of this chat. The full static HTML is checked in because GitHub Pages serves the root of `main`. Publish through a reviewed feature-branch pull request; the user approved production publication after review.

Browser checks covered desktop work/project entries, all 15 resume story selections, mobile inline stories, tablet project rendering, light/dark persistence across navigation and reload, and the profile copy interaction. No console errors or horizontal overflow were observed in those checks. Local structural checks cover every page’s assets, internal links, IDs, updated bullets, superseded-claim checks, and deterministic rebuild output.

## Fulbright and public build evidence

Fulbright’s [November 2018 reflection](https://fulbright.edu.vn/nguyen-trung-hieu-on-fulbrights-community) identifies Hieu as one of 54 co-design students and describes interdisciplinary learning, community life, and welcoming prospective students and families. The user describes this as a gap year co-designing Vietnam’s first liberal arts university. All education formats now present it as a 2018 Co-Design Year, without claiming a degree or inventing an end date. Both the institution and the reflection are linked on the homepage/resume; Markdown, JSON, and `llms.txt` retain the context and source.

Public GitHub READMEs were reviewed for networking-tracker, personal-wiki-local-gemma-rag, berkeley-mba-explorer, and local-job-autofill. The intro uses that broader building range. The local knowledge wiki is a fourth concise homepage entry linked to its source, with no invented screenshot or deployment claim.

Education logos use the existing Berkeley and NEU assets plus Fulbright’s official seal as displayed on its article page. The Fulbright seal was captured directly from the rendered official mark after asset downloads failed; it is displayed at 30px on the homepage and resume.
