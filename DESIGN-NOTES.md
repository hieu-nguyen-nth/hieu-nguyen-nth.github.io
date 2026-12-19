# Local homepage revision: visible work and a profile rail

The homepage now uses a fixed turmeric profile rail and an open reading column. The personal introduction leads into a compact employer index for Cake, Fundiin, and ZaloPay. A narrow identity column anchors each employer; short rows show the work area and result. Each row links directly to its full story. Long action narratives stay on the story pages and interactive resume. The focus selector, decorative slogans, fake software-window controls, oversized section headlines, and repeated overview cards have been removed.

## Reference review

- [MJ Kang](https://mj-kang.com/): persistent personal identity, clear document hierarchy, and Human/Machine formats. Adapted into the profile rail, direct navigation, and visible reading column.
- [Anna Joung](https://annajoung.com/) and [resume](https://annajoung.com/resume/): specific contributions and outcomes. Our homepage keeps the career descriptions open rather than hiding them behind disclosures.
- [Nikhil Devgan](https://www.nikhildevgan.com/): connected professional journey and real project imagery. A compact chronological map connects the employers and MBA; project previews remain separate from employment.
- Earlier [Cypherpunk](https://www.typeui.sh/design-skills/cypherpunk), [Kinetic](https://www.typeui.sh/design-skills/kinetic), and [Neobrutalism](https://www.typeui.sh/design-skills/neobrutalism) references inform the turmeric accent and occasional mono label. The content structure takes priority over decorative controls.

## Copy review

- Removed “Hands-on by choice,” “Curious by nature,” “Commercial by experience,” “Where I’ve built,” and other template slogans.
- Cake supplies the professional AI example. Fundiin’s ML example states the Data Science ownership boundary. Afield is a separate research/listening project, not the evidence for professional AI work.
- Career copy was checked against `content/story-details.json` and `content/profile.json`. It distinguishes shipped transfer parsing from voice prototypes, PM preparation effort from engineering throughput, estimated investment revenue from booked revenue, and rejection-case coverage from model precision.
- Original resume bullets remain intact. Resume instructions and page footers use plain, descriptive language.
- The homepage keeps all 11 career links in brief result rows, without tabs or expansions.
- Projects use a bounded three-column shelf on large screens and thumbnail/text rows on narrower screens. Descriptions are shorter; the wider illustrated project essays have been removed.

## Local rebuild

Run `python3 scripts/refresh-local-preview.py` to regenerate the source pages and refresh the copy served at `http://127.0.0.1:4173/`. The local preview runs independently through the `local.hieu.website-preview` launch job. Stop it with `launchctl remove local.hieu.website-preview` when finished.

Publication uses a feature-branch pull request into `main`, which GitHub Pages serves directly. The user approved production publication after the layout review.

Final layout review: split the resume introduction into two short semantic lines, added balanced heading/short-copy wrapping, reduced narrow-screen project title sizes, and prevented isolated mobile navigation items. All 16 pages were checked at desktop, tablet, and mobile widths, along with the resume reader and Human/Machine profile-copy flow.


## Follow-up polish and analytics story

Timeline labels share centered, equally spaced stops. Homepage result text uses regular weight, with only the section hierarchy emphasized. Short time phrases stay together, the travel summary is shorter, and Cake’s public role omits the internal L5 grade. The interests section places its text beside three equal SVG boxes with consistent gaps, rather than spanning the entire content width. Contact copy describes the combination of customer research, technical product design, partner integration, and launching products.

The Fundiin self-service analytics bullet now has its own resume-reader narrative and full page. The original 40% bullet is unchanged. Its narrative uses the user's supplied context: goals before collection, ad hoc operational logging, event/cohort conventions, engineering implementation, SQL dashboards, manual Excel analysis, developer-dependent access, and team guidance. No BI vendor, new measurement window, or experiment is introduced. The homepage remains an 11-result overview; the resume contains 12 expandable career stories.
