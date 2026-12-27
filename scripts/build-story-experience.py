"""Build the interactive career reading layer from the public story sources."""
from pathlib import Path
import json,html,re
R=Path(__file__).resolve().parents[1]
p=json.loads((R/'content/profile.json').read_text());d=json.loads((R/'content/story-details.json').read_text());E=html.escape

def actions(st):
 return '<ol class="action-list">'+''.join('<li><h4>'+E(t)+'</h4><p>'+E(copy)+'</p></li>' for t,copy in d[st['id']]['actions'])+'</ol>'
def narrative(st):
 s=d[st['id']]
 return f'<p class="eyebrow">{E(st["company"])} · {E(st["tag"])}</p><h2>{E(st["title"])}</h2><p class="reader-framing">{E(s["framing"])}</p><p class="reader-outcome">{E(st["outcome"])}</p><section><h3>What made this hard</h3><p>{E(s["context"])}</p></section><section><h3>The choice I made</h3><p>{E(s["choice"])}</p></section><section><h3>What I did</h3>{actions(st)}</section><section><h3>What I took from it</h3><p>{E(s["lesson"])}</p></section><div class="story-skills" aria-label="Strengths demonstrated">'+''.join(f'<span>{E(k)}</span>' for k in s['skills'])+f'</div><a class="text-link" href="../stories/{st["id"]}.html">Open full story ↗</a>'

# Add concrete action sections to the standalone pages without repeating the old delivery paragraph.
for st in p['career_stories']:
 f=R/st['detail_page'];s=f.read_text()
 s=re.sub(r'<section class="detail-section" id="delivery">.*?</section>',lambda _: '<section class="detail-section" id="delivery"><h2>What I did</h2>'+actions(st)+'</section>',s,flags=re.S)
 s=s.replace('<nav class="case-jump"','<p class="story-reader-back"><a class="text-link" href="../resume/#'+st['id']+'">Read alongside my career overview ↗</a></p><nav class="case-jump"')
 f.write_text(s)

# A full HTML reading experience: native disclosure works before JavaScript enhances desktop selection.
groups=''
for exp in p['experience']:
 name=exp['organization'];stories=[st for st in p['career_stories'] if st['company']==name]
 logo={'Cake by VPBank':'cake','Fundiin':'fundiin','ZaloPay · VNG':'zalopay'}[name]
 role_line=exp['role'] if '(' in exp['role'] else exp['role']+' · '+exp['period']
 groups+=f'<section class="resume-company"><header><img src="../assets/organizations/{logo}.png" alt="" width="30" height="30"><div><h2>{E(name)}</h2><p>{E(role_line)}</p><p class="company-context">{E(exp.get("context",""))}</p></div></header><ul class="resume-bullets">'
 last_group=None
 for st in stories:
  group=st.get('group') or exp.get('scope','')
  if group!=last_group:
   groups+='<li class="resume-group-heading">'+E(group)+'</li>';last_group=group
  bullet=E(d[st['id']]['bullet'])
  for highlight in d[st['id']].get('highlights',[]):
   bullet=bullet.replace(E(highlight),'<mark class="resume-highlight">'+E(highlight)+'</mark>',1)
  groups+=f'<li><details class="resume-story" id="{st["id"]}"><summary><span>{bullet}</span><span class="read-story-label">Story <span aria-hidden="true">↗</span></span></summary><div class="resume-inline">{narrative(st)}</div></details></li>'
 groups+=''.join('<li class="resume-plain-bullet">'+E(b)+'</li>' for b in exp.get('additional_bullets',[]))
 groups+='</ul></section>'
