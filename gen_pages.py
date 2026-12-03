# Build El Sabor de Jalisco pages from the hand-authored index.html skeleton.
# Substitutes head meta (canonical/og:url/title/description/og:title/og:description) and
# <main> per page; header/nav/footer/pixel stay byte-identical everywhere (identical-NAP-footer gate).
import pathlib
ROOT = pathlib.Path(__file__).parent
PUB = ROOT / "public"
INDEX_HTML = (PUB / "index.html").read_text(encoding="utf-8")
S = "https://el-sabor-de-jalisco-demo.up.railway.app"
TODAY = "2026-12-03"

INDEX_TITLE = "<title>Jalisco-Style Birria, Tortas Ahogadas &amp; Pozole — El Sabor de Jalisco, Wichita KS</title>"
INDEX_DESC = '<meta name="description" content="A Jalisco-style Mexican kitchen coming to Old Town Square, Wichita, Kansas this January: tacos de barbacoa (birria), tortas ahogadas, tacos dorados, pozole, and antojitos de Jalisco.">'
CANON_LINE = '<link rel="canonical" href="%s/">' % S
OGURL_LINE = '<meta property="og:url" content="%s/">' % S
OG_TITLE_LINE = '<meta property="og:title" content="El Sabor de Jalisco — Jalisco-style birria, tortas ahogadas &amp; antojitos, Wichita KS">'
OG_DESC_LINE = '<meta property="og:description" content="From a garage pop-up to Old Town Square: tacos de barbacoa (birria), tortas ahogadas, tacos dorados, pozole... y más antojitos de Jalisco. Opening January 2027.">'

BC = lambda items: """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
%s
  ]
}
</script>""" % (",\n".join('    { "@type": "ListItem", "position": %d, "name": "%s", "item": "%s%s" }' % (i + 1, n, S, p) for i, (n, p) in enumerate(items)))

def page_main(breadcrumb, *blocks):
    return "\n<main id=\"main\">\n" + BC(breadcrumb) + "\n" + "\n".join(blocks) + "\n</main>"

