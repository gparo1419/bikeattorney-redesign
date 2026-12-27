# Small top-down crash diagrams. Letters: B = bike, C = car, and so on; the page prints the key under each one.
Y, O, W = '#FFBA00', '#FF8A3D', '#fff'
def rect(x, y, w, h, f, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {extra}/>'
def dash(x1, y1, x2, y2, c='#fff', d='16 14', w=3): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>'
def line(x1, y1, x2, y2, c='#fff', w=3): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>'
def arrow(path, c): return f'<path d="{path}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" marker-end="url(#{"ay" if c == Y else "ao"})"/>'
def tag(x, y, t, dark=True): return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" font-family="Inter,sans-serif" font-weight="700" font-size="21" fill="{"#0D0D0D" if dark else "#fff"}">{t}</text>'
def car(x, y, rot=0, t='C', l=78, w=42, c=O):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-l/2}" y="{-w/2}" width="{l}" height="{w}" rx="10" fill="{c}"/>'
            f'<rect x="{l/2-26}" y="{-w/2+6}" width="9" height="{w-12}" rx="3" fill="#0D0D0D" opacity=".55"/></g>' + tag(x, y, t))
def bike(x, y, t='B'): return f'<circle cx="{x}" cy="{y}" r="17" fill="{Y}"/>' + tag(x, y, t)
def hit(x, y): return f'<path d="M{x} {y-19}l5 12 13-5-6 12 12 5-13 5 5 13-12-6-6 12-5-13-13 5 7-12-13-5 13-5-5-13 12 6z" fill="#E5342B" stroke="#fff" stroke-width="1.5"/>'
def road_h(y=100, h=130): return rect(0, y, 480, h, '#3a3a3a')
def cross():  # north-south road meets east-west road
    return rect(0, 90, 480, 130, '#3a3a3a') + rect(180, 0, 130, 310, '#3a3a3a') + dash(0, 155, 175, 155) + dash(315, 155, 480, 155) + dash(245, 0, 245, 85) + dash(245, 225, 245, 310)

