# Personal reading layout

The current draft follows [Gonza Vasquez](https://gonzavasquez.vercel.app/): a narrow centered column, a first-person introduction, understated navigation, compact work history, and small project entries. It replaces the previous fixed turmeric sidebar, timeline, and employer/result table. Warm graphite and cream reading themes use turmeric only as an accent. The theme preference persists across the homepage, resume, and full stories.

The opening uses specific personal context: the Fundiin funding constraint and the scattered reading and Bay commute behind Afield. No portrait, email address, new accomplishment, or decorative software interaction has been invented. The homepage shows all 12 career story links directly; none require nested disclosure. Projects use real previews and distinguish personal proofs of concept, saved analysis, and fictional reference material.

Earlier references remain useful: [Anna Joung](https://annajoung.com/resume/) informs the original-bullet-to-detailed-story interaction, [MJ Kang](https://mj-kang.com/) informs the Human/Machine profile formats, and [Nikhil Devgan](https://www.nikhildevgan.com/) informs the separation of professional experience and project evidence. TypeUI’s kinetic, cypherpunk, and neobrutalism references informed the earlier design exploration; the current draft prioritizes a small personal document over decorative controls.

## Content boundaries

Original resume bullets remain intact. Cake is the professional AI example; voice prototypes remain distinct from shipped text/image parsing, and PM preparation effort remains distinct from engineering throughput. Investment revenue is qualified as estimated. Fundiin’s ML narrative preserves Data Science ownership. The analytics story preserves the original 40% decision-time claim and the user-provided context: goals before collection, event/cohort conventions, engineering implementation, SQL dashboards, manual Excel analysis, and developer-dependent access. No new BI vendor or measurement method has been added.

## Preview and review

Run `python3 scripts/refresh-local-preview.py` to rebuild all 17 pages and refresh the copy served at `http://127.0.0.1:4173/`. The existing `local.hieu.website-preview` launch job serves that copy independently of this chat. The full static HTML is checked in because GitHub Pages serves the root of `main`. Publish through a reviewed feature-branch pull request; this design round remains a local/review draft until approved.

Browser checks covered desktop work/project entries, all 12 resume story selections, mobile inline stories, tablet project rendering, light/dark persistence across navigation and reload, and the profile copy interaction. No console errors or horizontal overflow were observed in those checks. Local structural checks cover every page’s assets, internal links, IDs, original bullets, and deterministic rebuild output.
