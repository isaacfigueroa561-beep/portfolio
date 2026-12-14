# Builds the static SEO landing pages (service pages + the website cost guide).
# Edit the copy in PAGES below, then run:  python3 scripts/build-pages.py
# Output: public/<slug>/index.html for every page, plus the matching sitemap entries.
import json, pathlib, html, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUBLIC = ROOT / 'public'
SITE = 'https://isaacfigueroa.com'
TODAY = datetime.date.today().isoformat()

def esc(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- shared pieces
WEB_STEPS = [
    ('A short call', 'Thirty minutes about your business, your customers, and what the site needs to do. You leave with a fixed quote and a timeline.'),
    ('Design', 'You see the key pages designed before anything is built, and we adjust until they are right.'),
    ('Build', 'I build it, test it on real phones, and set up the SEO basics, forms, and analytics.'),
    ('Launch', 'We go live, I set it up with Google, and you get a short walkthrough of everything.'),
]
CREATIVE_STEPS = [
    ('Pick a package', 'Choose a package online and tell me about the series, event, or brand. You can start the same day.'),
    ('First draft', 'You get a first direction built around what you told me. If it misses, I redo it free.'),
    ('Revisions', 'We refine it together within the revision rounds in your package.'),
    ('Final files', 'You get every size, ready to use, and you own all of it.'),
]

LABELS = {
    'web-design-las-vegas': 'Web design in Las Vegas',
    'branding-las-vegas': 'Branding & logo design',
    'church-website-design': 'Church website design',
    'church-branding': 'Church branding',
    'sermon-series-graphics': 'Sermon series graphics',
    'client-portals': 'Client portals & automation',
    'website-cost-las-vegas': 'What a website costs',
}

# ---------------------------------------------------------------- page copy
PAGES = [
{
    'slug': 'web-design-las-vegas',
    'title': 'Web Design Las Vegas · Custom Websites · Isaac Figueroa',
    'desc': 'I design and build custom, fast websites for Las Vegas businesses and churches. From $3,000, SEO set up right, no contracts. Book a call.',
    'service': 'Web design', 'area': ['Las Vegas, NV', 'Henderson, NV', 'United States'],
    'eyebrow': 'Web design · Las Vegas',
    'h1': 'Web design in Las Vegas, <em>from first call to launch.</em>',
    'lede': 'I&rsquo;m Isaac, a Las Vegas web designer who also builds. I design your site, build it, set it up on Google, and hand you the keys. You work with me directly the whole way.',
    'cta': ('Book a website call', '/start/#website'),
    'proof': [('6+', 'Years designing'), ('500+', 'Organizations served'), ('$3k', 'Custom sites from'), ('EN/ES', 'English &amp; Spanish')],
    'intro_h2': 'A website that <em>does its job.</em>',
    'intro': [
        'A lot of small business sites look fine and do nothing. The phone number is buried, pages crawl on a phone, and Google can&rsquo;t tell what the business actually does or where it is.',
        'I build the other way around. First we decide what a visitor should do: book a call, buy, register, or come in. Then every page is designed to get them there, and built so search engines understand it.',
        'Because one person designs and codes it, nothing gets lost between a designer and a developer. The site you approve is the site that ships.',
    ],
    'includes_h2': 'What&rsquo;s included',
    'includes': [
        ('Custom design', 'Designed for your brand and your customers. Not a template with your logo dropped in.'),
        ('Mobile first', 'Every page is designed and tested on a phone first, because that is where most visitors find you.'),
        ('Fast and accessible', 'Lean code, compressed images, and readable color and type, so it loads quickly and works for everyone.'),
        ('SEO basics, done right', 'Titles, descriptions, a sitemap, structured data, and clean URLs on every page.'),
        ('Forms that reach you', 'Contact, quote, and booking forms that land in your inbox or your calendar.'),
        ('Yours to keep', 'You own the site and the domain. No 12-month contracts.'),
    ],
    'work_h2': 'Sites I&rsquo;ve <em>designed and built.</em>',
    'work': [
        ('/work/littlepilot-site-d.webp', 1200, 5519, 'Little Pilot website homepage', 'Little Pilot', 'A proof-first website for a growth agency behind 20+ food and beverage brands.', 'top'),
        ('/work/reframe/flow-d.webp', 1200, 750, 'Reframe 2027 conference website', 'Reframe 2027', 'A conference site with a cinematic video hero and ticket pricing that switches by phase on its own.', ''),
        ('/work/portal/d1.webp', 1200, 750, 'CRTVLY client portal dashboard', 'CRTVLY Client Portal', 'A request portal for churches that syncs straight to the design team&rsquo;s Trello.', ''),
    ],
    'steps': WEB_STEPS,
    'prices': [
        {'name': 'Website build', 'price': 'from $3,000', 'feature': True,
         'pitch': 'A custom-designed, fully built, mobile-ready website with the SEO basics done right.',
         'items': ['SEO build-out <b>+$750</b>: keyword research, service and location pages, Google Business Profile and Search Console setup',
                   'CMS <b>+$500</b>: edit your own text, events, and posts, with a short training video',
                   'Care plan <b>from $300/mo</b>: hosting, monitoring, fixes, and small changes',
                   'Fixed quote after a short call. 50% deposit to start'],
         'cta': ('Book a website call', '/start/#website')},
    ],
    'faqs': [
        ('How much does a website cost in Las Vegas?', 'My custom sites start at $3,000 for a site that is fully designed and built. The final price depends on how many pages you need and features like booking, payments, or logins. You get a fixed quote after a short call, so the number doesn&rsquo;t move. I wrote up <a href="/website-cost-las-vegas/">what drives website prices</a> if you want the full picture.'),
        ('How long does a website take?', 'It depends on the size of the site and how quickly content comes together. You get a timeline with your quote, and I keep you updated as we go.'),
        ('Will my site show up on Google?', 'Every site ships with the SEO basics: titles, descriptions, a sitemap, structured data, and fast pages. To compete for Las Vegas searches, the SEO build-out adds keyword research, service and location pages, and your Google Business Profile. Nobody can promise a #1 spot, and you should be wary of anyone who does.'),
        ('Can I update the site myself?', 'Yes. With the CMS add-on you can edit text, events, and posts yourself, and I record a short video that shows you how. Or I can handle updates on a care plan.'),
        ('Do you redesign existing websites?', 'Yes. I keep what is already working, including the page addresses Google knows, so you don&rsquo;t lose your rankings in the move.'),
        ('Do you only work with Las Vegas businesses?', 'No. I&rsquo;m based in Las Vegas and work with clients across the U.S. over video calls. I also work in English and Spanish.'),
    ],
    'related': ['client-portals', 'branding-las-vegas', 'church-website-design', 'website-cost-las-vegas'],
},
{
    'slug': 'branding-las-vegas',
    'title': 'Branding & Logo Design Las Vegas · Isaac Figueroa',
    'desc': 'Logo design and brand identity in Las Vegas: logo suite, colors, type, guidelines, and launch graphics for businesses and churches. From $3,000.',
    'service': 'Brand identity and logo design', 'area': ['Las Vegas, NV', 'Henderson, NV', 'United States'],
    'eyebrow': 'Branding · Las Vegas',
    'h1': 'Branding and logo design <em>in Las Vegas.</em>',
    'lede': 'Logos, color, type, and the rules that hold them together. Designed by a Las Vegas brand designer who has worked with more than 500 organizations, from churches to restaurants to service companies.',
    'cta': ('Start a brand', '/start/#signature'),
    'proof': [('6+', 'Years designing'), ('500+', 'Organizations served'), ('3&ndash;4', 'Weeks for a full brand'), ('100%', 'Files you own')],
    'intro_h2': 'A brand that <em>holds up everywhere.</em>',
    'intro': [
        'A logo is one piece. A brand is the whole system around it: the colors, the type, the patterns, and the rules that keep a hoodie, a truck door, a website, and an Instagram post looking like the same company.',
        'I design that system for how your brand actually gets used. For Spark Pro Services, a hands-on service company, that meant a mark built from four directional forms that reads from across a job site. For Chino Club, it meant high-voltage color loud enough to own a room.',
        'You get guidelines your team can follow without calling me, and files you own outright.',
    ],
    'includes_h2': 'What&rsquo;s in a Signature Brand',
    'includes': [
        ('Logo suite', 'A primary logo plus the supporting marks you need for small spaces, one-color use, and social avatars.'),
        ('Color and type', 'A palette and font pairing chosen to work on screens, in print, and on merch.'),
        ('Brand guidelines', 'A PDF that shows your team exactly how to use everything, with do&rsquo;s and don&rsquo;ts.'),
        ('Social templates', 'Ready-to-edit templates so every post looks like you, even when you make it yourself.'),
        ('Launch graphics', 'A set of launch graphics in the new brand, so you can announce it on day one.'),
        ('A real kickoff', 'A one-on-one kickoff call where we dig into who you are and who you need to reach.'),
    ],
    'work_h2': 'Brands I&rsquo;ve <em>built.</em>',
    'work': [
        ('/work/crtvly-guide-cover-800.webp', 800, 449, 'CRTVLY brand guidelines cover', 'CRTVLY', 'A 24-page identity for the creative team behind hundreds of church Sundays.', ''),
        ('/spark-showcase-1.webp', 1296, 2304, 'Spark Pro Services brand applications', 'Spark Pro Services', 'A modular mark and high-contrast system for a hands-on service company. <a href="/spark-pro/">See the brand guide</a>.', 'top'),
        ('/chino-new-1.webp', 1080, 1440, 'Chino Club event poster', 'Chino Club', 'Posters, totes, and signage loud enough to own a room.', ''),
        ('/billy-new-2.webp', 1080, 1350, 'Billy Brunch NYC hoodie', 'Billy Brunch NYC', 'A soft teal brand and merch that feels like a boutique find.', ''),
    ],
    'steps': CREATIVE_STEPS,
    'prices': [
        {'name': 'Signature Brand', 'price': '$3,000', 'feature': True,
         'pitch': 'Your brand, built to last.',
         'items': ['Logo suite, colors, and fonts', 'Brand guidelines PDF', 'Social media templates', 'Launch graphic set in the new brand', '1-on-1 kickoff call', '3&ndash;4 weeks &middot; 50% deposit to start'],
         'cta': ('Start Signature', '/start/#signature')},
        {'name': 'Campaign', 'price': '$1,800', 'feature': False,
         'pitch': 'Already have a brand? One full launch, everywhere.',
         'items': ['1 key graphic in every size', '5-post social rollout plus stories', 'Email header and web banner', 'Print flyer or poster', '30-second motion bumper'],
         'cta': ('Start a Campaign', '/start/#campaign')},
    ],
    'faqs': [
        ('How much does logo design cost in Las Vegas?', 'A full brand identity with me, the Signature Brand, is $3,000. It includes the logo suite, colors, fonts, guidelines, social templates, and launch graphics. If you only need a logo refresh, tell me on a call and I&rsquo;ll quote it.'),
        ('How long does a brand identity take?', 'Three to four weeks for a Signature Brand, from kickoff call to final files.'),
        ('Do I own the logo and files?', 'Yes. Once the project is paid in full, you own the final files and can use them however you like.'),
        ('What if I don&rsquo;t like the first direction?', 'I redo it free. The first draft should match what you described, and if it misses, the redo is on me.'),
        ('Can you design merch and signage too?', 'Yes. Apparel, signage, and print are delivered print-ready and spec&rsquo;d for your printer.'),
        ('Do you work outside Las Vegas?', 'Yes. I&rsquo;m based in Las Vegas and work with brands across the U.S., in English and Spanish.'),
    ],
    'related': ['web-design-las-vegas', 'church-branding', 'sermon-series-graphics', 'client-portals'],
},
{
    'slug': 'church-website-design',
    'title': 'Custom Church Website Design · Isaac Figueroa',
    'desc': 'Custom church websites from a designer who has served 500+ ministries. Plan a visit, sermons, events, and giving, built so guests find you. From $3,000.',
    'service': 'Church website design', 'area': ['United States'],
    'eyebrow': 'Church websites',
    'h1': 'Church websites built for <em>the first-time guest.</em>',
    'lede': 'For most people, your website is their first visit to your church. I design and build church sites around that guest, and I&rsquo;ve spent six years designing for more than 500 ministries.',
    'cta': ('Book a website call', '/start/#website'),
    'proof': [('500+', 'Ministries served'), ('6+', 'Years in church media'), ('$3k', 'Custom sites from'), ('EN/ES', 'Bilingual sites')],
    'intro_h2': 'Designed for Sunday, <em>built for Monday.</em>',
    'intro': [
        'A guest should find your service times, address, and what to expect in seconds, on a phone, in a parking lot. Everything else on the site is there to help that person take the next step.',
        'Your staff should be able to post this week&rsquo;s sermon or a new event without calling a developer. So I build church sites that are simple to update, and I connect the giving, check-in, and event tools you already use instead of replacing them.',
        'I started in church media, designing for hundreds of ministries a year, so your site will match the look of your series and campaigns, not fight it.',
    ],
    'includes_h2': 'What a church site needs',
    'includes': [
        ('Plan a visit', 'Service times, location, parking, kids, and what to expect, all in one clear page.'),
        ('Sermons and media', 'A sermon archive that is easy to browse and easy for your team to keep current.'),
        ('Events and registration', 'Event pages and sign-ups. For Reframe 2027, ticket pricing switches by phase on its own.'),
        ('Giving', 'Links or embeds for the giving platform you already use, front and center.'),
        ('Staff-editable', 'With the CMS add-on, your team updates text, events, and sermons themselves.'),
        ('Found nearby', 'Built so Google understands where you are and when you meet, plus Google Business Profile setup.'),
    ],
    'work_h2': 'Church work I&rsquo;ve <em>designed and built.</em>',
    'work': [
        ('/work/reframe/flow-d.webp', 1200, 750, 'Reframe 2027 conference website', 'Reframe 2027 &middot; Victory Church', 'Key art, merch, and the website for a women&rsquo;s conference, with phase-based ticket pricing.', ''),
        ('/work/portal/d1.webp', 1200, 750, 'CRTVLY client portal dashboard', 'CRTVLY Client Portal', 'Churches request design work in three steps and track it in one place.', ''),
        ('/np-36.webp', 1440, 810, 'Sermon series graphic', 'Series and campaigns', 'Sermon series and event graphics for churches across the U.S.', ''),
    ],
    'steps': WEB_STEPS,
    'prices': [
        {'name': 'Church website', 'price': 'from $3,000', 'feature': True,
         'pitch': 'A custom-designed, fully built church site with the SEO basics done right.',
         'items': ['CMS <b>+$500</b>: your staff edits sermons, events, and text, with a training video',
                   'SEO build-out <b>+$750</b>: keyword research, location pages, Google Business Profile and Search Console',
                   'Care plan <b>from $300/mo</b>: hosting, monitoring, fixes, and small changes',
                   'Fixed quote after a short call. 50% deposit to start'],
         'cta': ('Book a website call', '/start/#website')},
    ],
    'faqs': [
        ('How much does a church website cost?', 'Custom church sites start at $3,000. Most churches add the CMS (+$500) so staff can update sermons and events themselves. You get a fixed quote after a short call.'),
        ('Will it work with our giving and check-in tools?', 'Yes. I connect the giving, event, and check-in platforms you already use, so nothing changes for your people or your finance team.'),
        ('Can our staff update the site without a developer?', 'Yes, with the CMS add-on. I also record a short training video so new staff and volunteers can learn it later.'),
        ('Can the site match our sermon series graphics?', 'Yes. I design series and campaign graphics too, so the site and the series can share one look. See <a href="/sermon-series-graphics/">sermon series graphics</a>.'),
        ('Do you build bilingual church websites?', 'Yes. I work in English and Spanish and can build a site that serves both congregations.'),
        ('Do you only work with churches in Las Vegas?', 'No. I work with churches across the U.S. over video calls.'),
    ],
    'related': ['church-branding', 'sermon-series-graphics', 'web-design-las-vegas', 'website-cost-las-vegas'],
},
{
    'slug': 'church-branding',
    'title': 'Church Branding & Logo Design · Isaac Figueroa',
    'desc': 'Church logo design and branding: logo suite, colors, type, and guidelines your volunteers can actually follow. From a designer who has served 500+ ministries.',
    'service': 'Church branding and logo design', 'area': ['United States'],
    'eyebrow': 'Church branding',
    'h1': 'Church branding and logo design, <em>made to be used.</em>',
    'lede': 'A church brand gets used by dozens of volunteers every week, on slides, social, signage, and merch. I design church identities that hold up under that, from a background of more than 500 ministries.',
    'cta': ('Start a church brand', '/start/#signature'),
    'proof': [('500+', 'Ministries served'), ('6+', 'Years in church media'), ('3&ndash;4', 'Weeks for a full brand'), ('100%', 'Files you own')],
    'intro_h2': 'More than <em>a logo.</em>',
    'intro': [
        'A church logo has to work on a stage screen, a kids check-in sticker, a hoodie, and a sign out front. It also has to survive being used by volunteers who weren&rsquo;t in the room when it was designed.',
        'So I design the whole system: the mark, the colors, the type, and clear guidelines and templates, so your media team and volunteers can make on-brand work every week without guessing.',
        'I built the identity for CRTVLY, the creative team behind hundreds of church Sundays, and the campaign and merch for Victory Church&rsquo;s Reframe 2027 conference.',
    ],
    'includes_h2': 'What&rsquo;s included',
    'includes': [
        ('Logo suite', 'A primary logo plus supporting marks for small spaces, one-color use, and social avatars.'),
        ('Color and type', 'A palette and fonts that work on stage screens, in print, and on merch.'),
        ('Brand guidelines', 'A PDF your staff and volunteers can follow, with clear do&rsquo;s and don&rsquo;ts.'),
        ('Social templates', 'Templates your team can edit every week and still stay on brand.'),
        ('Launch graphics', 'Graphics to introduce the new brand to your church on day one.'),
        ('Ministry logos', 'Kids, youth, groups, and other ministry marks can be added. I&rsquo;ll quote them with your brand.'),
    ],
    'work_h2': 'Church and ministry <em>brand work.</em>',
    'work': [
        ('/work/crtvly-guide-logo-800.webp', 800, 449, 'CRTVLY logo and asterisk mark', 'CRTVLY', 'The identity for a creative team that serves churches: mark, palette, type, and rules for every surface.', ''),
        ('/work/reframe-keyart.webp', 1600, 900, 'Reframe 2027 key art', 'Reframe 2027 &middot; Victory Church', 'Key art for a women&rsquo;s conference, carried across slides, social, and the website.', ''),
        ('/work/vc-hoodie.webp', 900, 991, 'Victory Church merch hoodie', 'Victory Church merch', 'A collegiate merch line for the conference, delivered print-ready.', ''),
    ],
    'steps': CREATIVE_STEPS,
    'prices': [
        {'name': 'Signature Brand', 'price': '$3,000', 'feature': True,
         'pitch': 'Your church&rsquo;s brand, built to last.',
         'items': ['Logo suite, colors, and fonts', 'Brand guidelines PDF', 'Social media templates', 'Launch graphic set in the new brand', '1-on-1 kickoff call', '3&ndash;4 weeks &middot; 50% deposit to start'],
         'cta': ('Start Signature', '/start/#signature')},
    ],
    'faqs': [
        ('How much does a church logo cost?', 'A full church brand, the Signature Brand, is $3,000: logo suite, colors, fonts, guidelines, social templates, and launch graphics. Ministry logos for kids, youth, or groups can be added and are quoted with your brand.'),
        ('How long does a church rebrand take?', 'Three to four weeks from the kickoff call to final files.'),
        ('Can our volunteers use the brand without breaking it?', 'That is the point of the guidelines and templates. They show exactly how to use the logo, colors, and type, and the templates give volunteers a head start every week.'),
        ('Do you design church merch?', 'Yes. Apparel and print are delivered print-ready and spec&rsquo;d for your printer.'),
        ('Do we own the files?', 'Yes. Once the project is paid in full, you own the final files.'),
        ('Do you work with churches outside Las Vegas?', 'Yes, across the U.S., in English and Spanish.'),
    ],
    'related': ['sermon-series-graphics', 'church-website-design', 'branding-las-vegas', 'web-design-las-vegas'],
},
{
    'slug': 'sermon-series-graphics',
    'title': 'Sermon Series Graphics & Church Campaigns · Isaac Figueroa',
    'desc': 'Custom sermon series graphics sized for slides, social, and YouTube. Essentials $1,100 for two pieces, Campaign $1,800 for a full rollout.',
    'service': 'Sermon series and church campaign graphics', 'area': ['United States'],
    'eyebrow': 'Sermon series &amp; campaigns',
    'h1': 'Sermon series graphics, <em>every size, one look.</em>',
    'lede': 'Custom key art for your next series or event, delivered in every size your team needs: slides, title slide, lower thirds, social, stories, and YouTube.',
    'cta': ('Start Essentials', '/start/#essentials'),
    'proof': [('500+', 'Ministries served'), ('1,000+', 'Assets delivered'), ('5', 'Business days, Essentials'), ('EN/ES', 'English &amp; Spanish')],
    'intro_h2': 'Designed to get people <em>in the room.</em>',
    'intro': [
        'I started in church media, designing series and events for hundreds of ministries a year. That taught me to move fast without letting the craft slip, and that a series graphic has to work everywhere at once.',
        'So every piece comes as a full set. Your slides, lower thirds, social posts, stories, and YouTube thumbnail all match, and your team isn&rsquo;t stuck resizing on a Saturday night.',
        'You can buy a package online and start today. If the first draft isn&rsquo;t right, I redo it free.',
    ],
    'includes_h2': 'Every graphic comes in',
    'includes': [
        ('Slides', 'Main slide and title slide, sized for your stage screens.'),
        ('Lower thirds', 'For your livestream and service graphics.'),
        ('Social post', 'A feed post ready for Instagram and Facebook.'),
        ('Story', 'A vertical version for stories and reels.'),
        ('YouTube thumbnail', 'So the series looks consistent in your sermon archive.'),
        ('Campaign extras', 'Campaign adds a 5-post rollout, email header, web banner, print piece, and a 30-second motion bumper.'),
    ],
    'work_h2': 'Recent <em>series and events.</em>',
    'work': [
        ('/np-36.webp', 1440, 810, 'Sermon series graphic', 'Sermon series', 'Key art for a sermon series, sized for every screen.', ''),
        ('/np-33.webp', 1440, 810, 'Christmas event graphic', 'Christmas', 'A Christmas service graphic for slides and social.', ''),
        ('/np-32.webp', 1440, 810, 'Welcome campaign graphic', 'Welcome campaign', 'A welcome campaign for new guests.', ''),
        ('/work/reframe-reg-1.webp', 860, 1075, 'Reframe 2027 registration post', 'Reframe 2027', 'Part of a five-post registration rollout for a conference.', 'top'),
    ],
    'steps': CREATIVE_STEPS,
    'prices': [
        {'name': 'Essentials', 'price': '$1,100', 'feature': False,
         'pitch': 'Two pieces, done right.',
         'items': ['2 key graphics, like a sermon series and an event', 'Each one sized for slides, title slide, lower third, social post, story, and YouTube thumbnail', '2 revision rounds', '5 business days'],
         'cta': ('Start Essentials', '/start/#essentials')},
        {'name': 'Campaign', 'price': '$1,800', 'feature': True,
         'pitch': 'One full launch, everywhere.',
         'items': ['1 key graphic in every size', '5-post social rollout plus stories', 'Email header and web banner', 'Print flyer or poster', '30-second motion bumper', '3 revision rounds, 10 business days'],
         'cta': ('Start a Campaign', '/start/#campaign')},
    ],
    'faqs': [
        ('How much do sermon series graphics cost?', 'Essentials is $1,100 for two key graphics, each in every size. Campaign is $1,800 for one series or event rolled out everywhere: social, email, web, print, and motion.'),
        ('How fast can I get them?', 'Essentials is delivered in 5 business days and Campaign in 10. The clock starts once I have your series details.'),
        ('What sizes do I get?', 'Slides, title slide, lower third, social post, story, and YouTube thumbnail for every key graphic.'),
        ('What if I don&rsquo;t like the first draft?', 'I redo it free. After that, your package includes the revision rounds listed.'),
        ('Can you design in Spanish?', 'Yes. I design in English and Spanish, including bilingual series.'),
        ('Do I own the graphics?', 'Yes. Once paid, you own every file and can use it however you like.'),
    ],
    'related': ['church-branding', 'church-website-design', 'branding-las-vegas', 'web-design-las-vegas'],
},
{
    'slug': 'client-portals',
    'title': 'Custom Client Portals & Automation · Isaac Figueroa',
    'desc': 'Custom client portals, booking-to-payment flows, and automations for small businesses, built around how you work, with Stripe, Trello, and email. From $5,000.',
    'service': 'Custom client portal and business automation development', 'area': ['Las Vegas, NV', 'United States'],
    'eyebrow': 'Client portals &amp; automation',
    'h1': 'Client portals and automations, <em>built around how you work.</em>',
    'lede': 'A branded place where your clients send requests, pay, track progress, and get their files. Plus the automations that move work along so you aren&rsquo;t copying and pasting all day.',
    'cta': ('Book a systems call', '/start/#systems'),
    'proof': [('2', 'Live products I built'), ('$5k', 'Custom systems from'), ('1', 'Person, design to code'), ('$300', 'Care plans from /mo')],
    'intro_h2': 'Less email, <em>more done.</em>',
    'intro': [
        'Most small businesses run on email threads, spreadsheets, and memory. Requests get lost, invoices go out late, and clients keep asking where things stand.',
        'I build the system that replaces that. For CRTVLY I designed and built a portal where churches request design work in three steps, follow its progress, and find every final in one place, while each request lands on the design team&rsquo;s Trello board automatically.',
        'I also built Houraly, a time tracking, client, and invoicing app I run my own business on every week. If an off-the-shelf tool already fits your business, I&rsquo;ll tell you. When it doesn&rsquo;t, I build exactly what you need.',
    ],
    'includes_h2': 'What a system can include',
    'includes': [
        ('Client logins', 'A branded portal where each client sees their own requests, status, and files.'),
        ('Request and intake forms', 'Structured forms that collect everything you need the first time.'),
        ('Payments and deposits', 'Stripe checkout, deposits, and receipts built into the flow.'),
        ('Booking', 'Calls and appointments booked straight into your calendar.'),
        ('Automations', 'Forms, Stripe, Trello, and email talking to each other, so the busywork happens on its own.'),
        ('Dashboards', 'One place to see what came in, what is paid, and what is due.'),
    ],
    'work_h2': 'Systems I&rsquo;ve <em>designed and built.</em>',
    'work': [
        ('/work/portal/d1.webp', 1200, 750, 'CRTVLY client portal dashboard', 'CRTVLY Client Portal', 'Three-step requests, a client and an admin portal, and a live Trello sync.', ''),
        ('/work/portal/d4.webp', 1200, 750, 'CRTVLY portal request form', 'Request flow', 'Clients send a complete request in three steps, with no back-and-forth.', ''),
        ('/work/houraly/d1.webp', 1200, 750, 'Houraly time tracking dashboard', 'Houraly', 'Time tracking, clients, projects, and invoicing in one app. Live in production.', ''),
    ],
    'steps': [
        ('A short call', 'We walk through how work moves through your business today and where it breaks.'),
        ('Scope and quote', 'You get a written scope, a fixed price, and a timeline before anything starts.'),
        ('Design and build', 'I design the screens, build the system, and connect your tools.'),
        ('Launch and care', 'We go live, I train your team, and a care plan keeps it running.'),
    ],
    'prices': [
        {'name': 'Custom system', 'price': 'from $5,000', 'feature': True,
         'pitch': 'A client portal, booking-to-payment flow, or automation built around how your business actually runs.',
         'items': ['Scoped on a call, built fresh for you', 'Client logins, request forms, Stripe payments and deposits', 'Trello or email automations and dashboards', 'Care plan <b>from $300/mo</b>: hosting, monitoring, fixes, and small changes'],
         'cta': ('Book a systems call', '/start/#systems')},
    ],
    'faqs': [
        ('What is a client portal?', 'A private, branded website where your clients log in to send requests, pay, see progress, and download their files, instead of digging through email.'),
        ('How much does a custom client portal cost?', 'Custom systems start at $5,000. The price depends on the features and the tools it connects to. You get a fixed quote after a short call.'),
        ('Why custom instead of an off-the-shelf tool?', 'Sometimes off-the-shelf is the right answer, and I&rsquo;ll say so. Custom makes sense when your process is what sets you apart, or when you are paying for three tools that don&rsquo;t talk to each other.'),
        ('What tools can it connect to?', 'Stripe for payments, Trello for your team&rsquo;s boards, Google Calendar for booking, and email for notifications. Others are possible; we&rsquo;ll scope them on the call.'),
        ('Who keeps it running after launch?', 'A care plan covers hosting, monitoring, fixes, and small changes, starting at $300 a month.'),
        ('Can you add a portal to my existing website?', 'Yes. A portal can live alongside your current site, or I can build both together.'),
    ],
    'related': ['web-design-las-vegas', 'website-cost-las-vegas', 'branding-las-vegas', 'church-website-design'],
},
]

GUIDE = {
    'slug': 'website-cost-las-vegas',
    'title': 'How Much Does a Website Cost in Las Vegas? · Isaac Figueroa',
    'desc': 'What a website costs in Las Vegas: DIY builders, freelancers, and agencies compared, what drives the price, hidden costs, and what I charge.',
    'eyebrow': 'Guide · Website pricing',
    'h1': 'How much does a website cost <em>in Las Vegas?</em>',
    'lede': 'Straight answers from a Las Vegas web designer: what you&rsquo;re actually paying for, the costs people forget, and what I charge.',
    'sections': [
        ('The short answer', [
            'It depends on who builds it and what it needs to do. A do-it-yourself builder costs a monthly subscription plus your time. A custom site from a freelancer or agency is a one-time project fee, and the range is wide because the work is.',
            'For reference, my custom websites start at <b>$3,000</b> for a site that is fully designed, built, mobile-ready, and set up with the SEO basics. Custom systems like client portals start at <b>$5,000</b>.',
        ]),
        ('Three ways to get a website', [
            '<b>Do it yourself.</b> Builders like Wix and Squarespace are the cheapest way to get online. You pay a monthly plan and do the design, writing, and setup yourself. It&rsquo;s a good fit when you&rsquo;re just starting and your time is cheaper than a designer&rsquo;s.',
            '<b>Hire a freelancer.</b> One person designs and often builds the site. Prices vary a lot with experience. The upside is talking directly to the person doing the work. The risk is a freelancer who only designs, or only codes, and hands half the job to someone else.',
            '<b>Hire an agency.</b> A team with an account manager, designers, and developers. Agencies cost more because you&rsquo;re paying for the team and the overhead. It makes sense for large sites with many stakeholders.',
        ]),
        ('What actually drives the price', [
            '<ul><li><b>Number of unique page designs.</b> Ten pages that share one layout cost less than five pages that are each different.</li><li><b>Content.</b> Whether you supply the writing and photos, or need them created.</li><li><b>Features.</b> Booking, payments, logins, event registration, and member areas all add build time.</li><li><b>Connections.</b> Linking your site to Stripe, a CRM, a calendar, or a giving platform.</li><li><b>SEO work.</b> The basics should be included. Keyword research and service or location pages are extra work and worth it if you want Las Vegas searches.</li><li><b>Ongoing care.</b> Hosting, updates, and fixes after launch.</li></ul>',
        ]),
        ('Costs people forget to ask about', [
            '<ul><li>Domain renewal, usually billed yearly.</li><li>Hosting, and whether it&rsquo;s included or billed separately.</li><li>Paid themes, plugins, or app subscriptions the site depends on.</li><li>Monthly fees for changes after launch.</li><li>Who owns the site and the domain if you part ways.</li><li>How long the contract locks you in.</li></ul>',
            'A low price with a long contract can cost more than a higher one-time fee. Ask for every cost in writing before you sign.',
        ]),
        ('What I charge', [
            '<table class="ptable"><thead><tr><th scope="col">Service</th><th scope="col">Price</th></tr></thead><tbody><tr><td>Custom website build</td><td>from $3,000</td></tr><tr><td>SEO build-out (keyword research, service and location pages, Google Business Profile, Search Console)</td><td>+$750</td></tr><tr><td>CMS, so you can edit it yourself</td><td>+$500</td></tr><tr><td>Custom system (client portal, booking and payments, automations)</td><td>from $5,000</td></tr><tr><td>Care plan (hosting, monitoring, fixes, small changes)</td><td>from $300/mo</td></tr></tbody></table>',
            'No 12-month contracts, and you own the site and the domain. You get a fixed quote after a short call, with a 50% deposit to start.',
        ]),
        ('Questions to ask any web designer', [
            '<ol><li>Who will actually design and build my site?</li><li>Can I see sites you&rsquo;ve built that are live right now?</li><li>What exactly is included, and what costs extra?</li><li>Who owns the site, the domain, and the files?</li><li>What happens to my Google rankings if I&rsquo;m redesigning an existing site?</li><li>How do I make changes after launch, and what does that cost?</li></ol>',
            'Any good designer, me included, should answer all six without hesitating.',
        ]),
    ],
    'faqs': [
        ('Why do some web designers charge $500 and others $10,000?', 'The difference is usually how much is custom, how many features the site has, who does the writing and SEO, and how much of a team you&rsquo;re paying for. Ask each one exactly what is included.'),
        ('Do I need to pay monthly for a website?', 'You will always pay for a domain and hosting in some form. Beyond that, monthly fees are for updates and care. They&rsquo;re optional with me.'),
        ('Is a website builder good enough?', 'For a brand-new business, often yes. When your site needs to win customers against competitors, or run bookings and payments, a custom site usually pays for itself.'),
        ('How much does a website for a church cost?', 'My custom church sites start at $3,000, and most churches add the CMS (+$500) so staff can update sermons and events. See <a href="/church-website-design/">church website design</a>.'),
    ],
    'related': ['web-design-las-vegas', 'client-portals', 'church-website-design', 'branding-las-vegas'],
}

# ---------------------------------------------------------------- templates
HEAD = '''<!doctype html>
<html lang="en">
<head>
  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
  new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  }})(window,document,'script','dataLayer','GTM-KC767DH8');</script>
  <!-- End Google Tag Manager -->
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="{ogtype}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{site}/opengraph.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="theme-color" content="#0D0D0D" />
  <link rel="icon" href="/favicon.ico" sizes="48x48" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="stylesheet" href="/start/start.css?v=5" />
  <link rel="stylesheet" href="/pages.css?v=3" />
  <script type="application/ld+json">{schema}</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-KC767DH8" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip-link" href="#main">Skip to content</a>
<header class="top">
  <a class="logo" href="/">IF<span aria-hidden="true">.</span><span class="sr-only"> Isaac Figueroa, home</span></a>
  <nav class="top-nav" aria-label="Main">
    <a class="top-link" href="/#work">Work</a>
    <a class="top-link" href="/#pricing">Pricing</a>
    <a class="top-cta" href="/start/">Start a project</a>
  </nav>
</header>
'''

def footer():
    links = ''.join(f'<li><a href="/{s}/">{l}</a></li>' for s, l in LABELS.items())
    return f'''
<footer class="pfoot">
  <div class="pfoot-in">
    <div>
      <p class="pfoot-name">Isaac Figueroa</p>
      <p>Websites, systems, and brand design.<br />Las Vegas, NV &middot; Working across the U.S.</p>
      <p><a href="mailto:figgycrtv@gmail.com">figgycrtv@gmail.com</a></p>
    </div>
    <nav aria-label="Services"><p class="pfoot-h">Services</p><ul>{links}</ul></nav>
    <nav aria-label="More"><p class="pfoot-h">More</p><ul><li><a href="/#work">Work</a></li><li><a href="/#pricing">Pricing</a></li><li><a href="/start/">Start a project</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li></ul></nav>
  </div>
</footer>
</body>
</html>
'''

def crumbs(label):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">{label}</li></ol></nav>'

def faq_html(faqs):
    items = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    return f'''
  <section class="band" aria-labelledby="faq-h">
    <div class="wrap narrow">
      <p class="eyebrow">Questions</p>
      <h2 id="faq-h">Straight <em>answers.</em></h2>
      <div class="faq">{items}</div>
    </div>
  </section>'''

def related_html(slugs):
    cards = ''.join(f'<li><a href="/{s}/"><span>{LABELS[s]}</span><span aria-hidden="true">&rarr;</span></a></li>' for s in slugs)
    return f'''
  <section class="band band--tight" aria-labelledby="rel-h">
    <div class="wrap">
      <h2 class="h-small" id="rel-h">Related</h2>
      <ul class="related">{cards}</ul>
    </div>
  </section>'''

def final_cta(cta):
    return f'''
  <section class="cta-band" aria-labelledby="cta-h">
    <div class="wrap">
      <h2 id="cta-h">Ready when <em>you are.</em></h2>
      <p>Tell me what you need. You&rsquo;ll hear back from me, not an account manager.</p>
      <div class="actions"><a class="btn btn--orange" href="{cta[1]}">{cta[0]} <span aria-hidden="true">&rarr;</span></a><a class="btn btn--ghost" href="/#work">See all work</a></div>
    </div>
  </section>'''

def strip_tags(s):
    import re
    return html.unescape(re.sub(r'<[^>]+>', '', s))

def faq_schema(faqs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': strip_tags(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in faqs]}

def crumb_schema(url, label):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': strip_tags(label), 'item': url}]}

PROVIDER = {'@type': 'ProfessionalService', '@id': SITE + '/#studio', 'name': 'Isaac Figueroa Design', 'url': SITE + '/',
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Las Vegas', 'addressRegion': 'NV', 'addressCountry': 'US'}}

def build_service(p):
    url = f"{SITE}/{p['slug']}/"
    label = LABELS[p['slug']]
    offers = []
    for pr in p['prices']:
        num = ''.join(c for c in strip_tags(pr['price']) if c.isdigit())
        offers.append({'@type': 'Offer', 'name': strip_tags(pr['name']), 'price': num, 'priceCurrency': 'USD', 'url': SITE + pr['cta'][1]})
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', '@id': url + '#service', 'name': strip_tags(p['h1']), 'serviceType': p['service'], 'url': url,
         'description': p['desc'], 'provider': PROVIDER, 'areaServed': p['area'], 'offers': offers},
        crumb_schema(url, label), faq_schema(p['faqs'])]}
    out = HEAD.format(title=esc(p['title']), desc=esc(p['desc']), url=url, ogtype='website', site=SITE, schema=json.dumps(schema, ensure_ascii=False))
    proof = ''.join(f'<li><b>{n}</b><span>{l}</span></li>' for n, l in p['proof'])
    intro = ''.join(f'<p>{t}</p>' for t in p['intro'])
    inc = ''.join(f'<li><h3>{n}</h3><p>{t}</p></li>' for n, t in p['includes'])
    work = ''
    for src, w, h, alt, name, text, pos in p['work']:
        style = ' style="object-position: top"' if pos == 'top' else ''
        work += f'<figure class="wcard"><div class="wimg"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{style} /></div><figcaption><b>{name}</b><span>{text}</span></figcaption></figure>'
    steps = ''.join(f'<li><h3>{n}</h3><p>{t}</p></li>' for n, t in p['steps'])
    prices = ''
    for pr in p['prices']:
        items = ''.join(f'<li>{i}</li>' for i in pr['items'])
        cls = 'pcard pcard--feature' if pr['feature'] else 'pcard'
        btn = 'btn--orange' if pr['feature'] else 'btn--dark'
        prices += f'<article class="{cls}"><h3>{pr["name"]}</h3><p class="pprice">{pr["price"]}</p><p class="ppitch">{pr["pitch"]}</p><ul>{items}</ul><a class="btn {btn}" href="{pr["cta"][1]}">{pr["cta"][0]} <span aria-hidden="true">&rarr;</span></a></article>'
    many = ' prices--two' if len(p['prices']) > 1 else ''
    out += f'''
<main id="main">
  <section class="hero">
    <div class="wrap">
      {crumbs(label)}
      <p class="eyebrow">{p['eyebrow']}</p>
      <h1>{p['h1']}</h1>
      <p class="lede">{p['lede']}</p>
      <div class="actions"><a class="btn btn--orange" href="{p['cta'][1]}">{p['cta'][0]} <span aria-hidden="true">&rarr;</span></a><a class="btn btn--outline" href="#work">See the work</a></div>
      <ul class="proof">{proof}</ul>
    </div>
  </section>

  <section class="band" aria-labelledby="intro-h">
    <div class="wrap split2">
      <h2 id="intro-h">{p['intro_h2']}</h2>
      <div class="prose">{intro}</div>
    </div>
  </section>

  <section class="band band--paper" aria-labelledby="inc-h">
    <div class="wrap">
      <h2 id="inc-h">{p['includes_h2']}</h2>
      <ul class="grid3">{inc}</ul>
    </div>
  </section>

  <section class="band" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <h2 id="work-h">{p['work_h2']}</h2>
      <div class="works works--{len(p['work'])}">{work}</div>
      <p class="more"><a href="/#work">See every project on the homepage <span aria-hidden="true">&rarr;</span></a></p>
    </div>
  </section>

  <section class="band band--ink" aria-labelledby="steps-h">
    <div class="wrap">
      <p class="eyebrow">How it works</p>
      <h2 id="steps-h">Four steps, <em>one person.</em></h2>
      <ol class="steps4">{steps}</ol>
    </div>
  </section>

  <section class="band" id="pricing" aria-labelledby="price-h">
    <div class="wrap">
      <p class="eyebrow">Pricing</p>
      <h2 id="price-h">Clear prices. <em>No contracts.</em></h2>
      <div class="prices{many}">{prices}</div>
      <p class="promise">If the first draft isn&rsquo;t right, I&rsquo;ll redo it free. You own every file.</p>
    </div>
  </section>
{faq_html(p['faqs'])}
{related_html(p['related'])}
{final_cta(p['cta'])}
</main>
'''
    return out + footer()