# ---------------------------------------------------------------- menu
MENU_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Menu",
  "name": "Jalisco-style menu preview — El Sabor de Jalisco",
  "url": "%s/menu",
  "inLanguage": ["en","es"],
  "hasMenuSection": [
    { "@type": "MenuSection", "name": "On the shop's own intro", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Tacos de barbacoa (birria)", "description": "The shop's first named item — chile-seasoned meat cooked down and shredded into tacos, Jalisco-style." },
      { "@type": "MenuItem", "name": "Tortas ahogadas", "description": "Guadalajara's famous drowned tortas — the sandwich served submerged in fiery vinegar-chile sauce." },
      { "@type": "MenuItem", "name": "Tacos dorados", "description": "Rolled tight and fried crisp, topped the classic way." },
      { "@type": "MenuItem", "name": "Antojitos de Jalisco", "description": "The cravings spread — the after-work, late-morning corner of a Jalisco menu." }
    ] },
    { "@type": "MenuSection", "name": "From the press coverage", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Pozole", "description": "Hominy and meat simmered into a celebration broth — named in kansas.com's coverage of the family's cooking." }
    ] }
  ]
}
</script>""" % S

MENU_MAIN = page_main([("Home", "/"), ("Menu", "/menu")], MENU_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Menu</p>
    <p class="kicker">The menu preview</p>
    <h1>What the family cooks</h1>
    <p class="lede">In the shop's own words, straight from its Facebook page: <em>“Tacos de Barbacoa (Birria), Tortas Ahogadas, Tacos Dorados... Y antojitos de Jalisco.”</em> Pozole rides along in kansas.com's coverage of the kitchen. Here's what each plate is.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <p class="menucat">On the shop's own intro</p>
    <div class="plates">
      <a class="plate" href="/birria-con-pozole"><div><p class="pname">Tacos de barbacoa (birria)</p><p class="pnote">Meat seasoned with chiles and spices, cooked barbacoa-style until it pulls apart, then chopped and piled into soft tortillas. The two-pot page →</p></div></a>
      <a class="plate" href="/tortas-ahogadas-antojitos"><div><p class="pname">Tortas ahogadas</p><p class="pnote">Guadalajara's signature: a bolillo sandwich dressed and then “drowned” at the table in a vinegar-and-chile sauce. The full page →</p></div></a>
      <a class="plate" href="/tortas-ahogadas-antojitos"><div><p class="pname">Tacos dorados</p><p class="pnote">Golden, crispy, rolled tight — the crowd-pleaser on every antojito spread.</p></div></a>
      <a class="plate" href="/tortas-ahogadas-antojitos"><div><p class="pname">Antojitos de Jalisco</p><p class="pnote">“Antojitos” means cravings — the shop promises the Jalisco style of them.</p></div></a>
    </div>

    <p class="menucat">In the family's coverage</p>
    <div class="plates">
      <a class="plate" href="/birria-con-pozole"><div><p class="pname">Pozole</p><p class="pnote">Hominy and meat in a deep, chile-built broth — the dish Mexico serves at celebrations, garnished at the table.</p></div></a>
    </div>

    <div class="minrow" style="margin-top:28px">
      <a href="/birria-con-pozole">Birria &amp; pozole — the full page</a>
      <a href="/tortas-ahogadas-antojitos">Tortas ahogadas &amp; antojitos — the full page</a>
      <a href="/contact">Ask the family a question</a>
    </div>
    <p class="srcline">Items as published on the shop's own Facebook page and in “Dining With Denise Neil,” kansas.com (Dec 2, 2026). The full menu with prices is announced at the opening — prices are not published yet, so none are claimed here.</p>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <div class="linkcards">
      <div class="linkcard">
        <h3><a href="/birria-con-pozole">Birria &amp; pozole</a></h3>
        <p>The two pots, explained — what birria is, how pozole gets served.</p>
        <a class="more" href="/birria-con-pozole">Read the page →</a>
      </div>
      <div class="linkcard cobalt">
        <h3><a href="/tortas-ahogadas-antojitos">Tortas ahogadas &amp; antojitos</a></h3>
        <p>The drowned tortas Guadalajara is famous for, plus tacos dorados.</p>
        <a class="more" href="/tortas-ahogadas-antojitos">Read the page →</a>
      </div>
      <div class="linkcard">
        <h3><a href="/contact">Opening-week news</a></h3>
        <p>Send a note and the family will tell you the opening day when it's set.</p>
        <a class="more" href="/contact">Send a note →</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- birria & pozole
PROV = '"provider": { "@type": "Restaurant", "name": "El Sabor de Jalisco", "url": "%s/", "address": { "@type": "PostalAddress", "streetAddress": "325 N. Mead St", "addressLocality": "Wichita", "addressRegion": "KS", "addressCountry": "US" } }' % S
BIRRIA_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Birria tacos & pozole — El Sabor de Jalisco",
  "serviceType": "FoodService",
  "url": "%s/birria-con-pozole",
  %s,
  "areaServed": "Wichita, Kansas",
  "description": "Chile-seasoned birria cooked down until it shreds, and pozole — hominy and meat in a celebration broth — served Jalisco-style at El Sabor de Jalisco in Wichita."
}
</script>""" % (S, PROV)