education=''
for x in p['education']:
 school=E(x['school'])
 if x.get('school_url'):school=f'<a href="{E(x["school_url"])}">{school}</a>'
 reflection=f'<a class="education-reflection" href="{E(x["source_url"])}">{E(x["source_label"])}</a>' if x.get('source_url') else ''
 education+=f'<article><div class="school-identity"><img class="school-logo" src="../{E(x["logo"])}" alt="" width="30" height="30"><h3>{school}</h3></div><p>{E(x["degree"])} · {E(x["graduation"])}</p><p>{E(x["focus"])}</p>{reflection}</article>'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Interactive resume — Hieu Nguyen</title><meta name="description" content="The decisions behind my work in AI products, platforms, and new ventures. Explore the context, actions, and results behind each career bullet."><link rel="icon" href="../assets/favicon.svg"><link rel="stylesheet" href="../styles/main.css"><link rel="stylesheet" href="../styles/career-stories.css"><script src="../scripts/career-stories.js" defer></script></head><body><a class="skip-link" href="#main">Skip to content</a><header class="site-header"><a class="wordmark" href="../index.html" aria-label="Hieu Nguyen home">hieu<span class="wordmark-dot">.</span></a><nav aria-label="Main navigation"><a href="../index.html">Home</a><a href="../index.html#work">Projects</a><a href="https://www.linkedin.com/in/hieu-ng-trung/">LinkedIn ↗</a></nav></header><main id="main" class="resume-main"><header class="resume-heading"><p class="eyebrow">INTERACTIVE RESUME</p><h1>Hieu Nguyen.</h1><p class="resume-position">AI products, platforms, and new ventures.</p><p class="resume-guide">Select a bullet for the context, my actions, and the result.</p></header><div class="resume-layout"><div class="resume-overview">{groups}<section class="resume-education"><h2>Education</h2>{education}</section></div><aside class="story-reader" aria-label="Story behind the selected career bullet"><div class="reader-toolbar"><p class="eyebrow">CAREER STORY</p><button type="button" id="close-story" hidden>Close ×</button></div><div id="reader-content"><div class="reader-empty"><h2>Career stories</h2><p>Select a resume bullet, or start with one of these stories.</p><div class="reader-starters">'''+''.join(f'<button type="button" data-story="{sid}">{E(label)} <span aria-hidden="true">→</span></button>' for sid,label in [('fundiin-lenders','Multi-lender platform'),('fundiin-ml-risk','ML risk screening'),('zalo-payment-conversion','Payment conversion research'),('cake-travel','Travel mini-app')])+'''</div></div></div><p class="reader-status" role="status" aria-live="polite"></p></aside></div></main><footer><a class="wordmark" href="../index.html">hieu<span class="wordmark-dot">.</span></a><p>Hieu Nguyen · Product manager</p><a href="../llms.txt">llms.txt ↗</a></footer></body></html>'''
(R/'resume').mkdir(exist_ok=True);(R/'resume/index.html').write_text(page)
# Shared action typography also styles the full career pages.
for f in list((R/'stories').glob('*.html')):
 s=f.read_text()
 if 'styles/career-stories.css' not in s:
  prefix='' if f.name=='index.html' else '../'
  s=s.replace('</head>',f'<link rel="stylesheet" href="{prefix}styles/career-stories.css"></head>')
 f.write_text(s)
print('Built interactive career overview, homepage contributions, and detailed action narratives.')

# Give changed spacing styles a fresh URL so existing visitors receive the update.
import hashlib
style_version=hashlib.sha256((R/'styles/career-stories.css').read_bytes()).hexdigest()[:10]
for file in [R/'resume/index.html', *list((R/'stories').glob('*.html'))]:
 text=file.read_text()
 text=re.sub(r'(styles/career-stories\.css)(?:\?v=[a-f0-9]+)?',lambda m:m[1]+'?v='+style_version,text)
 file.write_text(text)

journey_version=hashlib.sha256((R/'styles/journey.css').read_bytes()).hexdigest()[:10]
f=R/'index.html';text=f.read_text();text=text.replace('styles/journey.css"','styles/journey.css?v='+journey_version+'"');f.write_text(text)