def build_guide(g):
    url = f"{SITE}/{g['slug']}/"
    label = LABELS[g['slug']]
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': url + '#article', 'headline': strip_tags(g['h1']), 'description': g['desc'], 'url': url,
         'datePublished': '2026-12-11', 'dateModified': TODAY, 'image': SITE + '/opengraph.jpg',
         'author': {'@type': 'Person', '@id': SITE + '/#isaac', 'name': 'Isaac Figueroa', 'url': SITE + '/'},
         'publisher': PROVIDER, 'mainEntityOfPage': url},
        crumb_schema(url, label), faq_schema(g['faqs'])]}
    out = HEAD.format(title=esc(g['title']), desc=esc(g['desc']), url=url, ogtype='article', site=SITE, schema=json.dumps(schema, ensure_ascii=False))
    toc = ''.join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(g['sections']))
    body = ''
    for i, (h, paras) in enumerate(g['sections']):
        inner = ''.join(x if x.startswith(('<ul', '<ol', '<table')) else f'<p>{x}</p>' for x in paras)
        body += f'<section id="s{i}"><h2>{h}</h2>{inner}</section>'
    out += f'''
<main id="main">
  <section class="hero hero--article">
    <div class="wrap narrow">
      {crumbs(label)}
      <p class="eyebrow">{g['eyebrow']}</p>
      <h1>{g['h1']}</h1>
      <p class="lede">{g['lede']}</p>
      <p class="byline">By Isaac Figueroa &middot; Web designer, Las Vegas &middot; Updated <time datetime="{TODAY}">{datetime.date.fromisoformat(TODAY).strftime('%B %-d, %Y')}</time></p>
    </div>
  </section>
  <section class="band band--tight">
    <div class="wrap narrow article">
      <nav class="toc" aria-label="On this page"><p class="pfoot-h">On this page</p><ol>{toc}</ol></nav>
      {body}
      <div class="inline-cta"><p><b>Want a real number for your site?</b> Book a short call and you&rsquo;ll get a fixed quote.</p><a class="btn btn--orange" href="/start/#website">Book a website call <span aria-hidden="true">&rarr;</span></a></div>
    </div>
  </section>
{faq_html(g['faqs'])}
{related_html(g['related'])}
{final_cta(('Book a website call', '/start/#website'))}
</main>
'''
    return out + footer()

def main():
    for p in PAGES:
        d = PUBLIC / p['slug']; d.mkdir(exist_ok=True)
        (d / 'index.html').write_text(build_service(p))
    d = PUBLIC / GUIDE['slug']; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(build_guide(GUIDE))
    # sitemap
    urls = ['/', '/start/'] + [f'/{s}/' for s in LABELS] + ['/spark-pro/', '/privacy', '/terms']
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)
    sm += '</urlset>\n'
    (PUBLIC / 'sitemap.xml').write_text(sm)
    for p in PAGES + [GUIDE]:
        print(f"{p['slug']}: title {len(p['title'])}, desc {len(p['desc'])}")

if __name__ == '__main__':
    main()