BIRRIA_MAIN = page_main([("Home", "/"), ("Birria & pozole", "/birria-con-pozole")], BIRRIA_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Birria &amp; pozole</p>
    <p class="kicker">The two pots</p>
    <h1>Birria tacos &amp; pozole</h1>
    <p class="lede">The shop's intro leads with <em>tacos de barbacoa (birria)</em> — and kansas.com's coverage adds the second pot: pozole. Both are Jalisco comfort food with a specific hometown.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="body">
      <p><strong>Birria, the way Jalisco eats it.</strong> Birria is one of Jalisco's most famous dishes: meat rubbed with dried chiles and spices, then cooked low and slow — barbacoa-style — until it falls apart. It gets chopped up and loaded into warm tortillas with onion and cilantro. The family calls it by its pop-up name, <em>tacos de barbacoa (birria)</em>, and it's the first thing on their page.</p>
      <p><strong>Pozole, built for a crowd.</strong> Pozole is hominy — dried corn treated the old way — simmered with meat into a deep, golden or red broth depending on the chiles it's built from. It's Mexico's celebration dish: the pot comes to the table and everyone finishes it their own way, shaking in lettuce or cabbage, radish, onion, oregano, lime, and chiles on top. It's the kind of food a family cooks when they have somewhere to sit people down — and come January, this family will have about 125 seats to do it in.</p>
      <p><strong>Ask the kitchen.</strong> Cuts, broths, and sides for both pots will land with the full menu at the opening. Send a note through the form and the family will answer — they read it on their phones between prep tasks, like everyone running a kitchen does.</p>
    </div>
    <div class="minrow" style="margin-top:24px">
      <a href="/contact">Ask about birria or pozole</a>
      <a href="/menu">See the whole menu preview</a>
      <a href="/tortas-ahogadas-antojitos">Tortas ahogadas &amp; antojitos →</a>
    </div>
    <p class="srcline">Dish descriptions follow standard regional usage; the shop's own intro and kansas.com's Dining With Denise Neil column (Dec 2, 2026) supply what's on this kitchen's menu. Prices are announced at the opening.</p>
  </div>
</section>

<section class="band darker">
  <div class="wrap">
    <div class="linkcards">
      <div class="linkcard">
        <h3><a href="/about">The family behind the pots</a></h3>
        <p>Ma Dolores leads the kitchen; her sons run the rest. From a garage to Old Town Square.</p>
        <a class="more" href="/about">Read the story →</a>
      </div>
      <div class="linkcard cobalt">
        <h3><a href="/contact">Contact the shop</a></h3>
        <p>Form, email, and phone — all three land in the family's inbox.</p>
        <a class="more" href="/contact">Send a note →</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- tortas & antojitos
TORTAS_LD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Tortas ahogadas & antojitos — El Sabor de Jalisco",
  "serviceType": "FoodService",
  "url": "%s/tortas-ahogadas-antojitos",
  %s,
  "areaServed": "Wichita, Kansas",
  "description": "Guadalajara's famous drowned tortas, crispy tacos dorados, and the antojito cravings spread — Jalisco-style at El Sabor de Jalisco in Wichita."
}
</script>""" % (S, PROV)

TORTAS_MAIN = page_main([("Home", "/"), ("Tortas & antojitos", "/tortas-ahogadas-antojitos")], TORTAS_LD, """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Tortas &amp; antojitos</p>
    <p class="kicker">The drowned tortas</p>
    <h1>Tortas ahogadas &amp; antojitos</h1>
    <p class="lede">If birria is Jalisco's slow food, tortas ahogadas are its dare. The shop's intro promises both, plus tacos dorados and the rest of the antojito spread.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="body">
      <p><strong>The torta ahogada: Guadalajara's most famous bite.</strong> The name translates to “drowned torta.” A crisp bolillo roll gets dressed — punchy salsa, refried beans, tomato, onion — and whatever meat is coming off the grill, then it goes under: submerged in a sharp, fiery sauce of chiles de árbol and vinegar, soft-on-the-outside, hot, handheld. You eat it the way your nerve allows, with consommé on the side to put out the fire. It is the dish that made Guadalajara famous to eaters, and the family is bringing it to Wichita.</p>
      <p><strong>Tacos dorados: the crispy contrast.</strong> A tortilla rolled tight around the filling and fried until golden and crisp, then stacked and topped the classic way — shredded lettuce, cheese, crema, salsa. Fast, crowd-pleasing, and the thing every table orders “just to have something else.”</p>
      <p><strong>Antojitos: the cravings menu.</strong> <em>Antojo</em> means a craving — the food you grab between meals because it smells too good to walk past. The shop promises “antojitos de Jalisco,” the street-food corner where birria tacos and crispy tacos share the counter with whatever else the kitchen is frying, grilling, or stacking that day. The full lineup lands with the menu at the opening.</p>
    </div>
    <div class="minrow" style="margin-top:24px">
      <a href="/contact">Ask the family about the spread</a>
      <a href="/menu">See the whole menu preview</a>
      <a href="/birria-con-pozole">Birria &amp; pozole →</a>
    </div>
    <p class="srcline">The shop's own Facebook intro names tortas ahogadas, tacos dorados, and antojitos de Jalisco; dish descriptions follow standard regional usage. Menu and prices are published at the opening.</p>
  </div>
