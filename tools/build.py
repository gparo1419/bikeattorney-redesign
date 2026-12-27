#!/usr/bin/env python3
"""Builds every inner page, the shared menu/footer, sitemap.xml and redirects.  Run: python3 tools/build.py"""
import re, json, glob, html, os, sys
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from scenes import scene
import firm, states, places
LIVE = 'https://www.bikeattorney.com/'
UPDATED, UPDATED_TXT = '2026-12-27', 'December 27, 2026'
E = html.escape
WHO = {'R': ('Richard Fries', 'RF', 'richard-fries', 'Cycling advocate and former MassBike director'), 'P': ('Peter Cheung', 'PC', 'peter-cheung', 'Cycling ambassador and videographer')}
INJ = [('ihead', 'Head, face and eyes'), ('ispine', 'Neck, back and spine'), ('iupper', 'Shoulder, arm and hand'), ('itrunk', 'Chest and abdomen'), ('ilower', 'Hip, leg and foot'), ('iskin', 'Skin and soft tissue'), ('iserious', 'Life-changing injuries')]
ROADS = ('int', 'road', 'spec', 'eb', 'eq')
GROUP = {'dr': ('Locations', 'dangerous-roads-for-cyclists', 'Dangerous roads'), 'dc': ('Locations', 'dangerous-roads-for-cyclists', 'Dangerous roads'), 'ht': ('Locations', 'dangerous-roads-for-cyclists', 'Crash hot spots'), 'rd': ('Locations', 'bike-rides-and-events', 'Rides and events'), 'rc': ('Locations', 'bike-rides-and-events', 'Rides and events'), 'st': ('Laws & Resources', 'bike-laws-by-state', 'Bike laws by state'), 'ct': ('Locations', 'locations', 'City guides'), 'eb': ('Bike Accidents', 'cycling-accidents', 'E-bikes'), 'eq': ('Bike Accidents', 'cycling-accidents', 'Equipment failure'), 'clm': ('Laws & Resources', 'resources', 'Claims and deadlines'),
 **{k: ('Injuries', 'bicycling-injuries', n) for k, n in INJ}, 'veh': ('Bike Accidents', 'cycling-accidents', 'Crashes with vehicles'), 'int': ('Bike Accidents', 'intersection-related-bicycle-accidents', 'Intersections'),
 'road': ('Bike Accidents', 'bike-lane-and-roadway-hazards', 'Roads and bike lanes'), 'spec': ('Bike Accidents', 'massachusetts-bicycle-accidents', 'Other situations'),
 'inj': ('Injuries', 'bicycling-injuries', 'Injuries'), 'bos': ('Boston Streets', 'boston-cycling-injuries', 'Boston streets'), 'safe': ('Safety', 'cycling-safety', 'Cycling safety'),
 'res': ('Laws & Resources', 'resources', 'Laws and resources'), 'about': ('About', 'about-us', 'About'), 'top': ('', '', ''), 'legal': ('', '', '')}
PHOTO = {'dr': 'slides-03', 'dc': 'slides-03', 'ht': 'slides-03', 'rd': 'bikes-slider-05', 'rc': 'bikes-slider-05', 'st': 'bikes-slider-05', 'ct': 'slides-03', 'eb': 'bikes-slider-05', 'eq': 'bikes-slider-04', 'clm': 'slides-01', **{k: 'bikes-slider-03' for k, n in INJ}, 'veh': 'slides-01', 'int': 'slides-02', 'road': 'bikes-slider-04', 'spec': 'bikes-slider-02', 'inj': 'bikes-slider-03', 'bos': 'slides-03', 'safe': 'bikes-slider-06', 'res': 'bikes-slider-05', 'about': 'bikes-slider-01', 'top': 'slides-01', 'legal': ''}

# ---------- read the content files ----------
pages, order = {}, []
def add(p): assert p['slug'] not in pages, p['slug']; pages[p['slug']] = p; order.append(p['slug'])
for f in sorted(glob.glob(HERE + '/content/*.txt')):
    for chunk in re.split(r'^@ ', open(f).read(), flags=re.M)[1:]:
        lines = chunk.strip().split('\n')
        slug, old, group, nav, h1 = [x.strip() for x in lines[0].split(' | ')] if lines[0].count(' | ') == 4 else [x.strip() for x in lines[0].split('|')]
        p = dict(slug=slug, old=old, group=group, nav=nav, h1=h1, secs=[], faq=[])
        for l in lines[1:]:
            if l.startswith('## '): p['secs'].append([l[3:], []])
            elif re.match(r'[DAGVTRQ]: ', l):
                k, v = l[0], l[3:].strip()
                if k == 'Q': p['faq'].append([x.strip() for x in v.split(' :: ')])
                else: p[k] = v
            elif l.strip(): p['secs'][-1][1].append(l.strip())
        add(p)
for chunk in re.split(r'^\+ ', open(HERE + '/more.txt').read(), flags=re.M)[1:]:  # extra sections added to the pages above
    s, *ls = chunk.strip().split('\n')
    for l in ls:
        if l.startswith('## '): pages[s]['secs'].append([l[3:], []])
        elif l.strip(): pages[s]['secs'][-1][1].append(l.strip())
