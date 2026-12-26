"""Build a quiet personal homepage while preserving the complete career evidence."""
from pathlib import Path
import html,json,re,hashlib
R=Path(__file__).resolve().parents[1];E=html.escape
p=json.loads((R/'content/profile.json').read_text());profile=(R/'profile.md').read_text()
def link(url,text,cls=''):
 return f'<a class="{cls}" href="{E(url)}">{E(text)}</a>'
def version(path):return hashlib.sha256((R/path).read_bytes()).hexdigest()[:10]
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

snapshots={
 'cake-ai':('AI banking & PM tools','10+ PMs enabled; ~50% less preparation effort'),
 'cake-investment':('Investment launch','estimated $100K annual revenue'),
 'cake-travel':('Travel mini-app','$45K revenue in six months'),
 'cake-risk':('Risk controls','deploy changes in about one hour'),
 'fundiin-lenders':('Multi-lender platform','$2M to $20M monthly funding capacity'),
 'fundiin-qr':('QR Pay-Later','20K first-month users; 50% loan volume in eight months'),
 'fundiin-core':('Core redesign','4× volume and 30% lower operating costs'),
 'fundiin-ml-risk':('ML risk screening','manual-review workload cut 50%'),
 'fundiin-analytics':('Self-serve analytics','product decision-making time cut 40%'),
 'zalo-apis':('Enterprise APIs','Google, ByteDance, Grab & Lazada'),
 'zalo-remittance':('Cross-border remittance','launched in six months'),
 'zalo-payment-conversion':('Payment conversion','+20% through research and experiments')}
career=''
for name,logo,role,period,items in companies:
 stories=[sid for sid,_,_ in items]
 if logo=='fundiin':stories.append('fundiin-analytics')
 rows=''
 for sid in stories:
  title,result=snapshots[sid]
  rows+=f'<li id="{sid}"><a href="stories/{sid}.html" aria-label="{E(title)} at {E(name)}: full story"><span class="work-link-title">{E(title)}</span><span class="work-link-result"> · {E(result)}</span></a></li>'
 career+=f'<article class="work-note" id="company-{logo}"><header><img src="assets/organizations/{logo}.png" width="24" height="24" alt=""><h3>{E(name)}</h3><span class="work-date">{E(period)}</span></header><p class="work-role">{E(role)}</p><ul class="story-links">{rows}</ul></article>'
project_copy={
 'afield':('Afield','A research companion for the reading I keep saving. Choose sources, create a cited brief, then read or listen.','Personal proof of concept · live deployment on the way'),
 'spotify-insight-pipeline':('Spotify Insight Pipeline','From customer reviews to product priorities, with source evidence you can inspect.','244,582 classified reviews · completed subset of a larger dataset'),
 'personal-recruiting-system':('Personal Recruiting System','Connects job discovery, company research, and application preparation through reusable skills.','Public reference implementation · fictional demonstration')}
projects=''
for slug in ['afield','spotify-insight-pipeline','personal-recruiting-system']:
 x=next(x for x in p['projects'] if x['slug']==slug);title,copy,note=project_copy[slug]
 tools=' · '.join(E(t) for t in x['stack'])
 projects+=f'''<article class="personal-project"><div class="project-writing"><h3>{link(x["detail_page"],title)}</h3><p>{E(copy)}</p><p class="project-note">{E(note)}</p><p class="project-stack">{tools}</p><div class="project-links">{link(x["detail_page"],"Read the project")}{link(x["repo"],"Code")}{link(x["demo"],"Dashboard") if x.get("demo") else ""}</div></div><a class="project-snapshot" href="{x["detail_page"]}" aria-label="View {E(title)} project"><img src="{x["image"]}" alt="{E(title+' — '+x['image_note'])}" loading="lazy" width="640" height="380"></a></article>'''
education=''
for i,x in enumerate(p['education']):
 education+=f'<article class="school-note"><h3>{"Berkeley Haas" if i==0 else "National Economics University"}</h3><p class="school-meta">{E(x["degree"])} · {E(x["graduation"])}</p><p>{E(x["focus"])}</p></article>'
