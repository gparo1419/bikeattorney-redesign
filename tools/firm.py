# Firm, legal and utility pages. Each: slug, group, nav label, H1, meta description, lead, body HTML, extra schema type
P = []
def page(slug, group, nav, h1, desc, lead, body, **kw): P.append(dict(slug=slug, group=group, nav=nav, h1=h1, desc=desc, lead=lead, body=body, **kw))
def vid(title, pts): return f'[[VIDEO|{title}|{"; ".join(pts)}]]'
def tip(who, t): return f'[[TIP|{who}|{t}]]'
def rel(*s): return '[[REL|' + ' '.join(s) + ']]'
def bio(initials, facts): return f'<div class="bio"><div class="pic"><span>{initials}</span><small>Headshot to come</small></div><dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts) + '</dl></div>'

page('about-us', 'about', 'About us', 'About BikeAttorney.com', 'Meet the Boston team behind BikeAttorney.com: attorneys and cycling advocates who represent injured riders across Massachusetts.',
 'BikeAttorney.com is the cycling injury practice of Jeffrey Glassman Injury Lawyers in Boston. We represent injured cyclists across Massachusetts and work with riders and advocates to make streets safer. The consultation is free, and there is no fee unless we are successful.',
 '''<h2>Who we are</h2><p>Attorneys Andrew Fischer, Michael D'Isola and Jeffrey Glassman handle the legal work. Richard Fries and Peter Cheung bring decades of riding, advocacy and video work. Between them, the team knows both the courtroom and the bike lane.</p>
[[G|steps|How we work with you|Free call or visit;We investigate the crash;We deal with the insurers;We negotiate;We go to trial if we need to|]]
<h2>What we do for cyclists</h2><ul><li>Find every insurance policy that may apply</li><li>Preserve the bike, video and records</li><li>Meet you at home or in the hospital if you can't travel</li><li>Explain each step in plain English</li></ul>
<h2>Beyond individual cases</h2><p>Andrew Fischer has helped write cycling legislation and filed briefs for cycling groups. Two rulings and settlements we're proud of are on our <a href="case-results.html">case results page</a>, including one that led State Police to agree to training on bicycle law.</p>'''
 + vid('Meet the BikeAttorney.com team', ['Why we ride', 'What we do after a crash', 'What to expect on your first call']) + tip('R', 'How advocates and lawyers work together') + rel('andrew-fischer', 'richard-fries', 'case-results', 'testimonials'), schema='AboutPage')

page('andrew-fischer', 'about', 'Andrew Fischer', 'Andrew Fischer', 'Attorney Andrew Fischer has represented injured Massachusetts cyclists since 1981 and helped shape state bicycle law.',
 'Andrew Fischer has represented injured cyclists since 1981. He is a former president of MassBike, has helped write bicycle legislation in Massachusetts, and has tried dozens of cases to verdict.',
 bio('AF', [('Role', 'Cycling injury attorney, Of Counsel'), ('Law school', 'Suffolk University Law School, J.D., 1980'), ('College', 'University of Pennsylvania, B.A., 1971'), ('Cycling law', 'Bicycle Litigation Group, American Association for Justice')])
 + '''<h2>A career spent with cyclists</h2><p>Before joining the firm, Andrew practiced at Jason &amp; Fischer. His cases have involved doorings, turning vehicles, road defects, and police who misunderstood a cyclist's right to the road.</p>
<h2>Changing the rules of the road</h2><ul><li>Helped write legislation protecting Massachusetts cyclists</li><li>Wrote friend-of-the-court briefs for cycling groups</li><li>Served on MassBike's board and as its president</li><li>Served on the Brookline Bicycle Advisory Committee</li></ul>
<h2>Two cases about the right to ride</h2><p>In <i>Damon v. Hukowicz</i>, a cyclist challenged how police treated him for using the full lane on Route 9 in Hadley. In <i>Kopacz v. Wosny</i>, the settlement included State Police training on bicycle law.</p>'''
 + vid('Andrew Fischer on your right to the road', ['The Hadley case', 'How the 4-foot law changes claims', 'What to do if police get it wrong']) + tip('R', 'Working with Andrew on safer streets') + rel('massachusetts-bicycle-laws', 'case-results', 'cycling-in-massachusetts-dangerous-motorists-fail-to-yield', 'michael-d-isola'), person=dict(jobTitle='Attorney', alumniOf=['Suffolk University Law School', 'University of Pennsylvania'], sameAs=['https://www.linkedin.com/in/andrewfischer1']))

