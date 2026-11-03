from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1] / 'dist'
SECTIONS = [
    ('about', 'About me', 'The person behind the code.', 'person'),
    ('experience', 'Experience', 'Where I’ve built and learned.', 'case'),
    ('education', 'Education', 'My foundation and what’s next.', 'book'),
    ('projects', 'Projects', 'Ideas brought to life.', 'code'),
    ('community', 'Community', 'Growing alongside others.', 'people'),
    ('contact', 'Contact', 'A good conversation starts here.', 'mail'),
]
PATHS = {
    'person': 'M9 3h6v2h2v8h-2v2H9v-2H7V5h2z M5 19h2v-2h10v2h2v3H5z',
    'case': 'M8 4h8v4h5v12H3V8h5z M10 6v2h4V6z M3 12h18 M10 12v4h4v-4',
    'book': 'M3 4h7l2 2 2-2h7v16h-7l-2 2-2-2H3z M12 6v16 M6 8h3 M15 8h3 M6 12h3 M15 12h3',
    'code': 'M8 6l-6 6 6 6 M16 6l6 6-6 6 M14 3l-4 18',
    'people': 'M3 5h6v7H3z M15 5h6v7h-6z M1 21v-6h10v6 M13 21v-6h10v6',
    'mail': 'M2 5h20v14H2z M2 5l10 8L22 5',
}

def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="miter" aria-hidden="true"><path d="{PATHS[name]}"/></svg>'

def cup():
    return '<svg class="cup" viewBox="0 0 48 52" shape-rendering="crispEdges" aria-hidden="true"><path fill="#8ca66d" d="M4 14h32v28H4zM36 18h8v16h-8z"/><path fill="#f7f8ef" d="M8 18h24v20H8zM36 22h4v8h-4z"/><path fill="#b7c99b" d="M8 18h24v8H8z"/><path fill="#526b3d" d="M12 28h4v4h-4zM24 28h4v4h-4zM16 34h8v4h-8z"/><path fill="#c4d2ae" d="M12 2h4v8h-4zM24 0h4v8h-4z"/></svg>'

def head(title, description):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(description, quote=True)}"><meta name="theme-color" content="#f7f8ef"><title>{escape(title)} · Sloan Howard</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath fill='%238ca66d' d='M4 8h20v20H4zM24 12h6v12h-6z'/%3E%3Cpath fill='%23f7f8ef' d='M8 12h12v8H8z'/%3E%3C/svg%3E"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Lora:wght@400;500&display=swap" rel="stylesheet"><link rel="stylesheet" href="minimal.css"><link rel="stylesheet" href="layout.css"></head>'''

def header(current=''):
    more = ''
    for slug, title, *_rest in SECTIONS:
        if slug in ('about', 'contact'): continue
        active = ' aria-current="page"' if current == slug else ''
        more += f'<a href="{slug}.html"{active}>{title}<span aria-hidden="true">↗</span></a>'
    def active(slug): return ' aria-current="page"' if current == slug else ''
    return f'''<a class="skip" href="#main">Skip to content</a><header class="topbar"><a class="home-brand" href="index.html" aria-label="Sloan Howard welcome screen">{cup()}<span>Sloan Howard</span></a><nav class="topnav" aria-label="Main navigation"><a href="portfolio.html"{active('hub')}>Explore</a><a href="about.html"{active('about')}>About me</a><details class="more-nav"><summary>More <span aria-hidden="true">⌄</span></summary><div class="nav-menu">{more}</div></details></nav><a class="hello-link" href="contact.html"{active('contact')}>Say hello <span aria-hidden="true">↗</span></a></header>'''

def profile():
    return f'''<aside class="profile-card" aria-label="A little about Sloan"><div class="profile-heading"><span class="profile-label">A LITTLE ABOUT THE BUILDER</span><span class="profile-spark" aria-hidden="true">✧</span></div><div class="profile-cup">{cup()}</div><h2>Sloan Howard</h2><p class="profile-meta">Computer science<br>University of Michigan · Class of 2026</p><p class="profile-history">Previously at <a href="experience.html">Microsoft & Genentech ↗</a></p><div class="profile-bottom"><span class="status-pixel" aria-hidden="true"></span> Rooted in curiosity. Always growing.</div></aside>'''

def footer():
    return '<footer class="site-footer"><div><p>A little code. A lot of curiosity.</p><span>Sloan Howard © 2026</span></div><nav aria-label="Social links"><a href="mailto:howardsl@umich.edu">Email ↗</a><a href="https://linkedin.com/in/sloan-howard" target="_blank" rel="noopener">LinkedIn ↗</a><a href="resume.pdf" target="_blank" rel="noopener">Résumé ↗</a></nav></footer>'