</section>

<section class="band darker">
  <div class="wrap">
    <div class="linkcards">
      <div class="linkcard">
        <h3><a href="/birria-con-pozole">Birria &amp; pozole</a></h3>
        <p>The slow side of the menu: the two pots that anchor the kitchen.</p>
        <a class="more" href="/birria-con-pozole">Read the page →</a>
      </div>
      <div class="linkcard cobalt">
        <h3><a href="/contact">Contact the shop</a></h3>
        <p>Questions about the opening, the space, the food — straight to their inbox.</p>
        <a class="more" href="/contact">Send a note →</a>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- about
ABOUT_MAIN = page_main([("Home", "/"), ("Our story", "/about")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Our story</p>
    <p class="kicker">Our story</p>
    <h1>From a garage to Old Town Square</h1>
    <p class="lede">Ma Dolores Alvarado Valdez runs the kitchen. Her sons, David and Brian Lazcano, run everything around it. kansas.com followed the family from a spring 2026 pop-up to their first real address.</p>
  </div>
</section>

<section class="band light story">
  <div class="wrap">
    <p class="pull">“Tacos de Barbacoa (Birria), Tortas Ahogadas, Tacos Dorados... Y antojitos de Jalisco.”</p>
    <cite>— the shop's own Facebook introduction</cite>
    <div class="body">
      <p>The El Sabor de Jalisco story starts with a layoff. After one of the family's breadwinners lost his job in 2026, the kitchen became the plan: a pop-up out of a garage near Pawnee &amp; Meridian in northeast Wichita, cooking the Jalisco food the family grew up on — birria tacos, tortas ahogadas, tacos dorados — and selling out. Word traveled the way food word does, and by spring and summer the pop-up had a line and a following.</p>
      <p>At the center is matriarch Ma Dolores Alvarado Valdez, who leads the kitchen. Her sons David Lazcano and Brian Lazcano built the business around her cooking — David's husband and Brian's wife pitch in too. It is, in every part, a family operation: the kind of restaurant where the person who rubs the meat down is the person whose name is on the lease.</p>
      <p>The garage was always step one. The family took the former Sushiya space at 325 N. Mead St in Old Town Square — about 125 seats, real tables, a real dining room — with an opening targeted for January 2027. Lunch and dinner service and alcohol are all planned once the kitchen is ready, per kansas.com's coverage; the exact opening day hasn't been announced.</p>
      <p class="srcline">Story facts from “Dining With Denise Neil,” kansas.com (Dec 2, 2026), and the shop's own Facebook page. The shop on Facebook is where the family posts pop-up dates and updates.</p>
    </div>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <p class="kicker blue">In the news</p>
    <h2>Read the coverage</h2>
    <div class="minrow" style="margin-top:18px">
      <a href="https://www.kansas.com/entertainment/restaurants/dining-with-denise-neil/article318343743.html" target="_blank" rel="noopener noreferrer">kansas.com — Dining With Denise Neil: El Sabor de Jalisco (Dec 2, 2026)</a>
      <a href="https://www.facebook.com/profile.php?id=61588726961189" target="_blank" rel="noopener noreferrer">The shop's own Facebook page</a>
    </div>
    <div class="ctarow" style="margin-top:24px">
      <a class="btn fill" href="/menu">See the menu preview</a>
      <a class="btn ghost" href="/contact">Contact the family</a>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- contact
CONTACT_MAIN = page_main([("Home", "/"), ("Contact", "/contact")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Contact</p>
    <p class="kicker">Contact &amp; opening info</p>
    <h1>Talk to the family</h1>
    <p class="lede">Send a note — it goes straight to El Sabor de Jalisco's inbox. Or email <a href="mailto:info@elsabordejalisco.org">info@elsabordejalisco.org</a> / call <a href="tel:+13163104436">(316) 310-4436</a>.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="contactgrid">
      <div>
        <form class="contact-form" action="/contact" method="post">
          <div class="frow"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="frow"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="frow"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="frow"><label for="f-message">Your message</label><textarea id="f-message" name="message" required placeholder="Ask about the opening day, the menu, the space — or just say hello and root for the family."></textarea></div>
          <button class="btn" type="submit">Send a note</button>
          <p class="formnote">This form goes straight to the El Sabor de Jalisco inbox. The family reads it between prep tasks.</p>
        </form>
      </div>
      <div class="contactinfo">
        <h2>Find the family</h2>
        <p class="addr"><a class="dlink" href="https://www.google.com/maps/search/?api=1&amp;query=325%20N%20Mead%20St%2C%20Wichita%2C%20KS" target="_blank" rel="noopener noreferrer">Opening at 325 N. Mead St<br>Old Town Square · Wichita, Kansas</a></p>
        <p class="info-line"><strong>Opening:</strong> targeted January 2027 — day to be announced.</p>
        <p class="info-line"><strong>Hours:</strong> lunch + dinner planned; published when the doors open.</p>
        <p class="info-line"><a href="tel:+13163104436">(316) 310-4436</a></p>
        <p class="info-line"><a href="mailto:info@elsabordejalisco.org">info@elsabordejalisco.org</a></p>
        <p class="info-line"><a href="https://www.facebook.com/profile.php?id=61588726961189" target="_blank" rel="noopener noreferrer">Follow the shop on Facebook</a></p>
        <p class="info-note">Current listing address per the shop's Facebook page: 2210 W Wildwood Rd, Wichita, KS. The new restaurant address, 325 N. Mead St (the former Sushiya space), opens with the doors — hours, the full menu, and prices will be published at the opening.</p>
      </div>
    </div>
  </div>
</section>

<section class="band paper">
  <div class="wrap">
    <div class="visitgrid">
      <div>
        <p class="kicker blue">Getting there</p>
        <h2>Old Town Square, Wichita</h2>
        <p class="visitnote">325 N. Mead St sits on the north edge of Old Town Square — the corner the former Sushiya restaurant held. The pin below drops you at the front door of the new restaurant.</p>
        <div class="ctarow" style="margin-top:16px"><a class="btn fill" href="https://www.google.com/maps/search/?api=1&amp;query=325%20N%20Mead%20St%2C%20Wichita%2C%20KS" target="_blank" rel="noopener noreferrer">Get directions</a></div>
      </div>
      <div class="mapcell">
        <iframe title="Map showing 325 N. Mead St, Wichita, Kansas — future home of El Sabor de Jalisco" src="https://www.google.com/maps?q=325%20N%20Mead%20St%2C%20Wichita%2C%20KS&amp;output=embed" width="640" height="360" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- privacy
PRIVACY_MAIN = page_main([("Home", "/"), ("Privacy", "/privacy")], """
<section class="pagehero">
  <div class="wrap">
    <p class="crumb"><a href="/">Home</a> · Privacy</p>
    <p class="kicker">Privacy</p>
    <h1>Plain-language privacy</h1>
    <p class="lede">This site collects as little as possible. Here is everything it does.</p>
  </div>
</section>

<section class="band light">
  <div class="wrap">
    <div class="body">
      <p><strong>What we do with messages.</strong> The contact form sends your name, email, optional phone, and message straight to the El Sabor de Jalisco inbox so the family can answer you. The message is not sold, not shared, and not used for anything else.</p>
      <p><strong>No tracking cookies.</strong> This site drops no advertising cookies and runs no third-party analytics scripts. Nothing is loaded from ad networks.</p>
      <p><strong>Google Maps.</strong> The embedded map loads from Google, so Google receives standard technical data (your IP address, browser type) when the map displays. See <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google's privacy policy</a> and <a href="https://policies.google.com/terms" target="_blank" rel="noopener noreferrer">terms</a>.</p>
      <p><strong>Questions.</strong> Use the <a href="/contact">contact form</a> and your question reaches the same inbox.</p>
      <p class="srcline">This page describes this site (December 2026). It is not legal advice.</p>
    </div>
  </div>
</section>
""")

# ---------------------------------------------------------------- thanks / 404
THANKS_MAIN = page_main([("Home", "/")], """
<section class="utilhero">
  <div class="utilwrap">
    <p class="kicker">Note received</p>
    <h1>Your note reached the family.</h1>
    <p class="lede">Thanks for writing — El Sabor de Jalisco will get back to you. The new restaurant opens in Old Town Square, Wichita, with a January 2027 target; opening-day news lands on the shop's Facebook page first.</p>
    <div class="ctarow">
      <a class="btn fill" href="/menu">See the menu preview</a>
      <a class="btn ghost" href="/">Back to the home page</a>
    </div>
  </div>
</section>
""")

FOF_MAIN = page_main([("Home", "/")], """
<section class="utilhero">
  <div class="utilwrap">
    <p class="kicker">Error 404</p>
    <h1>That plate isn't on the menu yet.</h1>
    <p class="lede">The page you asked for isn't here. The menu preview, the family's story, and the contact form all are.</p>
    <div class="ctarow">
      <a class="btn fill" href="/">Back to the home page</a>
      <a class="btn ghost" href="/menu">See the menu preview</a>
    </div>
  </div>
</section>
""")

PAGES = {
    "menu.html": dict(title="Menu Preview — Birria, Tortas Ahogadas, Tacos Dorados &amp; Pozole — El Sabor de Jalisco, Wichita KS", desc="The Jalisco-style plates the family publishes — tacos de barbacoa (birria), tortas ahogadas, tacos dorados, antojitos, and pozole — with the full menu and prices coming at the opening.", canon=S + "/menu/", ogurl=S + "/menu/", ogtitle="Menu Preview — El Sabor de Jalisco, Wichita KS", ogdesc="What birria, tortas ahogadas, tacos dorados, pozole, and antojitos de Jalisco are — the plates the family is bringing to Old Town Square.", main=MENU_MAIN),
    "birria-con-pozole.html": dict(title="Birria Tacos &amp; Pozole — El Sabor de Jalisco, Wichita KS", desc="Chile-seasoned birria cooked down until it shreds, and pozole built for a crowd — the two anchor pots at El Sabor de Jalisco, opening in Wichita, Kansas.", canon=S + "/birria-con-pozole/", ogurl=S + "/birria-con-pozole/", ogtitle="Birria Tacos &amp; Pozole — El Sabor de Jalisco", ogdesc="Birria the way Jalisco eats it, and pozole built for a crowd — the two pots at the heart of the kitchen.", main=BIRRIA_MAIN),
    "tortas-ahogadas-antojitos.html": dict(title="Tortas Ahogadas &amp; Antojitos — El Sabor de Jalisco, Wichita KS", desc="Guadalajara's famous drowned tortas, crispy tacos dorados, and the antojito cravings spread — Jalisco-style, coming to Old Town Square, Wichita.", canon=S + "/tortas-ahogadas-antojitos/", ogurl=S + "/tortas-ahogadas-antojitos/", ogtitle="Tortas Ahogadas &amp; Antojitos — El Sabor de Jalisco", ogdesc="The drowned tortas Guadalajara is famous for, plus tacos dorados and the cravings menu.", main=TORTAS_MAIN),
    "about.html": dict(title="Our Story — Ma Dolores &amp; the Lazcano Family, El Sabor de Jalisco, Wichita KS", desc="From a garage pop-up near Pawnee & Meridian to 325 N. Mead St in Old Town Square: the family story of El Sabor de Jalisco, as told by kansas.com.", canon=S + "/about/", ogurl=S + "/about/", ogtitle="Our Story — El Sabor de Jalisco", ogdesc="Ma Dolores Alvarado Valdez leads the kitchen; her sons built the business around it. From garage pop-up to Old Town Square.", main=ABOUT_MAIN),
    "contact.html": dict(title="Contact &amp; Opening Info — El Sabor de Jalisco, Wichita KS", desc="Contact El Sabor de Jalisco: opening at 325 N. Mead St, Old Town Square, Wichita, Kansas, targeted January 2027 — phone, email, form, and a map.", canon=S + "/contact/", ogurl=S + "/contact/", ogtitle="Contact — El Sabor de Jalisco", ogdesc="Form, email, and phone for the family — plus opening location, timing, and what's still to be announced.", main=CONTACT_MAIN),
    "privacy.html": dict(title="Privacy — El Sabor de Jalisco, Wichita KS", desc="Plain-language privacy for the El Sabor de Jalisco site: what the contact form collects and what it never does.", canon=S + "/privacy/", ogurl=S + "/privacy/", ogtitle="Privacy — El Sabor de Jalisco", ogdesc="This site collects as little as possible. Here is everything it does.", main=PRIVACY_MAIN),
    "404.html": dict(title="Page Not Found — El Sabor de Jalisco, Wichita KS", desc="The page you asked for isn't here. The menu preview, the story, and the contact form all are.", canon=S + "/404", ogurl=S + "/404", main=FOF_MAIN),
    "thanks.html": dict(title="Note Received — El Sabor de Jalisco, Wichita KS", desc="Your note reached the El Sabor de Jalisco family. Opening location and timing while you wait.", canon=S + "/thanks", ogurl=S + "/thanks", main=THANKS_MAIN),
}

for fname, spec in PAGES.items():
    doc = INDEX_HTML.replace(CANON_LINE, '<link rel="canonical" href="%s">' % spec["canon"])
    doc = doc.replace(OGURL_LINE, '<meta property="og:url" content="%s">' % spec["ogurl"])
    doc = doc.replace(INDEX_TITLE, "<title>%s</title>" % spec["title"])
    doc = doc.replace(INDEX_DESC, '<meta name="description" content="%s">' % spec["desc"])
    doc = doc.replace(OG_TITLE_LINE, '<meta property="og:title" content="%s">' % spec.get("ogtitle", spec["title"]))
    doc = doc.replace(OG_DESC_LINE, '<meta property="og:description" content="%s">' % spec.get("ogdesc", spec["desc"]))
    pre, rest = doc.split("<main id=\"main\">", 1)
    _, post = rest.split("</main>", 1)
    doc = pre + spec["main"] + post
    (PUB / fname).write_text(doc, encoding="utf-8")
    print("wrote", fname, len(doc), "bytes")

(PUB / "robots.txt").write_text("""# El Sabor de Jalisco demo host — preview only, never index
User-agent: *
Disallow: /
Host: el-sabor-de-jalisco-demo.up.railway.app
Sitemap: %s/sitemap.xml
""" % S, encoding="utf-8")
print("wrote robots.txt")

urls = ["", "/menu", "/birria-con-pozole", "/tortas-ahogadas-antojitos", "/about", "/contact", "/privacy"]
(PUB / "sitemap.xml").write_text("""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
%s
</urlset>
""" % "\n".join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>' % (S, (u + "/" if u == "" else u), TODAY) for u in urls), encoding="utf-8")
print("wrote sitemap.xml")