for p in states.P: add(p)
for p in places.P: add(p)
for p in firm.P: add(dict(p, old='', D=p['desc'], A=p['lead']))

used = set()
def href(s): assert s in pages, 'unknown page: ' + s; used.add(s); return s + '.html'
def inline(t): return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', E(t, quote=False))
def body(ls):
    out, ul = [], []
    for l in ls + ['']:
        if l.startswith('- '): ul.append('<li>' + inline(l[2:]) + '</li>'); continue
        if ul: out.append('<ul>' + ''.join(ul) + '</ul>'); ul = []
        if l: out.append('<p>' + inline(l) + '</p>')
    return ''.join(out)

# ---------- full articles (tools/articles/<slug>.md): the live site's text, kept and updated ----------
def rich(t): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', E(t, quote=False)))
CALC = """<form class="calc" id="calc" novalidate><fieldset><legend>Your financial losses</legend>""" + ''.join(f'<label for="c{i}">{t}</label><div class="amt-in"><span>$</span><input id="c{i}" data-loss inputmode="decimal" autocomplete="off" placeholder="0"></div>' for i, t in enumerate(['Medical bills so far', 'Expected future medical care', 'Lost pay so far', 'Expected future lost pay', 'Bike, helmet and gear', 'Travel, equipment and help at home'])) + """</fieldset><fieldset><legend>What can change it</legend><label for="cf">Your share of fault: <output id="cfo" for="cf">0%</output></label><input id="cf" type="range" min="0" max="100" value="0"><label for="cl">Insurance limit per person, if you know it</label><div class="amt-in"><span>$</span><input id="cl" inputmode="decimal" autocomplete="off" placeholder="25,000"></div></fieldset><div class="calc-out" aria-live="polite"><div><span>Total financial losses</span><b id="r1">$0</b></div><div><span>After your share of fault</span><b id="r2">$0</b></div><p id="rn">Enter your figures above. Nothing is saved or sent.</p></div><p class="calc-note">Financial losses only. Pain and suffering is not included. This is not legal advice, an offer or a prediction.</p></form>"""
def as_md(p):
    s = [f'## {h}\n' + '\n'.join(l) for h, l in p['secs']]
    return '\n'.join([s[0], '[[G]]'] + s[1:])
def article(text, p):
    lines = [l for l in text.split('\n') if not re.match(r'\|[-| ]+$', l)]; out, buf, kind, qs = [], [], None, []
    def flush():
        nonlocal buf, kind
        if kind == 'li': out.append('<ul>' + ''.join(f'<li>{rich(x)}</li>' for x in buf) + '</ul>')
        if kind == 'tr': rows = [[rich(c.strip()) for c in x.strip('|').split('|')] for x in buf]; out.append('<div class="tbl" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in rows[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<{"th scope=row" if i == 0 else "td"}>{c}</{"th" if i == 0 else "td"}>' for i, c in enumerate(r)) + '</tr>' for r in rows[1:]) + '</tbody></table></div>')
        buf, kind = [], None
    for l in lines:
        k = 'li' if l.startswith('- ') else 'tr' if l.startswith('|') else None
        if k != kind: flush()
        if k: kind = k; buf.append(l[2:] if k == 'li' else l)
        elif l.startswith('Q: '): qs.append([x.strip() for x in l[3:].split(' :: ')])
        elif l == '[[OLD]]': out.extend(f'<h2 id="{re.sub("[^a-z0-9]+", "-", a.lower()).strip("-")}">{E(a, quote=False)}</h2>' + body(b) for a, b in p['secs'])
        elif l == '[[EV]]': out.append('<h2 id="calendar">2027 Calendar</h2><ul class="evs evs2">' + re.search(r'<ul class="evs" id="evs">(.*?)</ul>', home, re.S)[1] + '</ul>')
        elif l == 'CALC': out.append(CALC)
        elif l.startswith('TODO: '): out.append(f'<div class="todo"><b>Placeholder</b><p>{E(l[6:])}</p></div>')
        elif l == '[[G]]': out.append(graphic(p['G'], p['slug']))
        elif l.startswith('### '): out.append(f'<h3>{rich(l[4:])}</h3>')
        elif l.startswith('## '): i = re.sub(r'[^a-z0-9]+', '-', l[3:].lower()).strip('-'); out.append(f'<h2 id="{i}">{rich(l[3:])}</h2>')
        elif l.startswith('> '): out.append(f'<blockquote>{rich(l[2:])}</blockquote>')
        elif l.strip(): out.append(f'<p>{rich(l)}</p>')
    flush(); h = ''.join(out)
    for x in re.findall(r'href="([a-z0-9-]+)\.html"', h): href(x)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    return '<details class="toc"><summary>On this page</summary><ul>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + '</ul></details>' + h, qs