def page(slug, title, lead, body):
    pos = next(i for i, s in enumerate(SECTIONS) if s[0] == slug)
    next_slug, next_title, *_ = SECTIONS[(pos + 1) % len(SECTIONS)]
    doc = head(title, lead) + '<body>' + header(slug)
    doc += f'''<main id="main" class="detail-page"><a class="back" href="portfolio.html">← All sections</a><div class="page-intro"><p class="eyebrow">Sloan’s World / {pos+1:02d}</p><h1>{title}</h1><p class="lead">{lead}</p></div>{body}<div class="page-bottom"><a href="portfolio.html">← Back to explore</a><a href="{next_slug}.html">Next: {next_title} →</a></div></main>'''
    (ROOT / f'{slug}.html').write_text(doc + footer() + '</body></html>')

welcome = head("Sloan's World", 'A little code. A lot of curiosity. Welcome to Sloan Howard’s matcha-colored world.')
welcome += f'''<body class="welcome-body">{header("welcome")}<main id="main" class="welcome"><div class="welcome-layout"><div class="welcome-center"><p class="eyebrow">A LITTLE CORNER OF THE INTERNET</p><h1>Sloan&#39;s World</h1><p class="welcome-description">I like to build things that help people</p><p class="welcome-intro">Hi, I’m Sloan—a computer science student at the University of Michigan. Welcome to my corner of the internet, where curiosity becomes code and ideas become something useful.</p><a class="enter-button" href="portfolio.html"><span aria-hidden="true">▸</span> Enter my world</a></div>{profile()}</div><div class="welcome-footer"><span>ROOTED IN CURIOSITY.</span><a href="mailto:howardsl@umich.edu">SAY HELLO ↗</a></div></main></body></html>'''
(ROOT / 'index.html').write_text(welcome)

hub = head('Explore', 'Get to know Sloan Howard. Explore experience, education, projects, community, and more.') + '<body>' + header('hub')
hub += f'<main id="main" class="hub"><div class="hub-hero"><div class="hub-intro"><p class="eyebrow">Welcome in, I’m Sloan.</p><h1>Sloan&#39;s World</h1><p class="lead hub-subtitle">I like to build things that help people</p><p class="hub-description">A little about me, the work I’ve done, and the things I’m learning along the way. Pick a place to start.</p></div>{profile()}</div><div class="section-heading"><h2>A few places to explore</h2><span>Choose your own path ↘</span></div><div class="section-grid">'
for i, (slug, title, desc, symbol) in enumerate(SECTIONS):
    hub += f'<a class="section-card" href="{slug}.html"><div class="card-top"><span class="card-icon">{icon(symbol)}</span><span class="card-number">0{i+1}</span></div><h2>{title}</h2><p>{desc}</p><span class="card-arrow" aria-hidden="true">↗</span></a>'
hub += '</div><p class="hub-note"><span class="status-pixel" aria-hidden="true"></span> Based in Ann Arbor · University of Michigan, Class of 2026</p></main>' + footer() + '</body></html>'
(ROOT / 'portfolio.html').write_text(hub)

page('about', 'About me', 'Curiosity is my starting point.', '''<div class="prose"><p class="opening">I’m Sloan, a computer science student at the University of Michigan who loves turning complex problems into useful, human-centered experiences.</p><p>From building features for the Microsoft Store to exploring bias in healthcare AI at Genentech, I’m drawn to work that makes a difference in people’s lives. I bring engineering, product thinking, and curiosity to what I build.</p><p>Beyond the code, I enjoy boxing, soccer, and helping build community through ColorStack and NSBE. I speak Spanish proficiently and conversational French.</p></div><section class="quiet-panel"><h2>My toolkit</h2><p>Tools I’ve used across engineering and research.</p><div class="tags"><span>C++</span><span>Python</span><span>C#</span><span>XAML</span><span>JavaScript</span><span>TypeScript</span><span>React</span><span>HTML & CSS</span><span>Linux</span><span>GitHub Copilot</span></div></section>''')

def item(kicker, title, role, summary, paragraphs, tags=''):
    return f'''<details class="entry"><summary><span class="entry-kicker">{kicker}</span><h2>{title}</h2><span class="entry-role">{role}</span><span class="entry-summary">{summary}</span><span class="entry-toggle"><span class="when-closed">Read more +</span><span class="when-open">Show less −</span></span></summary><div class="entry-content">{''.join(f'<p>{p}</p>' for p in paragraphs)}{f'<div class="tags">{tags}</div>' if tags else ''}</div></details>'''

exp = '<div class="entry-list">'
exp += item('MAY–AUG 2025 · REDMOND, WA', 'Microsoft', 'Software Engineering Intern · Microsoft Store App Team', 'Making multiple-app installations easier on Windows.', ['Built a new Microsoft Store feature to streamline multiple-app installations, addressing a key user pain point.', 'Used usage data and performance metrics to guide development. Defined an experimentation plan and added telemetry to measure engagement for a rollout targeting 20% of Store users.'])
exp += item('MAY–AUG 2024 · REDMOND, WA', 'Microsoft', 'Software Engineering & Product Management Intern', 'Improving the online games shopping experience.', ['Developed a new frontend and backend using C# and XAML for the Microsoft Online Store games section.', 'Used quantitative metrics and qualitative user feedback to inform improvements to the user experience.'])
exp += item('JUN–AUG 2023 · REMOTE', 'Genentech', 'AI Research Fellow', 'Investigating skin-type bias in healthcare AI.', ['Authored “Identifying Bias in AI Through Healthcare Data Set Assessment,” examining skin-type bias in clinical image-based AI models for skin cancer diagnosis.', 'Developed and evaluated a CNN image classifier using transfer learning, Python, and machine learning libraries. Assessed performance using AUC-ROC curves and confusion matrices.'])
page('experience', 'Experience', 'Places I’ve built, contributed, and grown.', exp + '</div>')

