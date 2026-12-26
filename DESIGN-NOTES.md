# Personal reading layout

The current draft follows [Gonza Vasquez](https://gonzavasquez.vercel.app/): a narrow centered column, a first-person introduction, understated navigation, compact work history, and small project entries. It replaces the previous fixed turmeric sidebar, timeline, and employer/result table. Warm graphite and cream reading themes use turmeric only as an accent. The theme preference persists across the homepage, resume, and full stories.

The opening introduces the broader commercial and technical product strengths across three employers, then the personal career/task orchestration system built with Codex skills and Notion. It no longer singles out one Fundiin metric or Afield in the introduction. No portrait, email address, new accomplishment, or decorative software interaction has been invented. The homepage shows all 15 career story links directly; none require nested disclosure. Projects use real previews and distinguish personal proofs of concept, saved analysis, and fictional reference material.

Earlier references remain useful: [Anna Joung](https://annajoung.com/resume/) informs the original-bullet-to-detailed-story interaction, [MJ Kang](https://mj-kang.com/) informs the Human/Machine profile formats, and [Nikhil Devgan](https://www.nikhildevgan.com/) informs the separation of professional experience and project evidence. TypeUI’s kinetic, cypherpunk, and neobrutalism references informed the earlier design exploration; the current draft prioritizes a small personal document over decorative controls.

## Content boundaries

The latest user-supplied resume replaces the earlier career bullets and metrics across every public format. All 15 supplied bullets are preserved verbatim in the resume, with one restrained highlight per bullet. Three new stories cover AI payment adoption, the National Credit Bureau partnership, and PM/partner leadership. The first customer-facing AI roadmap is separate from the 500K-transaction adoption story. New reporting includes 1M MAUs for Risk, 6K+ investment accounts in one month, estimated $100K annual uplift, 20% value-added services revenue growth, tripled QR MAUs, 4× core revenue volume, 30+ remittance team members, and conversion work across 15+ partners with 30+ interviews.

The credit-bureau work retains “contributed to” for the 70% bad-debt reduction; investment revenue remains estimated, and enterprise results describe the portfolio rather than every partner individually. Data Science ownership stays explicit in the ML story. The analytics narrative preserves the user’s goals-first collection and self-service context. New story details are limited to the supplied resume and previously provided context; no award name, press outlet, transaction measurement period, BI vendor, or model-development claim is invented.

Turmeric marks section headings and one important result per career link. Smaller section, employer, project, and story-section spacing reduces scrolling while keeping the reading text at 16–17px. Project summaries and the machine-readable profile use the same updated source material.

## Preview and review

Run `python3 scripts/refresh-local-preview.py` to rebuild all 20 pages and refresh the copy served at `http://127.0.0.1:4173/`. The existing `local.hieu.website-preview` launch job serves that copy independently of this chat. The full static HTML is checked in because GitHub Pages serves the root of `main`. Publish through a reviewed feature-branch pull request; this design round remains a local/review draft until approved.

Browser checks covered desktop work/project entries, all 15 resume story selections, mobile inline stories, tablet project rendering, light/dark persistence across navigation and reload, and the profile copy interaction. No console errors or horizontal overflow were observed in those checks. Local structural checks cover every page’s assets, internal links, IDs, updated bullets, superseded-claim checks, and deterministic rebuild output.
