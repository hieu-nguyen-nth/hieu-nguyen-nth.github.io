"""Build a quiet personal homepage while preserving the complete career evidence."""
from pathlib import Path
import html,json,re,hashlib
R=Path(__file__).resolve().parents[1];E=html.escape
p=json.loads((R/'content/profile.json').read_text());profile=(R/'profile.md').read_text()
def link(url,text,cls=''):
 return f'<a class="{cls}" href="{E(url)}">{E(text)}</a>'
def version(path):return hashlib.sha256((R/path).read_bytes()).hexdigest()[:10]
career=''
logos={'Cake by VPBank':'cake','Fundiin':'fundiin','ZaloPay · VNG':'zalopay'}
for exp in p['experience']:
 name=exp['organization'];logo=logos[name];rows=''
 for st in [x for x in p['career_stories'] if x['company']==name]:
  result=E(st['home_result'])
  if st.get('emphasize_home'):result=result.replace(E(st['home_highlight']),'<span class="work-key-result">'+E(st['home_highlight'])+'</span>',1)
  rows+=f'<li id="{st["id"]}"><a href="{E(st["detail_page"])}" aria-label="{E(st["home_title"])} at {E(name)}: full story"><span class="work-link-title">{E(st["home_title"])}</span><span class="work-link-result"> · {result}</span></a></li>'
 role=exp.get('role_short',exp['role'])
 career+=f'<article class="work-note" id="company-{logo}"><header><img src="assets/organizations/{logo}.png" width="24" height="24" alt=""><h3>{E(name)}</h3><span class="work-date">{E(exp["period"])}</span></header><p class="work-role">{E(role)}</p><ul class="story-links">{rows}</ul></article>'
project_copy={
 'afield':('Afield','Turns chosen sources into cited briefs and on-demand audio for reading or listening.','Personal proof of concept · live deployment on the way'),
 'spotify-insight-pipeline':('Spotify Insight Pipeline','Turns 244,582 customer reviews into product priorities linked to the original evidence.','Saved analysis · completed subset of a larger dataset'),
 'personal-recruiting-system':('Personal Recruiting System','Coordinates job discovery, company research, and application drafts with Codex skills and Notion.','Public reference implementation · fictional demonstration')}
projects=''
for slug in ['personal-recruiting-system','spotify-insight-pipeline','afield']:
 x=next(x for x in p['projects'] if x['slug']==slug);title,copy,note=project_copy[slug]
 tools=' · '.join(E(t) for t in x['stack'])
 projects+=f'''<article class="personal-project"><div class="project-writing"><h3>{link(x["detail_page"],title)}</h3><p>{E(copy)}</p><p class="project-note">{E(note)}</p><p class="project-stack">{tools}</p><div class="project-links">{link(x["detail_page"],"Read the project")}{link(x["repo"],"Code")}{link(x["demo"],"Dashboard") if x.get("demo") else ""}</div></div><a class="project-snapshot" href="{x["detail_page"]}" aria-label="View {E(title)} project"><img src="{x["image"]}" alt="{E(title+' — '+x['image_note'])}" loading="lazy" width="640" height="380"></a></article>'''
for x in p.get('additional_projects',[]):
 tools=' · '.join(E(t) for t in x['stack'])
 projects+=f'<article class="personal-project project-text-only"><div class="project-writing"><h3>{link(x["repo"],x["title"])}</h3><p>{E(x["summary"])}</p><p class="project-note">{E(x["status"])}</p><p class="project-stack">{tools}</p><div class="project-links">{link(x["repo"],"Read the code & approach")}</div></div></article>'
education=''
for x in p['education']:
 name=E(x.get('short_school',x['school']))
 if x.get('school_url'):name=f'<a href="{E(x["school_url"])}">{name}</a>'
 reflection=link(x['source_url'],x['source_label'],'education-reflection') if x.get('source_url') else ''
 cls='school-note school-codesign' if x.get('education_type') else 'school-note'
 education+=f'<article class="{cls}"><div class="school-identity"><img class="school-logo" src="{E(x["logo"])}" alt="" width="30" height="30"><h3>{name}</h3></div><p class="school-meta">{E(x["degree"])} · {E(x["graduation"])}</p><p class="school-focus">{E(x["focus"])}</p>{reflection}</article>'