# ---------- mini-infographics ----------
def graphic(spec, slug):
    parts = [x.strip() for x in spec.split('|')]; kind = parts[0]
    if kind == 'scene': title, inner, src = parts[2], scene(parts[1], parts[2]), ''
    else:
        title, src = parts[1], parts[3] if len(parts) > 3 else ''
        items = [x.strip() for x in parts[2].split(';') if x.strip()]
        if kind == 'steps': inner = '<ol class="g-steps">' + ''.join(f'<li><span>{E(i)}</span></li>' for i in items) + '</ol>'
        else:
            kv = [i.split('=', 1) for i in items]
            if kind == 'stats': inner = '<dl class="g-stats">' + ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in kv) + '</dl>'
            elif kind == 'compare': inner = '<dl class="g-comp">' + ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in kv) + '</dl>'
            elif kind == 'bars':
                m = max(float(b) for a, b in kv)
                inner = '<ul class="g-bars">' + ''.join(f'<li><span>{E(a)}</span><i style="width:{float(b)/m*100:.1f}%"></i><b>{E(b)}</b></li>' for a, b in kv) + '</ul>'
            else: raise SystemExit('unknown graphic ' + kind)
    return f'<figure class="graphic"><figcaption><small>At a glance</small>{E(title)}</figcaption>{inner}{f"<p class=src>{E(src)}</p>" if src else ""}</figure>'

def video(spec, photo):
    title, pts = [x.strip() for x in spec.split('|', 1)]
    if title.startswith('@'):
        i = title[1:]
        return f'''<section class="block"><h2>Watch: {E(pts)}</h2><a class="vid" href="https://www.youtube.com/watch?v={i}" data-yt="{i}"><span class="thumb"><img src="assets/photos/{photo or "slides-01"}.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></span><span class="b"><strong>{E(pts)}</strong><span>With Richard Fries</span></span></a></section>'''
    li = ''.join(f'<li>{E(x.strip())}</li>' for x in pts.split(';'))
    return f'''<section class="block"><h2>Video: {E(title)}</h2><div class="vph"><span class="flag">Video to be created</span><div><p>Suggested points to cover</p><ul>{li}</ul></div></div></section>'''
def tips(who, topic):
    n, ini, slug, role = WHO[who]
    return f'''<section class="block tips"><div class="pic"><span>{ini}</span></div><div><small>Cycling Tips from Cycling Advocates</small><h2>{E(topic)}</h2><p class="by"><a href="{href(slug)}">{n}</a>, {role}</p><p class="ph">Placeholder: {n.split()[0]}'s tip on this topic goes here, as a short video or a quote.</p></div></section>'''
def related(slugs):
    return '<section class="rel"><h2>Keep reading</h2><div>' + ''.join(f'<a href="{href(s)}"><small>{E(GROUP[pages[s]["group"]][2] or "Our firm")}</small><b>{E(pages[s]["h1"])}</b><span>{E(pages[s]["D"])}</span></a>' for s in slugs) + '</div></section>'

GL = 'https://malegislature.gov/Laws/GeneralLaws/'
SRC = [(r'c\. 85, § 11B|helmet|two abreast|sidewalk', 'M.G.L. c. 85, § 11B: bicycle rules', GL + 'PartI/TitleXIV/Chapter85/Section11B'),
 (r'c\. 90, § 14|4 feet|opens? a (vehicle )?door|Dooring|dooring', 'M.G.L. c. 90, § 14: passing, turning and doors', GL + 'PartI/TitleXIV/Chapter90/Section14'),
 (r'c\. 89, § 2|4 feet|4-foot', 'M.G.L. c. 89, § 2: passing', GL + 'PartI/TitleXIV/Chapter89/Section2'),
 (r'within 30 days|30-day|in 30 days|30 days', 'M.G.L. c. 84, § 18: road defect notice', GL + 'PartI/TitleXIV/Chapter84/Section18'),
 (r'presentment|public employer|Tort Claims', 'M.G.L. c. 258, § 4: claims against public employers', GL + 'PartIII/TitleIV/Chapter258/Section4'),
 (r'more at fault|omparative negligence', 'M.G.L. c. 231, § 85: comparative negligence', GL + 'PartIII/TitleII/Chapter231/Section85'),
 (r'\$2,000', 'M.G.L. c. 231, § 6D: pain and suffering in motor vehicle cases', GL + 'PartIII/TitleII/Chapter231/Section6D'),
 (r'three years|3 years', 'M.G.L. c. 260, § 2A: three-year limit', GL + 'PartIII/TitleV/Chapter260/Section2A'),
 (r'rideshare driver|ride accepted|accepts a ride', 'M.G.L. c. 175, § 228: rideshare insurance', GL + 'PartI/TitleXXII/Chapter175/Section228'),
 (r'NHTSA|1,103|Nationally', 'NHTSA: Bicyclists and Other Cyclists, 2024 data', 'https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813822'),
 (r'personal representative', 'M.G.L. c. 229, § 2: wrongful death', GL + 'PartIII/TitleII/Chapter229/Section2'),
 (r'claims against the MBTA|limited to \$100,000', 'M.G.L. c. 258, § 2: limits on public employer claims', GL + 'PartIII/TitleIV/Chapter258/Section2'),
 (r'Class 1', 'M.G.L. c. 90, § 1: electric bicycle definitions', GL + 'PartI/TitleXIV/Chapter90/Section1'),
 (r'recalled|[Rr]ecalls|Product Safety', 'Consumer Product Safety Commission: recalls', 'https://www.cpsc.gov/Recalls'),
 (r'yearly performance report', 'MassDOT Tracker 2025', 'https://malegislature.gov/Bills/194/SD3524.pdf'),
 (r'competitive road events', 'Injury Epidemiology: injuries in competitive road cycling', 'https://link.springer.com/10.1186/s40621-022-00385-7'),
 (r'CDC HEADS UP', 'CDC HEADS UP: concussion', 'https://www.cdc.gov/heads-up/'),
 (r'July 1, 2025|July 2025', 'Mass.gov: basics of auto insurance', 'https://www.mass.gov/info-details/basics-of-auto-insurance'),
 (r'blocked bike lane reports|959', 'BikeResearch.net: blocked bike lane reports', 'https://bikeresearch.net/')]