page('michael-d-isola', 'about', "Michael D'Isola", "Michael D'Isola", "Attorney Michael D'Isola represents injured cyclists and other accident victims in Massachusetts state and federal courts.",
 "Michael D'Isola is a trial attorney who has represented hundreds of injured clients in state and federal courts across Massachusetts, including people hurt in motor vehicle, product, premises and medical cases.",
 bio('MD', [('Role', 'Trial attorney'), ('Law school', 'Suffolk University Law School, J.D., 1986'), ('College', 'Boston College')])
 + '''<h2>Practice</h2><ul><li>Bicycle and motor vehicle accidents</li><li>Defective products</li><li>Unsafe property</li><li>Medical malpractice</li></ul>
<h2>What that means for a cyclist</h2><p>Bike cases often cross several areas. A single crash can involve a driver, a road contractor and a failed part. Experience in all three helps find each responsible party.</p>'''
 + vid("Michael D'Isola on preparing a case for trial", ['Why preparation drives settlement', 'What a trial looks like', 'How long it takes']) + tip('P', 'Documenting a crash for your lawyer') + rel('bicycle-defects', 'vehicle-bicycle-collisions', 'case-results', 'andrew-fischer'), person=dict(jobTitle='Attorney', alumniOf=['Suffolk University Law School', 'Boston College']))

page('jeffrey-s-glassman', 'about', 'Jeffrey S. Glassman', 'Jeffrey S. Glassman', 'Jeffrey S. Glassman founded his Boston injury firm in 1995. He is a cyclist and has ridden the Pan-Mass Challenge.',
 'Jeffrey S. Glassman is the managing partner of Jeffrey Glassman Injury Lawyers, which he opened in Boston on February 14, 1995. He is a cyclist and has ridden the Pan-Mass Challenge and the Bikes Not Bombs Bike-A-Thon.',
 bio('JG', [('Role', 'Founder and managing partner'), ('College', 'Syracuse University, B.S.'), ('Recognition', 'Super Lawyers; Multi-Million Dollar Advocates Forum')])
 + '''<h2>Leading the firm</h2><p>Jeffrey built the firm to represent injured people across Massachusetts. Its cycling practice grew from a shared interest in riding and a belief that cyclists are often treated unfairly by insurers.</p>
<h2>On the bike</h2><p>He rides for causes as well as for fun, and the firm supports local cycling events, groups and riders through the year.</p>'''
 + vid('Why Jeffrey Glassman started a cycling practice', ['His own riding', 'The Pan-Mass Challenge', 'What the firm does for cyclists']) + tip('R', 'Riding the Pan-Mass Challenge') + rel('about-us', 'cycling-events', 'bikes-not-bombs-bike-a-thon', 'andrew-fischer'), person=dict(jobTitle='Managing Partner', alumniOf=['Syracuse University']))

page('richard-fries', 'about', 'Richard Fries', 'Richard Fries', 'Richard Fries is a cycling advocate, former elite racer and former MassBike director who hosts our safety videos.',
 'Richard Fries is the firm\'s Director of Strategic Partnerships and Cycling Advocacy. He has been riding for more than 50 years, has raced at an elite level, led MassBike as executive director, and hosts our cycling safety videos.',
 bio('RF', [('Role', 'Director of Strategic Partnerships and Cycling Advocacy'), ('Advocacy', 'Former executive director, MassBike'), ('Media', 'Co-founder, The Ride Magazine; race announcer and commentator'), ('Events', '19 years with the Best Buddies Challenge as cycling director')])
 + '''<h2>What Richard brings to the team</h2><p>He knows how crashes unfold from the saddle, how streets get changed and how to explain both. He started the firm's Domestique program and works with cycling groups across the region.</p>
<h2>Watch his safety lessons</h2><ul><li><a href="commercial-truck-collision-with-a-bicyclist.html">The Blind Spot</a></li><li><a href="hit-and-run-bicycle-accidents.html">Hit and Run</a></li><li><a href="potholes-causing-bicycle-accidents.html">The Pothole Trap</a></li><li><a href="pedestrian-related-bicycle-accidents.html">Shared Use Paths</a></li><li><a href="poorly-marked-bike-lanes-that-cause-bike-accidents.html">Road Markings</a></li></ul>
[[VIDEO|@vKlPs8QNKwY|Four Fundamentals of Bike Rider Safety]]''' + tip('R', 'The one habit that prevents the most crashes') + rel('peter-cheung', 'cycling-safety', 'dooring', 'top-causes'), person=dict(jobTitle='Director of Strategic Partnerships and Cycling Advocacy', sameAs=['https://www.jeffreysglassman.com/richard-fries.html']))