theme_button='<button type="button" class="theme-toggle" data-theme-toggle hidden aria-label="Switch to light theme"><span aria-hidden="true" class="theme-symbol">☀</span><span data-theme-label>Light</span></button>'
style_version=version('styles/human.css');theme_version=version('scripts/theme.js')
page=f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hieu Nguyen — Product manager</title><meta name="description" content="I’m Hieu, a product manager and Berkeley Haas MBA student. My work spans AI banking, lending platforms, payments, and new investment and travel products."><meta name="theme-color" content="#1b1a18"><link rel="icon" href="assets/favicon.svg"><link rel="alternate" type="text/markdown" href="profile.md" title="Text profile"><script src="scripts/theme.js?v={theme_version}"></script><link rel="stylesheet" href="styles/human.css?v={style_version}"><script src="scripts/main.js" defer></script></head><body class="personal-home"><a class="skip-link" href="#main">Skip to content</a><header class="personal-header" id="top"><a class="personal-name" href="#top">Hieu Nguyen</a><nav aria-label="Main navigation"><a href="#experience">Work</a><a href="#work">Projects</a><a href="resume/">Resume</a><a href="#contact">Contact</a></nav>{theme_button}</header><div class="profile-tools"><span>Berkeley, California</span><div class="view-toggle" aria-label="Profile format" hidden><button id="human-button" type="button" aria-pressed="true">Human</button><button id="machine-button" type="button" aria-pressed="false">Machine</button></div></div><main id="main" class="personal-main"><div id="human-view"><section class="hello" id="profile" aria-labelledby="hello-heading"><h1 id="hello-heading">Hi, I’m Hieu.</h1><p class="hello-role">Product manager · Berkeley Haas MBA ’28</p>{''.join('<p>'+E(copy)+'</p>' for copy in p['home_intro'])}<div class="hello-links">{link(p['links']['linkedin'],'LinkedIn')}{link(p['links']['github'],'GitHub')}{link(p['links']['blog'],'Substack')}</div></section><section class="personal-section" id="experience"><div class="section-line"><h2>Work</h2>{link('resume/','Full resume')}</div>{career}</section><section class="personal-section" id="work"><div class="section-line"><h2>Things I’m building</h2>{link(p["links"]["github"],"More on GitHub")}</div><div class="project-grid">{projects}</div></section><section class="personal-section" id="education"><h2>Education</h2><div class="school-grid">{education}</div></section><section class="personal-section outside-note" id="beyond"><h2>Outside work</h2><p>I’m into street photography, contemporary art, indie music, and hiking.</p></section><section class="personal-section contact-writing" id="contact"><h2>Let’s talk</h2><p>I’m exploring AI product and platform roles. If the work here overlaps with something you’re building, I’d be glad to compare notes.</p><div class="hello-links">{link(p['links']['linkedin'],'Say hello on LinkedIn')}{link(p['links']['github'],'GitHub')}{link(p['links']['blog'],'Substack')}</div></section></div><section id="machine-view" class="machine-view" hidden><h1>Hieu Nguyen</h1><p class="machine-intro">The same background, as plain text.</p><div class="machine-actions"><button type="button" class="button primary" id="copy-profile">Copy profile</button><a href="profile.md" download>Download Markdown</a><a href="content/profile.json">JSON</a><a href="llms.txt">llms.txt</a></div><p id="copy-status" class="copy-status" role="status" aria-live="polite"></p><pre id="profile-text" tabindex="0">{E(profile)}</pre></section></main><footer class="personal-footer"><span>Hieu Nguyen · Berkeley, California</span><a href="llms.txt">llms.txt</a></footer></body></html>'''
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