def sources(text):
    hits = [(t, u) for r, t, u in SRC if re.search(r, text)]
    return '<section class="srcs"><h2>Sources</h2><ul>' + ''.join(f'<li><a href="{u}">{E(t)}</a></li>' for t, u in hits) + '</ul></section>' if hits else ''

# ---------- shared pieces, taken from the homepage so there is one copy ----------
home = open(ROOT + '/index.html').read()
def cut(a, b): i = home.index(a); return home[i:home.index(b, i) + len(b)]
sprite = cut('<svg width="0" height="0"', '</svg>\n\n').strip(); topbar = cut('<div class="topbar">', '\n</div>\n')
form = cut('<form class="formcard"', '</form>')
LAB = {'dangerous-roads-for-cyclists': 'Dangerous roads by state', 'bike-rides-and-events': 'Rides by state', 'massachusetts-dangerous-roads-for-cyclists': 'Massachusetts roads', 'boston-dangerous-roads-for-cyclists': 'Boston intersections', 'boston-bike-rides-and-events': 'Boston rides'}
def col(title, slugs, hub=None):
    return f'<div>' + ('<p class="sp" aria-hidden="true">&nbsp;</p>' if title == '&nbsp;' else f'<h3>{title}</h3>') + '<ul>' + ''.join(f'<li><a href="{href(s)}">{E(LAB.get(s) if title == "Roads and rides" else pages[s]["nav"])}</a></li>' for s in slugs) + '</ul></div>'
