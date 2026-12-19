"""Build the open, work-led homepage; retain source evidence on the detail pages."""
from pathlib import Path
import html,json,re,hashlib
R=Path(__file__).resolve().parents[1]; E=html.escape
p=json.loads((R/'content/profile.json').read_text()); profile=(R/'profile.md').read_text()
def link(url,text,cls=''):
 return f'<a class="{cls}" href="{E(url)}">{E(text)}</a>'
# Public story evidence is kept in context. Production AI and personal builds are separate.
companies=[
 ('Cake by VPBank','cake','Senior Technical Product Manager','2025–2026',[
 ('cake-ai','AI banking','Led LLM roadmaps and enabled <strong>10+ PMs</strong> to use AI workflows; PM preparation effort <strong>~50% lower</strong>.'),
 ('cake-investment','Investments','Launched digital investment products contributing an <strong>estimated $100K in annual revenue</strong>.'),
 ('cake-travel','Travel','Launched a travel mini-app earning $45K in six months.'),
 ('cake-risk','Risk platform','Gave Risk configurable controls, cutting deployment from days to <strong>about one hour</strong>.')]),
 ('Fundiin','fundiin','Principal / Senior Product Manager','2023–2025',[
 ('fundiin-lenders','Lending platform','Expanded monthly funding capacity <strong>$2M to $20M</strong>; the platform now connects <strong>5+ lenders</strong>.'),
 ('fundiin-qr','QR Pay-Later','Launched from zero: <strong>20K first-month users</strong>, then <strong>50% of loan volume</strong> within eight months.'),
 ('fundiin-core','Core redesign','Led a 25-person team through a redesign supporting <strong>4× loan volume</strong> and <strong>30% lower operating costs</strong>.'),
 ('fundiin-ml-risk','ML risk screening','Partnered with Data Science to <strong>halve manual review</strong> across a <strong>$2M monthly portfolio</strong>.')]),
 ('ZaloPay · VNG','zalopay','Product Manager / Associate PM','2021–2023',[
 ('zalo-apis','Enterprise payments','Led Google, ByteDance, Grab, and Lazada integrations; portfolio results: <strong>+50% ride-hailing transactions</strong>, <strong>+40% payout volume</strong>, <strong>100K users acquired</strong>.'),
 ('zalo-remittance','Remittance','Led a 20-person team to launch cross-border remittance in <strong>six months</strong>.'),
 ('zalo-payment-conversion','Conversion','Combined customer interviews, funnel analysis, and 10 A/B-tested experiments to improve payment conversion <strong>20%</strong>.')])]
career=''
def result_copy(copy):
 copy=re.sub(r'</?strong>', '', copy)
 for phrase in ['six months','eight months','one hour','5+ lenders']:
  copy=copy.replace(phrase,'<span class="keep-together">'+phrase+'</span>')
 return copy
for name,logo,role,period,stories in companies:
 rows=''.join(f'<li id="{sid}"><a class="work-result-link" href="stories/{sid}.html" aria-label="{E(topic)} at {E(name)}: full story"><span class="work-topic">{E(topic)}</span><span class="work-result">{result_copy(copy)}</span></a></li>' for sid,topic,copy in stories)
 career+=f'<article class="employer" id="company-{logo}"><header class="employer-header"><span class="employer-mark"><img src="assets/organizations/{logo}.png" width="30" height="30" alt=""></span><div><h3>{E(name)}</h3><p>{E(role)}</p><span class="employer-date">{E(period)}</span></div></header><ul class="open-stories">{rows}</ul></article>'
projects=''
project_copy={
 'spotify-insight-pipeline':('Spotify Insight Pipeline','Product analytics','Classifies customer reviews and connects product priorities to source evidence. Saved analysis covers 244,582 reviews from a larger dataset.'),
 'afield':('Afield','Research & listening','A personal research companion for scattered reading: choose sources, generate cited briefs, and listen on the commute. Live deployment is on the way.'),
 'personal-recruiting-system':('Personal Recruiting System','Workflow design','Connects discovery, company research, and application preparation through reusable skills. Public reference implementation with a fictional case and human review.')}