page('education', 'Education', 'A foundation for the things I want to build.', '''<section class="education-card"><p class="entry-kicker">ANN ARBOR, MI · EXPECTED DECEMBER 2026</p><h2>University of Michigan</h2><p class="degree">Bachelor of Science in Computer Science</p><span class="education-mark" aria-hidden="true">M</span></section><section class="content-section"><h2>What I’m learning</h2><p>A mix of foundational computer science and applied engineering.</p><ul class="course-list"><li>Applied Agentic Software Engineering</li><li>Artificial Intelligence</li><li>Web Systems</li><li>Software Engineering</li><li>Computer Organization</li><li>Data Structures & Algorithms</li><li>Linear Algebra</li><li>Discrete Math</li></ul></section><section class="content-section"><h2>Awards & recognition</h2><ul class="simple-list"><li><span>Microsoft Global Intern Hackathon</span><small>Podium winner · Environmental Sustainability Challenge</small></li><li><span>Deloitte Foundation Scholarship</span></li><li><span>Genentech Research Fellowship</span></li><li><span>Motorola Solutions Scholarship</span></li><li><span>Chevron Future Scholars Scholarship</span></li></ul></section>''')

projects = '<div class="entry-list">'
projects += item('JUL 2025 · SUSTAINABILITY', 'Greenlens', 'Interactive environmental advocacy web app', 'Making environmental risks visible and advocacy more accessible.', ['Collaborated with fellow Microsoft interns on an interactive, color-coded map highlighting environmental risks and dangers.', 'Our team earned 3rd place among 20 international teams in the Environmental Sustainability Challenge at Microsoft’s inaugural Global Intern Hackathon.'])
projects += item('JAN–APR 2025 · AI & FRONTEND', 'Minecraft Clip Summarizer', 'AI-powered gameplay summarizer', 'Turning gameplay footage into bite-sized summaries.', ['Led frontend development with HTML and CSS to create a user-friendly web app that summarizes Minecraft gameplay.', 'Collaborated with fellow engineering students to integrate Transformers and Video LLaVA models into the application.'])
page('projects', 'Projects', 'A few ideas I’ve helped bring to life.', projects + '</div><p class="aside-note">Curious about the details? <a href="mailto:howardsl@umich.edu">Let’s talk ↗</a></p>')

community = '<div class="entry-list">'
community += item('AUG 2025–MAY 2026 · UNIVERSITY OF MICHIGAN', 'ColorStack', 'Vice President', 'Creating space for people to connect and grow.', ['Oversaw standing committee operations and managed communications as a primary contact.', 'Served as a representative to faculty members and external organizations.'])
community += item('SEP 2024–MAY 2025 · ANN ARBOR, MI', 'NSBE', 'Professional Development Committee', 'Helping peers take their next professional step.', ['Reviewed members’ résumés and provided detailed feedback to help them stand out.', 'Contributed to organizing events that connected members with industry leaders.'])
community += item('JAN 2024–MAY 2026 · WASHINGTON, D.C.', 'Management Leadership for Tomorrow', 'Career Prep Fellow', 'Growing technical and leadership skills alongside a community.', ['Accepted into a selective 18-month professional development program for high-achieving diverse talent.', 'Completed skill-building assignments and attended conferences hosted by industry leaders.'])
page('community', 'Community', 'Good things happen when we grow together.', community + '</div>')

page('contact', 'Say hello', 'There’s always room for a good conversation.', '''<div class="prose"><p class="opening">A new idea, an interesting opportunity, or just a hello. I’d love to hear from you.</p></div><div class="contact-links"><a class="contact-card" href="mailto:howardsl@umich.edu"><span class="card-icon">'''+icon('mail')+'''</span><span><strong>Email me</strong><small>howardsl@umich.edu</small></span><span class="link-arrow" aria-hidden="true">↗</span></a><a class="contact-card" href="https://linkedin.com/in/sloan-howard" target="_blank" rel="noopener"><span class="linkedin-icon" aria-hidden="true">in</span><span><strong>Let’s connect</strong><small>Find me on LinkedIn</small></span><span class="link-arrow" aria-hidden="true">↗</span></a><a class="contact-card" href="resume.pdf" target="_blank" rel="noopener"><span class="card-icon">'''+icon('book')+'''</span><span><strong>My résumé</strong><small>View the full picture · PDF</small></span><span class="link-arrow" aria-hidden="true">↗</span></a></div>''')

print('Rendered welcome, hub, and six section pages.')