theme_button='<button type="button" class="theme-toggle" data-theme-toggle hidden aria-label="Switch to light theme"><span aria-hidden="true" class="theme-symbol">☀</span><span data-theme-label>Light</span></button>'
style_version=version('styles/human.css');theme_version=version('scripts/theme.js')
page=f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hieu Nguyen — Product manager</title><meta name="description" content="I’m Hieu, a product manager and Berkeley Haas MBA student. My work spans AI banking, lending platforms, payments, and new investment and travel products."><meta name="theme-color" content="#1b1a18"><link rel="icon" href="assets/favicon.svg"><link rel="alternate" type="text/markdown" href="profile.md" title="Text profile"><script src="scripts/theme.js?v={theme_version}"></script><link rel="stylesheet" href="styles/human.css?v={style_version}"><script src="scripts/main.js" defer></script></head><body class="personal-home"><a class="skip-link" href="#main">Skip to content</a><header class="personal-header" id="top"><a class="personal-name" href="#top">Hieu Nguyen</a><nav aria-label="Main navigation"><a href="#experience">Work</a><a href="#work">Projects</a><a href="resume/">Resume</a><a href="#contact">Contact</a></nav>{theme_button}</header><div class="profile-tools"><span>Berkeley, California</span><div class="view-toggle" aria-label="Profile format" hidden><button id="human-button" type="button" aria-pressed="true">Human</button><button id="machine-button" type="button" aria-pressed="false">Machine</button></div></div><main id="main" class="personal-main"><div id="human-view"><section class="hello" id="profile" aria-labelledby="hello-heading"><h1 id="hello-heading">Hi, I’m Hieu.</h1><p class="hello-role">Product manager · Berkeley Haas MBA ’28</p><p>I’m at Berkeley Haas for my MBA. Before that, I worked on AI banking at Cake, lending platforms at Fundiin, and payments at ZaloPay, alongside new investment and travel launches.</p><p>At Fundiin, growth was running into a funding limit. I led the platform that connected more lenders and expanded monthly funding capacity from $2M to $20M.</p><p>These days I also build my own tools. Afield started with reading scattered across newsletters, blogs, and email—and a 45-minute trip across the Bay when I could listen instead.</p><div class="hello-links">{link(p['links']['linkedin'],'LinkedIn')}{link(p['links']['github'],'GitHub')}{link(p['links']['blog'],'Substack')}</div></section><section class="personal-section" id="experience"><div class="section-line"><h2>Work</h2>{link('resume/','Full resume')}</div>{career}</section><section class="personal-section" id="work"><h2>Things I’m building</h2>{projects}</section><section class="personal-section" id="education"><h2>Education</h2>{education}</section><section class="personal-section outside-note" id="beyond"><h2>Outside work</h2><p>I’m into street photography, contemporary art, indie music, and hiking.</p></section><section class="personal-section contact-writing" id="contact"><h2>Let’s talk</h2><p>I’m exploring AI product and platform roles. If the work here overlaps with something you’re building, I’d be glad to compare notes.</p><div class="hello-links">{link(p['links']['linkedin'],'Say hello on LinkedIn')}{link(p['links']['github'],'GitHub')}{link(p['links']['blog'],'Substack')}</div></section></div><section id="machine-view" class="machine-view" hidden><h1>Hieu Nguyen</h1><p class="machine-intro">The same background, as plain text.</p><div class="machine-actions"><button type="button" class="button primary" id="copy-profile">Copy profile</button><a href="profile.md" download>Download Markdown</a><a href="content/profile.json">JSON</a><a href="llms.txt">llms.txt</a></div><p id="copy-status" class="copy-status" role="status" aria-live="polite"></p><pre id="profile-text" tabindex="0">{E(profile)}</pre></section></main><footer class="personal-footer"><span>Hieu Nguyen · Berkeley, California</span><a href="llms.txt">llms.txt</a></footer></body></html>'''
(R/'index.html').write_text(page)
# Shared reading style extends to the complete case studies and interactive resume.
for f in [*list((R/'projects').glob('*.html')),*list((R/'stories').glob('*.html')),R/'resume/index.html']:
 s=f.read_text()
 s=re.sub(r'<link rel="stylesheet" href="../styles/human.css[^"]*">','',s)
 s=re.sub(r'<script src="../scripts/theme.js[^"]*"></script>','',s)
 s=s.replace('<html lang="en">','<html lang="en" data-theme="dark">')
 s=s.replace('<meta name="theme-color" content="#f7f8fc">','<meta name="theme-color" content="#1b1a18">')
 if 'name="theme-color"' not in s:s=s.replace('</head>','<meta name="theme-color" content="#1b1a18"></head>')
 s=s.replace('</head>',f'<script src="../scripts/theme.js?v={theme_version}"></script><link rel="stylesheet" href="../styles/human.css?v={style_version}"></head>')
 s=re.sub(r'<button[^>]*data-theme-toggle.*?</button>','',s,flags=re.S)
 s=s.replace('</nav></header>',f'</nav>{theme_button}</header>',1)
 s=re.sub(r'(<a class="wordmark"[^>]*>).*?(</a>)',lambda m:m[1]+'Hieu Nguyen'+m[2],s)
 s=s.replace('Each blue marker opens the story behind a result.','Select a result to read the full story.')
 s=re.sub(r'(<a\b[^>]*>)(.*?)(</a>)',lambda m:m[1]+re.sub(r'[↗→←]','',m[2])+m[3],s,flags=re.S)
 s=s.replace('<span aria-hidden="true">↗</span>','').replace('<span aria-hidden="true">→</span>','')
 for label in ['INTERACTIVE RESUME','INDEPENDENT PROJECT','CAREER STORY','SYSTEM FLOW','PRODUCT &amp; SYSTEM DECISIONS','THE PRODUCT LOGIC']:
  s=s.replace(label,label.lower().capitalize())
 f.write_text(s)
print('Built personal homepage, shared reading theme, and preserved full career stories.')