page('peter-cheung', 'about', 'Peter Cheung', 'Peter Cheung', 'Peter Cheung is a Boston cycling advocate and videographer behind the Boston Ghost Bike Project and our safety videos.',
 'Peter Cheung is the firm\'s Executive Videographer and Cycling Ambassador. He started the Boston Ghost Bike Project in 2015, has organized Boston Bike Party since 2013, and was named a MassBike Advocate of the Year in 2020.',
 bio('PC', [('Role', 'Executive Videographer and Cycling Ambassador'), ('Advocacy', 'Boston Cyclists Union board; Boston Ghost Bike Project'), ('Community', 'Boston Bike Party organizer'), ('Video', 'About 30 years of experience')])
 + '''<h2>Remembering riders</h2><p>Ghost bikes are white memorial bicycles placed where a cyclist was killed. Peter's work helps families and riders gather, and keeps attention on dangerous streets.</p>
<h2>Bringing riders together</h2><p>Originally from Aruba, Peter is a familiar face at Boston group rides, where people of all levels are welcome.</p>'''
 + vid('A ride through Boston with Peter Cheung', ['Boston Bike Party', 'Why ghost bikes matter', 'How to join a ride']) + tip('P', 'Feeling welcome on your first group ride') + rel('richard-fries', 'group-riding', 'bike-organizations', 'massachusetts-avenue'), person=dict(jobTitle='Executive Videographer and Cycling Ambassador', sameAs=['https://www.jeffreysglassman.com/peter-cheung.html']))

RES = [('$2.5 million', 'Settlement for an injured cyclist', 'A recovery for a cyclist seriously hurt by a negligent driver.', 'vehicle-bicycle-collisions', 'Vehicle collisions'),
 ('$767,500', 'Right-turn collision', 'A driver turned across a cyclist\'s path. She needed shoulder surgeries and suffered a head injury.', 'right-turn-bicycle-accidents', 'Right-turning vehicles'),
 ('$502,000', 'Forced off the road', 'A driver knocked a cyclist off balance and sent the rider into a tree. The case settled at mediation.', 'narrow-roadways-with-no-shoulder', 'Close passes'),
 ('$250,000', 'Unmarked loam in the road', 'A contractor left a pile of loam in the travel lane on Trapelo Road in Belmont. The case settled at trial.', 'construction-debris-in-bike-lanes-that-cause-bike-accidents', 'Construction debris'),
 ('$200,000', 'Road construction defect', 'A cyclist was hurt by a construction hole hidden under leaves. A contractor and subcontractor shared the payment.', 'construction-zone-bicycle-accidents', 'Construction zones'),
 ('$187,500', 'Cyclist hit by a car', 'A recovery for a cyclist struck by a driver.', 'vehicle-bicycle-collisions', 'Vehicle collisions'),
 ('$150,000', 'Dooring by a cab passenger', 'A cyclist was pinned between a cab door and a parked car on Commonwealth Avenue.', 'bicycle-dooring-accidents', 'Dooring claims')]
page('case-results', 'top', 'Results', 'Bicycle Accident Case Results', 'Selected bicycle accident recoveries, from a $2.5 million settlement to road defect and dooring cases in Massachusetts.',
 'Here are selected results for injured cyclists, along with two civil rights cases that helped define a rider\'s right to the road. Every case is different. Prior results do not guarantee a similar outcome.',
 '<h2>Recoveries for injured riders</h2><div class="reslist">' + ''.join(f'<div><b class="amt">{a}</b><h3>{t}</h3><p>{d}</p><a class="more" href="{s}.html">{l}</a></div>' for a, t, d, s, l in RES) + '</div><p class="disc">Prior results do not guarantee a similar outcome.</p>'
 + '''<h2>Cases about the right to ride</h2><p><b>Damon v. Hukowicz.</b> This case dealt with a cyclist's right to use the full travel lane on Route 9 in Hadley.</p><p><b>Kopacz v. Wosny.</b> The settlement included an agreement that State Police would receive training on bicycle law.</p>
[[G|steps|What shapes the value of a case|How badly you were hurt;How clear the fault is;How your life and work changed;How much insurance there is;How strong the evidence is|]]'''
 + vid('How a bike accident case is valued', ['The five factors', 'Why early offers are low', 'What evidence adds']) + tip('P', 'Photos that made a difference in real cases') + rel('testimonials', 'massachusetts-bicycle-accidents', 'andrew-fischer', 'contact-us'), schema='CollectionPage')