for slug in ['spotify-insight-pipeline','afield','personal-recruiting-system']:
 x=next(x for x in p['projects'] if x['slug']==slug);title,category,copy=project_copy[slug]
 tags=' · '.join(E(t) for t in x['stack'])
 projects+=f'''<article class="project-entry"><a class="project-entry-image" href="{x['detail_page']}" aria-label="View {E(title)} project"><img src="{x['image']}" alt="{E(title+' — '+x['image_note'])}" loading="lazy" width="640" height="380"></a><div class="project-entry-copy"><p class="project-kind">{E(category)}</p><h3>{link(x['detail_page'],title)}</h3><p>{E(copy)}</p><p class="project-tools">{tags}</p><div class="project-entry-links">{link(x['detail_page'],'Details')}{link(x['repo'],'Code')}{link(x['demo'],'Dashboard') if x.get('demo') else ''}</div></div></article>'''
schools=''
for i,x in enumerate(p['education']):
 schools+=f'<article class="education-note"><img src="assets/organizations/{"berkeley" if i==0 else "neu"}.png" width="28" height="28" alt=""><div><h3>{"Berkeley Haas" if i==0 else "National Economics University"}</h3><p class="education-meta">{E(x["degree"])} · {E(x["graduation"])}</p><p>{E(x["focus"])}</p></div></article>'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hieu Nguyen — Product manager</title><meta name="description" content="Hieu Nguyen: AI banking, scalable platforms, and new products. The decisions, actions, and results from Cake, Fundiin, and ZaloPay, plus independent projects."><meta name="theme-color" content="#e9b824"><link rel="icon" href="assets/favicon.svg"><link rel="alternate" type="text/markdown" href="profile.md" title="Text profile"><link rel="stylesheet" href="styles/playground.css"><link rel="stylesheet" href="styles/editorial.css"><script src="scripts/main.js" defer></script></head><body class="editorial-home"><a class="skip-link" href="#main">Skip to content</a><div class="portfolio-shell"><aside class="profile-rail" id="top" aria-label="About Hieu"><div class="rail-identity"><span class="identity-monogram" aria-hidden="true">hn<span>•</span></span><h1>Hieu<br> Nguyen.</h1><p class="rail-role">Product manager</p><p class="rail-location">Berkeley, California<br>Berkeley Haas MBA ’28</p></div><nav class="rail-nav" aria-label="Main navigation"><a href="#profile">Profile</a><a href="#experience">Experience</a><a href="#work">Projects</a><a href="resume/">Interactive resume</a></nav><div class="rail-bottom"><div class="rail-socials">{link(p['links']['linkedin'],'LinkedIn')}{link(p['links']['github'],'GitHub')}{link(p['links']['blog'],'Substack')}</div><div class="view-toggle" aria-label="Profile format" hidden><button id="human-button" type="button" aria-pressed="true">Human</button><button id="machine-button" type="button" aria-pressed="false">Machine</button></div></div></aside><main id="main"><div id="human-view"><section id="profile" class="profile-introduction"><p class="section-label">Profile</p><h2>AI products, platforms,<br>and new ventures.</h2><div class="profile-paragraphs"><p>I’ve taken products from customer research through launch, while building the infrastructure behind them: AI banking at Cake, lending platforms at Fundiin, and enterprise payments at ZaloPay. My work also includes new investment and travel businesses.</p><p>I’m pursuing an MBA at Berkeley Haas and building independent tools for research, product analytics, and recruiting workflows.</p></div><div class="career-map" aria-label="Career timeline"><span><img src="assets/organizations/zalopay.png" width="23" height="23" alt=""><b>ZaloPay</b><small>2021–2023</small></span><i aria-hidden="true"></i><span><img src="assets/organizations/fundiin.png" width="23" height="23" alt=""><b>Fundiin</b><small>2023–2025</small></span><i aria-hidden="true"></i><span><img src="assets/organizations/cake.png" width="23" height="23" alt=""><b>Cake</b><small>2025–2026</small></span><i aria-hidden="true"></i><span><img src="assets/organizations/berkeley.png" width="23" height="23" alt=""><b>Berkeley Haas</b><small>MBA ’28</small></span></div></section><section id="experience" class="experience-ledger"><header class="editorial-section-header"><h2>Experience</h2>{link('resume/','Interactive resume')}</header>{career}</section><section class="education-ledger" aria-labelledby="education-heading"><header class="editorial-section-header"><h2 id="education-heading">Education</h2></header><div class="education-notes">{schools}</div></section><section id="work" class="project-ledger"><header class="editorial-section-header"><h2>Independent projects</h2></header><div class="compact-projects">{projects}</div></section><section id="beyond" class="personal-note"><div class="personal-copy"><h2>Outside work</h2><p>Street photography, contemporary art, <span class="keep-together">indie music and hiking.</span></p></div><div class="personal-drawing" aria-hidden="true"><svg viewBox="0 0 48 48"><rect x="5" y="13" width="38" height="28" rx="2"/><path d="M13 13V7h15v6"/><circle cx="24" cy="27" r="9"/></svg><svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="5"/><path d="M13 14a15 15 0 0 1 22 0M10 18a18 18 0 0 1 28 0"/></svg><svg viewBox="0 0 48 48"><path d="m3 40 15-29 14 23 5-9 8 15zM13 21l5 4 5-5"/></svg></div></section><section id="contact" class="contact-note"><h2>Connect</h2><p>I’ve launched investment and travel products, expanded funding capacity 10×, and helped product teams use AI. I’m exploring AI product and platform roles that need that combination of customer insight, technical depth, and commercial delivery.</p><div>{link(p['links']['linkedin'],'LinkedIn')}{link(p['links']['blog'],'Substack')}{link(p['links']['github'],'GitHub')}</div></section></div><section id="machine-view" class="machine-view" hidden><h2>Hieu Nguyen — text profile</h2><div class="machine-actions"><button class="button primary" id="copy-profile" type="button">Copy profile</button><a class="text-link" href="profile.md" download>Download Markdown</a><a class="text-link" href="content/profile.json">View JSON</a></div><p id="copy-status" role="status" class="copy-status" aria-live="polite"></p><pre id="profile-text" tabindex="0">{E(profile)}</pre></section><footer class="editorial-footer"><span>Hieu Nguyen</span><a href="llms.txt">llms.txt</a></footer></main></div></body></html>'''
(R/'index.html').write_text(page)
# Details retain their evidence and interactions, with the same visual language.
for f in [*list((R/'projects').glob('*.html')),*list((R/'stories').glob('*.html')),R/'resume/index.html']:
 s=f.read_text();s=re.sub(r'<link rel="stylesheet" href="../styles/playground.css[^\"]*">','',s)
 s=s.replace('</head>','<link rel="stylesheet" href="../styles/playground.css"></head>')
 s=s.replace('Each blue marker opens the story behind a result.','Choose a result to read the story behind it.')
 # Directional glyphs are unnecessary in the navigation; keep actual narrative punctuation.
 s=re.sub(r'(<a\b[^>]*>)(.*?)(</a>)',lambda m:m[1]+re.sub(r'[↗→←]','',m[2])+m[3],s,flags=re.S)
 s=s.replace('<span aria-hidden="true">↗</span>','').replace('<span aria-hidden="true">→</span>','').replace('<span class="reader-symbol" aria-hidden="true">↗</span>','<span class="reader-symbol" aria-hidden="true">✳</span>')
 s=s.replace('content="#f7f8fc"','content="#e9b824"')
 f.write_text(s)
version=hashlib.sha256((R/'styles/playground.css').read_bytes()).hexdigest()[:10]
for f in [R/'index.html',*list((R/'projects').glob('*.html')),*list((R/'stories').glob('*.html')),R/'resume/index.html']:
 s=f.read_text().replace('styles/playground.css"',f'styles/playground.css?v={version}"');f.write_text(s)
print('Built open editorial homepage and unified detail-page theme (local only).')
version=hashlib.sha256((R/'styles/editorial.css').read_bytes()).hexdigest()[:10]
f=R/'index.html';f.write_text(f.read_text().replace('styles/editorial.css"',f'styles/editorial.css?v={version}"'))