def of(g): return [s for s in order if pages[s]['group'] == g]
def split(l, n): k = -(-len(l) // n); return [l[i:i + k] for i in range(0, len(l), k)]
def panel(label, i, cols): return f'<li class="has"><button type="button" aria-expanded="false" aria-controls="m{i}">{label}</button><div class="mega" id="m{i}">{"".join(f'<div class="mc">{c}</div>' for c in cols)}</div></li>'
v = of('veh'); safe = of('safe'); res = of('res'); ab = of('about'); inj = of('inj')
laws = ['massachusetts-bicycle-laws', 'cycling-in-massachusetts-dangerous-motorists-fail-to-yield', 'bicycle-helmets-laws-and-recommendations', 'dooring', 'insurance-for-bikes', 'faqs']
events = ['cycling-events', 'bikes-not-bombs-bike-a-thon', 'bike-to-work-day', 'climate-ride', 'bike-news']
cyc = [s for s in res if s not in laws + events]
people = ['andrew-fischer', 'michael-d-isola', 'jeffrey-s-glassman', 'richard-fries', 'peter-cheung']
def cols(title, l, n=2): return [col(title if k == 0 else '&nbsp;', x) for k, x in enumerate(split(l, n))]
NAV = '<nav id="site-nav" aria-label="Main">\n<ul>' + '\n'.join([
 panel('Bike Accidents', 1, cols('Crashes with vehicles', v) + [col('Intersections', of('int')), col('E-bikes', of('eb')) + col('Equipment failure', of('eq'))]),
 panel('Road Hazards', 2, cols('Roads and bike lanes', of('road')) + cols('Other situations', of('spec'))),
 panel('Injuries', 3, [col('Overview', inj) + col(INJ[0][1], of('ihead')), col(INJ[1][1], of('ispine')) + col(INJ[3][1], of('itrunk')) , col(INJ[2][1], of('iupper')) + col(INJ[5][1], of('iskin')), col(INJ[4][1], of('ilower')) + col(INJ[6][1], of('iserious'))]),
 panel('Locations', 4, [col('Boston streets', of('bos')) + col('Roads and rides', ['dangerous-roads-for-cyclists', 'bike-rides-and-events', 'massachusetts-dangerous-roads-for-cyclists', 'boston-dangerous-roads-for-cyclists', 'boston-bike-rides-and-events'])] + cols('City guides', ['locations'] + of('ct')) + cols('Bike laws by state', sorted(of('st'), key=lambda s: (s != 'bike-laws-by-state', s)), 3)),
 panel('Safety', 5, [col('Riding skills', safe[:7]), col('More guides', safe[7:])]),
 panel('Laws &amp; Resources', 6, [col('After a crash', of('clm')) + col('Laws and insurance', laws), col('Cycling', cyc), col('Events and news', events)]),
 panel('About', 7, [col('Our firm', [s for s in ab if s not in people + ['locations']]), col('Our people', people)]),
 '<li><a href="case-results.html">Results</a></li>', '<li><a href="contact-us.html">Contact</a></li>']) + '</ul>\n</nav>'
used.update(['case-results', 'contact-us'])
HEADER = re.sub(r'<nav id="site-nav".*?</nav>', lambda m: NAV, cut('<header>', '</header>'), flags=re.S).replace('href="#top"', 'href="index.html"')
FOOT = cut('<footer>', '</footer>').replace(LIVE, '')
MBAR = cut('<div class="mbar">', '</div>')
FONTS = cut('<link rel="preconnect" href="https://fonts.googleapis.com">', 'css/styles.css">')
FONTS = FONTS if 'pages.css' in FONTS else FONTS + '\n<link rel="stylesheet" href="css/pages.css">'
ORG = {'@type': 'LegalService', '@id': LIVE + '#firm', 'name': 'BikeAttorney.com | Jeffrey Glassman Injury Lawyers', 'url': LIVE, 'telephone': '+1-617-777-7777', 'image': LIVE + 'assets/logo.png',
 'address': {'@type': 'PostalAddress', 'streetAddress': '1 International Pl, 18th Floor', 'addressLocality': 'Boston', 'addressRegion': 'MA', 'postalCode': '02110', 'addressCountry': 'US'}, 'areaServed': {'@type': 'State', 'name': 'Massachusetts'}}
evs = re.findall(r'data-end="([\d-]+)"><span class="when">([^<]+)</span><h3>([^<]+)</h3><p>\S+ · ([^<]+)</p><a class="more" href="([^"]+)"', home)
def event(end, when, name, place, url):
    start = end[:8] + '07' if 'to' in when else end
    return {'@type': 'Event', 'name': html.unescape(name), 'startDate': start, 'endDate': end, 'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'url': url, 'location': {'@type': 'Place', 'name': place, 'address': place}}

def sitemap_html():
    g = [('Bike accidents: vehicles', v), ('Bike accidents: intersections', of('int')), ('Bike accidents: roads and bike lanes', of('road')), ('Bike accidents: other situations', of('spec')), ('Bike accidents: e-bikes', of('eb')), ('Bike accidents: equipment failure', of('eq')), ('Injuries', inj)] + [('Injuries: ' + n.lower(), of(k)) for k, n in INJ] + [ ('Boston streets', of('bos')), ('Cycling safety', safe), ('City guides', of('ct')), ('Dangerous roads by state', of('dr')), ('Dangerous roads by city', of('dc')), ('Crash hot spots by state', of('ht')), ('Rides and events by state', of('rd')), ('Rides and events by city', of('rc')), ('Bike laws by state', of('st')), ('Claims and deadlines', of('clm')), ('Laws and resources', res), ('About us', ab), ('Site', ['case-results', 'contact-us'] + [s for s in of('legal') if s != 'sitemap'])]
    return '<div class="smap"><div><h2>Home</h2><ul><li><a href="index.html">Home page</a></li></ul></div>' + ''.join(f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{href(s)}">{E(pages[s]["h1"])}</a></li>' for s in l) + '</ul></div>' for t, l in g) + '</div>'

PHRASES = [(r'(broken|fractured) collarbones?|collarbone fractures?', 'collarbone-fractures'), (r'road rash', 'road-rash-and-skin-injuries'), (r'whiplash', 'whiplash-and-neck-injuries'), (r'herniated discs?', 'back-injuries-and-herniated-discs'), (r'paralysis|spinal cord injur(?:y|ies)', 'spinal-cord-injuries'),
 (r'skull fractures?|brain bleeds?', 'skull-fracture-and-brain-bleed'), (r'post-concussion s\w+', 'post-concussion-syndrome'), (r'collapsed lungs?|(?:broken|fractured) ribs|rib fractures?', 'rib-chest-and-lung-injuries'), (r'internal (?:injuries|bleeding)', 'internal-injuries'), (r'rotator cuff|dislocated shoulders?|shoulder injuries', 'shoulder-injuries'),
 (r'broken wrists?|wrist fractures?', 'wrist-and-hand-injuries'), (r'(?:permanent )?scarring|disfigurement', 'scarring-and-disfigurement'), (r'PTSD|post-traumatic stress(?: disorder)?', 'ptsd-after-a-bicycle-accident'), (r'wrongful death', 'bicycle-accident-wrongful-death'), (r'amputations?', 'amputation-and-crush-injuries'), (r'pelvic fractures?|broken hips?|hip fractures?', 'leg-and-hip-fractures'),
 (r'e-bikes?|electric bicycles?', 'e-bike-accidents'), (r'brake failure|(?:failed|faulty|defective) brakes', 'bicycle-brake-failure'), (r'tire blowouts?', 'bike-tire-and-wheel-failure'), (r'loose gravel|gravel and sand|oil spills?', 'gravel-sand-oil-and-debris-bicycle-accidents'), (r'steel plates?|open trench(?:es)?', 'open-trench-and-steel-plate-bicycle-accidents'), (r'standing water|poor drainage', 'standing-water-and-poor-drainage-bicycle-accidents'),
 (r'black ice|ice and snow|snow and ice', 'ice-and-snow-bicycle-accidents'), (r'shared[- ]use paths?', 'shared-use-path-bicycle-accidents'), (r'MBTA bus(?:es)?|school bus(?:es)?', 'bus-bicycle-accidents'), (r'garbage trucks?', 'garbage-truck-bicycle-accidents'), (r'DoorDash|Uber Eats|Grubhub|food delivery', 'food-delivery-driver-bicycle-accidents'), (r'traffic signal (?:malfunctions?|failures?)|malfunctioning (?:traffic )?(?:signals?|lights?)', 'broken-traffic-signal-bicycle-accidents')]
def autolink(h, slug, most=5):
    out, stop, n, done = [], 0, 0, {s for s in re.findall(r'href="([a-z0-9-]+)\.html"', h)} | {slug}
    for part in re.split(r'(<[^>]+>)', h):
        m = re.match(r'<(/?)(a|h[1-6]|summary|figure|figcaption|svg|table|nav|aside|section|button)\b', part)
        if m: stop += -1 if m[1] else 1
        elif not part.startswith('<') and stop <= 0 and n < most:
            for r, s in PHRASES:
                if s in done or n >= most: continue
                x = re.search(r'(?<![\w-])(?:' + r + r')(?![\w-])', part, re.I)
                if x and '\0' not in part[max(0, x.start() - 200):x.start()].split('</a>')[-1]:
                    out.append(part[:x.start()]); out.append(f'<a href="{href(s)}">{x[0]}</a>'); part = part[x.end():]; done.add(s); n += 1
        out.append(part)
    return ''.join(out)

def render(p):
    slug, g = p['slug'], p['group']; top, hub, sub = GROUP[g]; photo = PHOTO[g]; hubp = hub if hub and hub != slug else ''
    title = p['h1'] if len(p['h1']) > 44 else p['h1'] + ' | BikeAttorney.com'
    if g == 'about' and slug in people: title = p['h1'] + (' | Boston Bike Accident Attorney' if slug in people[:3] else ' | BikeAttorney.com Cycling Advocate')
    if 'body' in p:
        b = p['body']
        b = re.sub(r'\[\[G\|(.*?)\]\]', lambda m: graphic(m[1], slug), b)
        b = re.sub(r'\[\[VIDEO\|(.*?)\]\]', lambda m: video(m[1], photo), b)
        b = re.sub(r'\[\[TIP\|(.)\|(.*?)\]\]', lambda m: tips(m[1], m[2]), b)
        r = re.search(r'\[\[REL\|(.*?)\]\]', b); rels = related(r[1].split()) if r else ''
        b = re.sub(r'\[\[REL\|.*?\]\]', '', b).replace('[[FORM]]', form).replace('[[SITEMAP]]', sitemap_html()).replace('[[CITIES]]', '<ul>' + ''.join(f'<li><a href="{href(s)}">{E(pages[s]["nav"])}</a></li>' for s in of('ct')) + '</ul>')
        for x in re.findall(r'href="([a-z0-9-]+)\.html"', b): 
            if x != 'index': href(x)
        art, srcs, faq = b, '', ''
    else:
        md = f'{HERE}/articles/{slug}.md'; full = ''
        if slug != 'cycling-events' or os.path.exists(md):
            full, qs = article(open(md).read() if os.path.exists(md) else as_md(p), p)
            if slug in places.LINKS:
                nm, ls = places.LINKS[slug]; full += f'<h2>More about riding in {E(nm)}</h2><ul>' + ''.join(f'<li><a href="{href(s)}">{E(l)}</a></li>' for s, l in ls) + '</ul>'
            have = {q[0] for q in qs}
            p = dict(p, faq=qs + [q for q in p['faq'] if q[0] not in have])
        secs = [f'<h2>{E(h, quote=False)}</h2>{body(ls)}' for h, ls in p['secs']]
        faq = '<section class="block faq"><h2>Common questions</h2>' + ''.join(f'<details><summary>{E(q, quote=False)} <span class="pl">+</span></summary><p>{E(a, quote=False)}</p></details>' for q, a in p['faq']) + '</section>'
        ev = '<ul class="evs evs2">' + re.search(r'<ul class="evs" id="evs">(.*?)</ul>', home, re.S)[1] + '</ul>' if slug == 'cycling-events' else ''
        if ev: secs[0] = f'<h2>2027 calendar</h2>{ev}'
        art = autolink(full or secs[0] + graphic(p['G'], slug) + ''.join(secs[1:]), slug) + video(p['V'], photo) + tips(*[x.strip() for x in p['T'].split('|')]) + faq
        srcs = '<section class="srcs"><h2>Sources</h2><ul>' + ''.join(f'<li><a href="{u}">{E(t)}</a></li>' for t, u in p['srcs']) + '</ul></section>' if p.get('srcs') else '' if 'srcs' in p and p['srcs'] is not None else sources(' '.join([re.sub('<[^>]+>', ' ', full), p['A'], p['G']] + [h + ' '.join(l) for h, l in p['secs']] + [' '.join(q) for q in p['faq']])); rels = related(p['R'].split())
    crumbs = [('Home', 'index.html')] + ([(top if hubp and g in ('veh',) + ROADS else 'Injuries' if g in dict(INJ) else sub, href('cycling-accidents' if g in ROADS else hub))] if hubp or g in ROADS else [])
    ch = ''.join(f'<li><a href="{u}">{E(t)}</a></li>' for t, u in crumbs) + f'<li aria-current="page">{E(p["nav"])}</li>'
    sib = [s for s in of(g) if s != slug] if g not in ('top', 'legal') else []
    if len(sib) > 8:
        k = of(g).index(slug); ring = of(g)[k + 1:] + of(g)[:k]; sib = ring[:8]
    aside = '' if g == 'legal' else f'''<aside><div class="call"><small>Free case review</small><b>Hurt on your bike?</b><p>No fee unless successful.</p><a class="btn btn-y" href="tel:+16177777777"><svg class="i"><use href="#phone"/></svg>617-777-7777</a><a class="more" href="contact-us.html">Send us your story</a></div>
<div class="dl"><b>Massachusetts deadlines</b><dl><div><dt>30 days</dt><dd>Road defect notice</dd></div><div><dt>2 years</dt><dd>Written claim to a public employer</dd></div><div><dt>3 years</dt><dd>Most injury lawsuits</dd></div></dl><p>General rules. Exceptions exist.</p></div>
{f"<div class=sib><b>More: {E(sub.lower() if sub != 'Boston streets' else sub)}</b><ul>" + "".join(f'<li><a href="{href(s)}">{E(pages[s]["nav"])}</a></li>' for s in sib) + "</ul></div>" if sib else ""}</aside>'''
    url = LIVE + slug + '.html'
    graph = [{'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t, 'item': LIVE + ('' if u == 'index.html' else u)} for i, (t, u) in enumerate(crumbs + [(p['nav'], slug + '.html')])]}, ORG]
    if 'person' in p: graph += [{'@type': 'ProfilePage', 'url': url, 'name': p['h1'], 'dateModified': UPDATED, 'mainEntity': dict({'@type': 'Person', 'name': p['h1'], 'url': url, 'description': p['desc'], 'worksFor': {'@id': LIVE + '#firm'}}, **{k: ([{'@type': 'CollegeOrUniversity', 'name': n} for n in x] if k == 'alumniOf' else x) for k, x in p['person'].items()})}]
    elif 'secs' in p: graph += [{'@type': 'Article', 'headline': p['h1'], 'description': p['D'], 'image': f'{LIVE}assets/photos/{photo}.jpg', 'dateModified': UPDATED, 'mainEntityOfPage': url, 'author': {'@id': LIVE + '#firm'}, 'publisher': {'@id': LIVE + '#firm'}}, {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}]
    else: graph += [{'@type': p.get('schema', 'WebPage'), 'name': p['h1'], 'description': p['D'], 'url': url, 'dateModified': UPDATED}]
    if slug == 'cycling-events': graph += [event(*e) for e in evs]
    if slug == 'bikes-not-bombs-bike-a-thon': graph += [event(*e) for e in evs if 'Bikes Not Bombs' in e[2]]
    by = '' if g == 'legal' else f'<p class="byline">By the BikeAttorney.com team · Updated {UPDATED_TXT} · <!-- LAUNCH: replace with the attorney who reviewed the page --><span>Attorney review pending</span></p>'
    img = f' style="--bg:url(../assets/photos/{photo}.jpg)"' if photo else ''
    grief = slug == 'bicycle-accident-wrongful-death'; cta = '' if g == 'legal' or slug == 'contact-us' else '''<section class="final"><div class="wrap"><span class="eyebrow">Free consultation</span><h2>Hurt on your bike? <em>Let's talk.</em></h2><p>Call, text or send us your story. There is no fee unless we are successful.</p><div class="ctas"><a class="btn btn-y" href="tel:+16177777777"><svg class="i"><use href="#phone"/></svg>617-777-7777</a><a class="btn btn-o" href="contact-us.html">Send your story</a></div></div></section>'''
    st = p.get('state')
    if st and st['ab'] != 'MA':
        nm = p['note']; y = 'One year' if st['years'] == '1' else st['years'] + ' years'
        aside = re.sub(r'<div class="dl">.*?</dl><p>General rules. Exceptions exist.</p></div>', f'<div class="dl"><b>{E(nm)} deadlines</b><dl><div><dt>{y}</dt><dd>Usual limit for an injury lawsuit</dd></div><div><dt>Sooner</dt><dd>Written notice to a city, county or state</dd></div></dl><p>General rules. Exceptions exist.</p></div>', aside, flags=re.S)
        aside = re.sub(r'<div class="call">.*?</div>', f'<div class="call"><small>Based in Massachusetts</small><b>Hurt in {E(nm)}?</b><p>A claim there usually needs a lawyer licensed in {E(nm)}.</p><!-- LAUNCH: attorney to decide how out-of-state inquiries are handled --><a class="more" href="what-to-do-after-a-bicycle-accident.html">What to do after a crash</a></div>', aside, count=1, flags=re.S)
        cta = '<section class="final"><div class="wrap"><span class="eyebrow">Hurt in Massachusetts?</span><h2>We represent <em>Massachusetts riders.</em></h2><p>If your crash happened in Massachusetts, call, text or send us your story. There is no fee unless we are successful.</p>' + cta[cta.index('<div class="ctas">'):]
    if grief:
        cta = cta.replace("Hurt on your bike? <em>Let's talk.</em>", "We're here <em>when you're ready.</em>").replace('Call, text or send us your story.', 'Call or write whenever it suits you.').replace('Send your story', 'Write to us')
        aside = aside.replace('Hurt on your bike?', 'Talk with us, at your pace').replace('Send us your story', 'Write to us')
    return title, f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(p['D'])}">
<!-- LAUNCH: add <link rel="canonical" href="{url}"> and delete the robots line below -->
<meta name="robots" content="noindex,nofollow,noarchive,nosnippet,noimageindex">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(p['D'])}">
<meta property="og:type" content="{'article' if 'secs' in p else 'website'}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{LIVE}assets/photos/{photo or 'slides-01'}.jpg">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')}</script>
{FONTS}
</head>
<body class="inner">
<a class="skip" href="#main">Skip to content</a>
<!-- LAUNCH: delete the next line -->
<div class="mock">Redesign preview. This is not the live site.</div>
{sprite}
{topbar}
{HEADER}
<main id="main">
<div class="phero"{img}><div class="wrap"><div class="crumbs" role="navigation" aria-label="Breadcrumb"><ol>{ch}</ol></div><h1>{E(p['h1'], quote=False)}</h1><p class="lead">{E(p['A'], quote=False)}</p>{by}</div></div>
<div class="wrap page{' solo' if not aside else ''}"><article>{art}{srcs}</article>{aside}</div>
{f'<div class="wrap">{rels}</div>' if rels else ''}
{cta}
</main>
{FOOT}
{MBAR}
<script src="js/site.js"></script>
</body>
</html>
'''

titles = {}
for s in order:
    t, h = render(pages[s]); titles.setdefault(t, []).append(s); open(f'{ROOT}/{s}.html', 'w').write(h)
assert all(len(x) == 1 for x in titles.values()), titles
# homepage: same menu, footer and local links
h = home.replace(home[home.index('<nav id="site-nav"'):home.index('</nav>') + 6], NAV)
i = h.index('</script>') ; h = h[:i] + h[i:].replace('href="' + LIVE, 'href="')
h = h.replace('href="https://www.jeffreysglassman.com/richard-fries.html"', 'href="richard-fries.html"').replace('href="https://www.jeffreysglassman.com/peter-cheung.html"', 'href="peter-cheung.html"')
if 'pages.css' not in h: h = h.replace('<link rel="stylesheet" href="css/styles.css">', '<link rel="stylesheet" href="css/styles.css">\n<link rel="stylesheet" href="css/pages.css">')
if 'site.js' not in h: h = h.replace('<script src="js/main.js">', '<script src="js/site.js"></script>\n<script src="js/main.js">')
open(ROOT + '/index.html', 'w').write(h)
# sitemap.xml and redirects
open(ROOT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<!-- LAUNCH: submit to Search Console only after noindex is removed -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{LIVE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in [''] + [s + '.html' for s in order]) + '</urlset>\n')
moves = {p['old']: s for s, p in pages.items() if p.get('old') and p['old'] != s and p['old'] not in pages}
moves.update({'blank-document_1': 'cycling-accidents', 'cycling-injuries': 'bicycling-injuries', 'bikes-not-bombs-2018': 'bikes-not-bombs-bike-a-thon'})
cfg = json.load(open(ROOT + '/vercel.json')); cfg['redirects'] = [{'source': f'/{a}.html', 'destination': f'/{b}.html', 'permanent': True} for a, b in sorted(moves.items())]
json.dump(cfg, open(ROOT + '/vercel.json', 'w'), indent=2)
print(len(order), 'pages,', len(moves), 'redirects; not linked:', [s for s in order if s not in used])
for s in order:
    n = len(pages[s]['D'])
    if n > 158 or n < 70: print('description length', n, s)
