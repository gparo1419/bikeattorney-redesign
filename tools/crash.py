"""Fatal bicycle crashes 2019-2024 from NHTSA's FARS (fars_cyclist_2019_2024.csv): cleans road and town names and counts them."""
import csv, re, os, collections as C
H = os.path.dirname(os.path.abspath(__file__))
FIPS = dict(zip('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split(), [1,2,4,5,6,8,9,10,11,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,44,45,46,47,48,49,50,51,53,54,55,56]))
SUF = {'AVE': 'Avenue', 'AV': 'Avenue', 'AVENUE': 'Avenue', 'ST': 'Street', 'STREET': 'Street', 'RD': 'Road', 'ROAD': 'Road', 'BLVD': 'Boulevard', 'BOULEVARD': 'Boulevard', 'BL': 'Boulevard', 'DR': 'Drive', 'DRIVE': 'Drive', 'LN': 'Lane', 'LANE': 'Lane', 'HWY': 'Highway', 'HIGHWAY': 'Highway', 'PKWY': 'Parkway', 'PKY': 'Parkway', 'PARKWAY': 'Parkway', 'PL': 'Place', 'CT': 'Court', 'CIR': 'Circle', 'TRL': 'Trail', 'TPKE': 'Turnpike', 'PIKE': 'Pike', 'EXPY': 'Expressway', 'FWY': 'Freeway', 'TER': 'Terrace', 'SQ': 'Square', 'CSWY': 'Causeway', 'CYN': 'Canyon', 'BR': 'Bridge', 'MLK': 'Martin Luther King Jr.', 'JR': 'Jr.', 'MT': 'Mount', 'FT': 'Fort'}
DIRS = {'N', 'S', 'E', 'W', 'NORTH', 'SOUTH', 'EAST', 'WEST', 'NB', 'SB', 'EB', 'WB', 'NW', 'NE', 'SW', 'SE'}
def tc(w):
    if w in SUF: return SUF[w]
    if re.match(r'^\d+(ST|ND|RD|TH)$', w): return re.sub(r'^0+', '', w).lower()
    if w in ('OF', 'THE', 'AND', 'DE', 'LA', 'DEL'): return w.lower() if w in ('OF', 'AND') else w.title()
    if len(w) > 2 and w in DIRS: return w.title()
    if w in DIRS or re.match(r'^[A-Z]?\d+[A-Z]?$', w) or w in ('US', 'SR', 'CR', 'FM', 'I'): return w
    return re.sub(r"(Mc)([a-z])", lambda m: m[1] + m[2].upper(), w.title()).replace("'S", "'s")
PRE = {'I': 'I-', 'IH': 'I-', 'US': 'US-', 'SR': 'State Route ', 'ST': 'State Route ', 'SH': 'State Route ', 'CR': 'County Road ', 'CO': 'County Road ', 'CTH': 'County Road ', 'FM': 'FM '}
def road(s):
    """returns (key, label) or None"""
    s = re.sub(r'\s+', ' ', (s or '').upper().strip(' .-'))
    if not s or re.search(r'UNKNOWN|NOT REPORTED|UNNAMED|PRIVATE|PARKING|DRIVEWAY|ALLEY|NO NAME|^NONE$', s): return None
    m = re.match(r'^(I|IH|US|SR|SH|CR|CTH|FM)[\s-]*(?:ROUTE|HWY|RTE|RT)?[\s-]*(\d+[A-Z]?)\b\s*(ALT|BUS|BYP)?\W*(.*)$', s)
    if m:
        k = PRE[m[1]] + m[2].lstrip('0'); rest = re.sub(r'^(NB|SB|EB|WB|[NSEW])\b', '', m[4]).strip(' /()-')
        nm = road(rest) if re.search(r'[A-Z]{3}', rest) and not re.match(r'^(US|SR|CR|I|ALT|BUS|BYPASS|ODOT|RAMP|MP)\b', rest) else None
        return k, k, (nm[1] if nm else None)
    s = re.sub(r'^(LS|MU|TS|CS|TWP|LOC|MUN|CITY|LOCAL|PR|SEC|PVT|CO|CR|SR|SS)\s*[-]\s*', '', s); s = re.sub(r'\(.*?\)|\bRAMP\b.*', '', s).strip(' /-.')
    s = s.split('/')[0].strip()
    w = [x.strip('.,') for x in s.split(' ') if x.strip('.,')]
    if not w or len(s) < 3 or re.match(r'^[\d-]+$', s): return None
    core = w[:]
    while len(core) > 1 and core[0] in DIRS: core = core[1:]
    while len(core) > 1 and core[-1] in DIRS: core = core[:-1]
    if len(core) == 1 and core[0] in SUF: return None
    lab = ' '.join(tc(x) for x in core)
    if len(core) == 1 and re.match(r'^\d+$', core[0]): return None
    return lab.lower(), lab, None
def town(s):
    s = (s or '').strip()
    if not s or s.upper() in ('NOT APPLICABLE', 'NOT REPORTED', 'UNKNOWN', 'OTHER', 'REPORTED AS UNKNOWN'): return None
    s = re.sub(r'^(TOWN|CITY|VILLAGE|TOWNSHIP) OF ', '', s.upper()); s = re.sub(r'\s*\(.*\)', '', s)
    s = re.sub(r'^SAINTE? ', 'ST ', s)
    return ' '.join(tc(x) if x not in SUF else {'ST': 'St.', 'FT': 'Fort', 'MT': 'Mount'}.get(x, x.title()) for x in s.replace('ST. ', 'ST ').split())
def county(s): return ' '.join(x.capitalize() if not x.startswith('MC') else 'Mc' + x[2:].capitalize() for x in re.sub(r'\s*\(\d+\)', '', s or '').split()).replace('Miami-dade', 'Miami-Dade').replace('Dekalb', 'DeKalb').replace('Desoto', 'DeSoto').replace('St ', 'St. ')
R = []
for r in csv.DictReader(open(H + '/fars_cyclist_2019_2024.csv')):
    a, b = road(r['TWAY_ID']), road(r['TWAY_ID2'])
    if int(r['STATE']) == 36 and county(r['COUNTYNAME']) in ('New York', 'Kings', 'Queens', 'Bronx', 'Richmond'): r['CITYNAME'] = 'NEW YORK CITY'
    R.append(dict(st=int(r['STATE']), town=town(r['CITYNAME']), county=county(r['COUNTYNAME']), a=a, b=b, junction=r['TYP_INT'] not in ('1', '98', '99'), typ=r['TYP_INT'], light=r['LGT_COND']))
_o = lambda s: re.sub(r'\b(\d+) +(Street|Avenue|Place|Road|Drive|Court)$', lambda m: m[1] + ('th' if m[1][-2:] in ('11', '12', '13') else {'1': 'st', '2': 'nd', '3': 'rd'}.get(m[1][-1], 'th')) + ' ' + m[2], s)
for r in R:
    r['county'] = r['county'] and r['county'].replace('`', "'")
    r['town'] = r['town'] and r['town'].replace('`', "'").replace('Lihu\x1aE', 'Lihue')
    for k in 'ab':
        if r[k]: r[k] = (r[k][0], _o(r[k][1]), *r[k][2:])
def summary(rows):
    n = len(rows); rd = C.Counter(); where = C.defaultdict(C.Counter); alias = C.defaultdict(C.Counter); isroute = {}
    for r in rows:
        if not r['a']: continue
        k, lab, nm = r['a']; rt = bool(re.match(r'(I-|US-|State Route|County Road|FM )', k)); pl = r['town'] or (r['county'] + ' County' if r['county'] else '')
        kk = (k, '' if rt and not k.startswith('County') else pl); isroute[kk] = rt; rd[kk] += 1; where[kk][pl] += 1
        if nm: alias[kk][nm] += 1
        kk_lab = lab; alias[kk]['\0' + kk_lab] += 1
    roads = []
    for kk, c in sorted(rd.items(), key=lambda x: (-x[1], x[0][0])):
        lab = next(a for a in alias[kk] if a[0] == '\0')[1:]; al = [a for a, _ in alias[kk].most_common() if a[0] != '\0' and (_ >= 2 and _ >= c / 4 or c == 1) and re.search(r'(Avenue|Street|Road|Boulevard|Drive|Highway|Parkway|Trail|Pike|Turnpike|Freeway)$', a) and not re.match(r'(\d|N[EW] |S[EW] |Fl-|End )', a)][:1]
        roads.append((lab, c, [p for p, _ in where[kk].most_common(3) if p], al))
    same = C.defaultdict(set)
    for r in rows:
        if r['a'] and r['a'][2]: same[r['a'][0]].add(r['a'][2].lower())
    same['State Route 582'].add('fowler avenue')
    junc = C.Counter(); 
    for r in rows:
        if r['a'] and r['b'] and r['typ'] in ('2', '3', '4', '6', '7') and r['a'][0] != r['b'][0] and r['b'][1].lower() not in same[r['a'][0]] and r['a'][1].lower() not in same[r['b'][0]]:
            x = sorted([r['a'], r['b']], key=lambda z: (not re.match(r'(I-|US-|State|County|FM)', z[0]), z[0])); junc[(x[0][1], x[1][1], r['town'] or r['county'] + ' County')] += 1
    kn = [r for r in rows if r['typ'] not in ('98', '99')]; lk = [r for r in rows if r['light'] not in ('7', '8', '9')]
    return dict(n=n, roads=roads, junc=junc.most_common(), towns=C.Counter(r['town'] for r in rows if r['town']).most_common(), rural=sum(not r['town'] for r in rows), counties=C.Counter(r['county'] for r in rows if r['county']).most_common(),
        jpct=round(100 * sum(r['junction'] for r in kn) / len(kn)) if kn else 0, dark=round(100 * sum(r['light'] in ('2', '3', '6') for r in lk) / len(lk)) if lk else 0, unlit=sum(r['light'] == '2' for r in rows))