T = [('The settlement was big enough that I was able to finance and start my own bicycle delivery service.', 'James Bachez', 'Founder, BostonCollectiveDelivery.com'),
 ('They guided me through the confusion of health insurance and car insurance… pushing through the low offers to full recompense.', 'Allen Parmelee', ''),
 ('They navigated my case with grace, expertise, confidence and authority.', 'Kirsten Sims', ''),
 ('They went above the call of duty by making a house call when I was immobile.', 'Jonathan Barnardo', 'Architectural designer')]
page('testimonials', 'about', 'Testimonials', 'Client Testimonials', 'What injured cyclists say about working with Andrew Fischer, Jeffrey Glassman and the BikeAttorney.com team.',
 'These are the words of cyclists we have represented. Their experiences are their own, and no result can be promised in any case.',
 '<h2>In their words</h2><div class="quotes">' + ''.join(f'<figure><blockquote>{q}</blockquote><figcaption><b>{n}</b>{r}</figcaption></figure>' for q, n, r in T) + '</div>'
 + '''<h2>What clients can expect</h2><ul><li>A free first conversation</li><li>Straight answers about your options</li><li>Help with insurance forms and calls</li><li>House or hospital visits when you can't travel</li></ul>'''
 + vid('A client tells their story', ['What happened', 'Getting through recovery', 'Working with the team']) + tip('P', 'Helping injured riders get back on the bike') + rel('case-results', 'about-us', 'andrew-fischer', 'contact-us'))

page('contact-us', 'top', 'Contact', 'Contact a Bicycle Accident Lawyer', 'Free case review for injured Massachusetts cyclists. Call 617-777-7777, text 617-744-7777 or send us your story.',
 'Call 617-777-7777 or text 617-744-7777 for a free case review. We represent injured cyclists throughout Massachusetts, and there is no fee unless we are successful. If you can\'t come to us, we can visit you at home or in the hospital.',
 '''[[FORM]]<h2>Visit or call</h2><ul class="plain"><li><b>Call</b> <a href="tel:+16177777777">617-777-7777</a></li><li><b>Text</b> <a href="sms:+16177447777">617-744-7777</a></li><li><b>Office</b> 1 International Pl, 18th Floor, Boston, MA 02110</li></ul>
[[G|steps|What to have ready|Police report or its number;Photos and video;Your auto and health insurance cards;Names of doctors and witnesses;The bike, left as it is|]]
<h2>Is it urgent?</h2><p>Yes, if a road defect may have caused your crash. Written notice is generally due within 30 days. Video can also be erased within days.</p>'''
 + vid('What happens when you call us', ['Questions we ask', 'What we can tell you on day one', 'Next steps']) + tip('R', 'What to write down before you call') + rel('faqs', 'about-us', 'massachusetts-bicycle-accidents', 'insurance-for-bikes'), schema='ContactPage')

C = {'Suffolk': 'Boston, Jamaica Plain, Revere', 'Middlesex': 'Cambridge, Framingham, Lowell, Malden, Newton, Somerville, Waltham', 'Norfolk': 'Brookline, Quincy, Weymouth', 'Essex': 'Haverhill, Lawrence, Lynn, Salem', 'Plymouth': 'Brockton, Plymouth', 'Bristol': 'Fall River, Taunton', 'Worcester': 'Fitchburg, Leominster, Worcester'}
page('locations', 'about', 'Areas we serve', 'Areas We Serve in Massachusetts', 'We represent injured cyclists across Massachusetts, from Boston and Cambridge to Worcester, Lowell, Plymouth and Fall River.',
 'Our office is in downtown Boston, and we represent injured cyclists in every part of Massachusetts. State law is the same everywhere, but police records, road owners and local bike rules differ from town to town.',
 '<h2>Counties and communities</h2><div class="reslist">' + ''.join(f'<div><h3>{k} County</h3><p>{v} and nearby towns</p></div>' for k, v in C.items()) + '</div>'
 + '''[[G|compare|What changes by town|Police report=Local or State Police;Road defect notice=City, town, MassDOT or DCR;Sidewalk riding=Local rules may ban it;E-bikes on paths=Local rules may limit them|]]
<h2>Can't travel?</h2><p>We can meet by phone or video, or visit you at home or in the hospital.</p>'''
 + vid('Riding across Massachusetts', ['Rail trails', 'City streets', 'Rural roads']) + tip('R', 'Favorite rides across the state') + rel('boston-cycling-injuries', 'massachusetts-bicycle-accidents', 'riding-trails', 'contact-us'))