SCENES = {
 # name: (svg body, key, note)
 'righthook': (cross() + line(60, 196, 178, 196, '#7dd87d', 3) + bike(120, 207) + arrow('M142 207H190', Y) + car(120, 172) + arrow('M164 172H180Q214 172 214 214V266', O) + hit(214, 207),
   [('B', 'You, going straight'), ('C', 'Driver, passes then turns right')], 'The driver passes you, then turns right across your path.'),
 'leftcross': (cross() + bike(90, 200) + arrow('M112 200H184', Y) + car(400, 126, 180) + arrow('M356 126H270Q212 126 212 190V270', O) + hit(212, 200),
   [('B', 'You, going straight'), ('C', 'Oncoming driver, turning left')], 'The oncoming driver turns left without yielding to you.'),
 'crossing': (cross() + bike(90, 200) + arrow('M112 200H184', Y) + car(212, 40, 90) + arrow('M212 84V172', O) + hit(212, 200),
   [('B', 'You, with the right of way'), ('C', 'Driver from the side street')], 'A driver enters from the side and hits a cyclist going straight.'),
 'rearend': (road_h(80, 150) + dash(0, 135, 480, 135) + car(130, 190) + arrow('M174 190H262', O) + bike(320, 200) + arrow('M342 200H440', Y) + car(320, 108, 0, 'D') + '<path d="M320 132V180" stroke="#7dd87d" stroke-width="4"/><path d="M312 132h16M312 180h16" stroke="#7dd87d" stroke-width="4"/>',
   [('B', 'You'), ('C', 'Too close behind'), ('D', 'Passing with at least 4 feet')], 'The green line marks the minimum passing distance: 4 feet.'),
 'driveway': (road_h(60, 130) + dash(0, 125, 480, 125) + rect(210, 190, 80, 120, '#4a4a4a') + rect(40, 200, 160, 26, '#2f6b3a', 'rx="12"') + rect(300, 200, 150, 26, '#2f6b3a', 'rx="12"') + bike(80, 168) + arrow('M102 168H222', Y) + car(250, 262, -90) + arrow('M250 218V192', O) + hit(250, 164),
   [('B', 'You, on the road'), ('C', 'Driver leaving a driveway')], 'Hedges and fences on each side hide you from the driver.'),
 'merge': (road_h(70, 170) + dash(0, 130, 480, 130) + line(0, 192, 480, 192, '#7dd87d', 4) + bike(270, 216) + arrow('M292 216H400', Y) + car(150, 162) + arrow('M194 162Q226 164 252 190', O) + hit(262, 190),
   [('B', 'You, in the bike lane'), ('C', 'Driver drifting right')], 'The driver crosses the bike lane line without checking.'),
 'truck': (cross() + '<path d="M196 190L226 200V290H180V228H120V196z" fill="#E5342B" opacity=".35"/>' + car(112, 168, 0, 'T', 170, 50) + arrow('M200 162Q218 166 218 200V276', O) + bike(150, 208) + arrow('M172 208H192', Y) ,
   [('B', 'You, beside the truck'), ('T', 'Truck, turning right')], 'The red area closes as the truck turns. Wait behind it.'),
 'laneends': (road_h(70, 170) + dash(0, 130, 480, 130) + line(0, 192, 235, 192, '#7dd87d', 4) + dash(235, 192, 300, 192, '#7dd87d', '8 9', 4) + rect(330, 204, 150, 36, '#2b2b2b') + bike(150, 216) + arrow('M172 216H240Q290 214 320 176H400', Y) + car(150, 162) + arrow('M194 162H290', O),
   [('B', 'You, leaving the bike lane'), ('C', 'Driver behind you')], 'Look back, signal and move over before the lane runs out.'),
 'narrow': (road_h(90, 120) + line(0, 150, 480, 150, '#FFD766', 3) + rect(0, 210, 480, 40, '#2f6b3a') + bike(300, 178) + arrow('M322 178H430', Y) + car(130, 180) + arrow('M174 180Q215 178 235 134T300 118H400', O),
   [('B', 'You, using the lane'), ('C', 'Driver, waits then changes lanes')], 'No shoulder. The driver moves over when it is safe, or waits.'),
 'pothole': (road_h(70, 170) + dash(0, 130, 480, 130) + line(0, 192, 480, 192, '#7dd87d', 4) + '<ellipse cx="262" cy="217" rx="34" ry="14" fill="#0D0D0D" stroke="#888" stroke-width="3"/>' + tag(262, 217, 'P', False) + bike(80, 216) + arrow('M102 216H130C175 216 170 166 225 166H300C350 166 345 208 396 214', Y),
   [('B', 'You'), ('P', 'Pothole')], 'Look back, signal and take the lane early. Then return.'),
 'blocked': (road_h(70, 170) + dash(0, 130, 480, 130) + line(0, 192, 480, 192, '#7dd87d', 4) + car(290, 214, 0, 'V', 100, 40) + bike(90, 216) + arrow('M112 216H150Q192 210 214 170H380', Y) + car(120, 162) + arrow('M164 162H196', O),
   [('B', 'You, forced out of the lane'), ('V', 'Vehicle blocking the lane'), ('C', 'Traffic behind you')], 'A parked vehicle pushes you into moving traffic.'),
 'door': (road_h(70, 170) + dash(0, 125, 480, 125) + rect(0, 158, 480, 42, '#E5342B', 'opacity=".32"') + car(290, 218, 0, 'C', 100, 38) + '<path d="M300 199L282 160" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' + bike(90, 180) + arrow('M112 180H250', Y) + hit(278, 176) + '<path d="M112 172Q180 142 230 142H420" fill="none" stroke="#7dd87d" stroke-width="4" stroke-dasharray="10 8"/>',
   [('B', 'You, in the door zone'), ('C', 'Parked car, door opening')], 'Red is the door zone. The green line is the safer path, when traffic allows.'),
 'tracks': (rect(0, 60, 480, 190, '#3a3a3a') + line(0, 130, 480, 130, '#bbb', 5) + line(0, 165, 480, 165, '#bbb', 5) + bike(120, 220) + arrow('M142 218Q205 212 222 185V92', Y) + '<path d="M330 222Q400 180 460 158" fill="none" stroke="#E5342B" stroke-width="6" stroke-dasharray="12 9"/>' + '<path d="M388 190l18 18M406 190l-18 18" stroke="#E5342B" stroke-width="6"/>',
   [('B', 'You, turning to cross squarely')], 'Yellow is the safer way across. The red line shows a shallow angle that can trap a wheel.'),
 'bones': ('<g fill="none" stroke="#ddd" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><circle cx="240" cy="42" r="24"/><path d="M240 72V172M240 90L196 98 172 150 160 196M240 90l44 8 24 52 12 46M240 172l-26 60-4 66M240 172l26 60 4 66"/></g>'
   + ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{Y}"/>' + tag(x, y, n) for x, y, n in [(214, 92, 1), (160, 198, 2), (308, 150, 3), (258, 186, 4), (214, 244, 5)]),
   [('1', 'Collarbone'), ('2', 'Wrist and hand'), ('3', 'Elbow'), ('4', 'Hip'), ('5', 'Leg')], 'Common break points when a rider falls.'),
}
DEFS = '<defs>' + ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('ay', Y), ('ao', O))) + '</defs>'
def scene(name, title):
    body, key, note = SCENES[name]
    svg = f'<svg viewBox="0 0 480 310" role="img" aria-label="Diagram: {title}. {note}">{DEFS}<rect width="480" height="310" fill="#20301f"/>{body}</svg>' if name != 'bones' else f'<svg viewBox="0 0 480 310" role="img" aria-label="Diagram: {title}. {note}">{body}</svg>'
    keys = ''.join(f'<li><b>{k}</b>{v}</li>' for k, v in key)
    return f'<div class="scene">{svg}<div><ul class="key{" all" if name == "bones" else ""}">{keys}</ul><p>{note}</p></div></div>'