DRAFT = '<p class="draft">Draft wording for the new site. The firm needs to approve it before launch.</p>'
page('disclaimer', 'legal', 'Disclaimer', 'Disclaimer', 'Important information about using BikeAttorney.com, including attorney advertising and attorney-client relationships.',
 'This website gives general information about Massachusetts law. It is not legal advice for your situation, and using it does not make you a client of the firm.',
 DRAFT + '''<h2>General information only</h2><p>Laws change and every case is different. Pages may not reflect the latest law. Talk to a licensed attorney before you act on anything here.</p>
<h2>No attorney-client relationship</h2><p>Sending a form, email, text or voicemail does not create an attorney-client relationship. Messages may not be secure, so please don't send confidential information until we have agreed in writing to represent you.</p>
<h2>Prior results</h2><p>Prior results do not guarantee a similar outcome.</p>
<h2>Links to other sites</h2><p>We link to other websites for convenience. We don't control them, and a link is not an endorsement.</p>
<h2>No warranty</h2><p>The site is provided as it is. To the extent the law allows, the firm is not liable for losses from relying on it.</p>
<h2>Where we practice</h2><p>We practice in Massachusetts and don't seek to represent anyone where the site would not meet local rules for attorney advertising.</p>
<h2>Using our content</h2><p>Please ask for permission before copying content from this site.</p>''')
page('privacy-policy', 'legal', 'Privacy policy', 'Privacy Policy', 'What information BikeAttorney.com collects through forms, calls and analytics, and how it is used.',
 'This page explains, in plain terms, what information this website may collect, how it is used and the choices you have.',
 DRAFT.replace('Draft wording for the new site.', 'Placeholder draft. The current policy on bikeattorney.com remains the official one.') + '''<h2>What you send us</h2><p>If you contact us, we receive what you choose to share, such as your name, phone number, email address and details of your crash. We use it to respond and to decide whether we can help.</p>
<h2>What is collected automatically</h2><p>Like most sites, our hosting provider records basic technical information, such as your IP address, browser and the pages you visit. If analytics or advertising tools are added at launch, they need to be listed here.</p>
<h2>On your own device</h2><p>The crash checklist on our home page saves your ticks in your browser. It isn't sent to us.</p>
<h2>Videos</h2><p>Playing a video loads it from YouTube, which has its own privacy policy.</p>
<h2>Your choices</h2><p>To ask what we hold about you, or to have it corrected or deleted, call 617-777-7777. See also <a href="your-privacy-choices.html">Your Privacy Choices</a>.</p>''')
page('cookie-policy', 'legal', 'Cookie policy', 'Cookie Policy', 'How BikeAttorney.com uses cookies and similar storage, and how to control them in your browser.',
 'Cookies are small files that a website saves in your browser. This page explains what the new site uses and how you can control it.',
 DRAFT.replace('Draft wording for the new site.', 'Placeholder draft. The current policy on bikeattorney.com remains the official one.') + '''<h2>What this version uses</h2><p>The staging site sets no advertising or analytics cookies of its own. The home page checklist uses your browser's local storage to remember your ticks.</p>
<h2>Content from others</h2><p>Fonts load from Google, and videos play from YouTube's privacy-enhanced player. These services may process technical data, such as your IP address.</p>
<h2>Controlling cookies</h2><p>You can block or delete cookies and stored data in your browser's settings. The site will still work.</p>
<h2>If tools are added</h2><p>Analytics, call tracking or advertising tools added at launch need to be listed here with their purpose.</p>''')
page('your-privacy-choices', 'legal', 'Your privacy choices', 'Your Privacy Choices', 'How to ask BikeAttorney.com about your personal information, opt out of messages or make a privacy request.',
 'You can ask us what personal information we hold about you, ask us to correct or delete it, and tell us to stop contacting you.',
 DRAFT.replace('Draft wording for the new site.', 'Placeholder draft. The current page on bikeattorney.com remains the official one.') + '''<h2>How to make a request</h2><p>Call <a href="tel:+16177777777">617-777-7777</a> or write to 1 International Pl, 18th Floor, Boston, MA 02110. Tell us what you would like us to do.</p>
<h2>What to include</h2><ul><li>Your name and how to reach you</li><li>What you're asking for</li><li>The phone or email you used with us</li></ul>
<h2>Limits</h2><p>We may need to keep some records, for example to meet legal and professional duties or because you are a client. We'll tell you if that applies.</p>''')
page('sitemap', 'legal', 'Site map', 'Site Map', 'Every page on BikeAttorney.com, grouped by topic: accident types, injuries, Boston streets, safety, laws and our team.',
 'Every page on this site, grouped by topic.', '[[SITEMAP]]')
