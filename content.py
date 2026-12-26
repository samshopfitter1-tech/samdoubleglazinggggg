"""Page content: services, areas, gallery, FAQs and blog posts."""

SERVICES = [
  {
    "slug": "new-windows-doors", "group": "New installations", "name": "New Windows & Doors", "short": "New windows & doors", "tag": "Installation and replacement across London",
    "icon": "window", "img": "card-french-doors-retouched", "alt": "White uPVC French doors fitted by Sam Double Glazing Ltd",
    "title": "New Windows & Doors London | Sam Double Glazing Ltd",
    "desc": "New uPVC and aluminium windows and doors installed and replaced across London — French, patio, bi-fold and sliding doors. Free quotes: 07399 331633.",
    "intro": "We install and replace uPVC and aluminium windows and doors across London — measured, supplied and fitted by us, with the old frames taken away.",
    "offer": ["<a href=\"{R}services/upvc-windows/\">uPVC windows</a> — casement and tilt &amp; turn", "<a href=\"{R}services/aluminium-windows/\">Aluminium windows</a> — slim, modern frames",
              "<a href=\"{R}services/french-doors/\">French doors</a>", "<a href=\"{R}services/patio-doors/\">Patio doors</a>", "<a href=\"{R}services/bifold-doors/\">Bi-fold doors</a>",
              "<a href=\"{R}services/aluminium-sliding-doors/\">Aluminium sliding doors</a>", "Front and back doors", "<a href=\"{R}services/conservatories/\">Conservatories</a> and <a href=\"{R}services/roof-lanterns/\">roof lanterns</a>"],
    "benefits": ["Warmer, quieter rooms", "Better security with multi-point locking", "Colours: white, anthracite grey, black, golden oak and rosewood", "10-Year Frame Guarantee: Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years"],
    "faqs": [
      ("Do I need measurements to get a quote?", "No. Send a photo and a rough idea of the size if you have it — we measure everything properly at the free survey."),
      ("Can I design my window or door online first?", "Yes — try our <a href=\"{R}design-your-window/\">3D designer</a> to choose the style, colour, glass and handles, then send the design with your quote request."),
    ],
  },
  {
    "slug": "upvc-windows", "group": "Windows", "name": "uPVC Windows", "short": "uPVC windows", "tag": "Warm, low-maintenance and made to measure",
    "icon": "window", "img": "upvc-green-bay-windows-french-doors", "alt": "Green uPVC bay windows with French doors fitted by Sam Double Glazing Ltd",
    "title": "uPVC Windows London | Sam Double Glazing Ltd",
    "desc": "Made-to-measure uPVC windows supplied and fitted across London. Warmer, quieter, more secure homes. Free quotes — call or WhatsApp 07399 331633.",
    "intro": "Made-to-measure uPVC double glazed windows, supplied and fitted by us across London — warmer, quieter and more secure rooms with no painting ever again.",
    "offer": ["Casement and <a href=\"{R}services/tilt-and-turn-windows/\">tilt & turn windows</a>", "Replacement of single glazing or old double glazing", "White, anthracite grey, black and woodgrain (golden oak, rosewood) finishes", "Clear or obscure (frosted) glass", "Multi-point locking and child-safe restrictors", "<a href=\"{R}trickle-vent-fitting/\">Trickle vents</a> for fresh air with the window shut", "Removal of your old windows and tidy making-good"],
    "benefits": ["Rooms stay warmer and lose less heat", "Less outside noise from traffic and neighbours", "Better security with multi-point locking", "No painting — just wipe the frames clean"],
    "energy": True,
    "faqs": [
      ("How long do uPVC windows last?", "Good quality uPVC windows that are fitted properly last for many years with very little maintenance. Our 10-Year Frame Guarantee covers Frames – 10 years, Glass – 10 years and Locking mechanisms – 5 years."),
      ("Do you remove the old windows?", "Yes. We take out the old frames, fit the new windows, seal and finish them, and take the old windows away."),
      ("Where do you fit uPVC windows?", "Across London and nearby Essex. In Ilford? See <a href=\"{R}upvc-windows-ilford/\">new uPVC windows in Ilford</a>."),
    ],
  },
  {
    "slug": "tilt-and-turn-windows", "group": "Windows", "name": "Tilt and Turn Windows", "short": "Tilt and turn windows", "tag": "Tilt in for air, turn in to clean",
    "icon": "window", "img": "tilt-and-turn-poster", "alt": "White uPVC tilt and turn window opened inwards on one of our jobs",
    "video": {"hero": True, "src": "videos/tilt-and-turn-window.mp4", "poster": "tilt-and-turn-poster", "duration": "PT20S", "title": "Tilt and turn window on one of our jobs", "caption": "One of our installs: the window tilts in at the top for air, then turns fully inwards for cleaning."},
    "title": "Tilt and Turn Windows London | uPVC & Aluminium | Sam Double Glazing",
    "desc": "Tilt and turn windows supplied and fitted across London in uPVC and aluminium. Safe ventilation, easy cleaning from inside, fire escape options. Free quotes — 07399 331633.",
    "intro": "A tilt and turn window opens two ways from one handle. Turn the handle halfway and the top tilts in a little for safe, secure ventilation. Turn it fully and the whole window swings inwards like a door, so you can clean the outside of the glass from inside. They are popular for flats, upstairs rooms, loft conversions and anywhere you can't easily reach the outside of the window.",
    "offer": ["uPVC and aluminium tilt and turn windows, made to measure", "Replacement of old casement windows with tilt and turn", "Large opening sizes, including fire escape (egress) windows where needed", "Child-safe restrictors and lockable handles", "White, anthracite grey, black and woodgrain finishes"],
    "benefits": ["Clean the outside glass safely from inside", "Ventilate in tilt position without leaving the window wide open", "Strong multi-point locking all round the sash", "Ideal for flats and upstairs rooms"],
    "energy": True,
    "faqs": [
      ("What is a tilt and turn window?", "A window that opens inwards in two ways with one handle: tilted at the top for ventilation, or turned fully open like a door for cleaning or escape."),
      ("Are tilt and turn windows good for flats?", "Yes. Because they open inwards, you can clean both sides of the glass from inside, which is ideal above ground floor."),
      ("Can a tilt and turn window be a fire escape window?", "Yes, when it is sized correctly. We can supply tilt and turn windows with a large clear opening for bedrooms and loft rooms that need an escape window."),
    ],
  },
  {
    "slug": "aluminium-windows", "group": "Windows", "name": "Aluminium Windows", "short": "Aluminium windows", "tag": "Slim frames, more glass, a modern look",
    "icon": "window", "img": "aluminium-window-green", "alt": "Green aluminium window fitted in a brick opening by Sam Double Glazing Ltd",
    "title": "Aluminium Windows London | Sam Double Glazing Ltd",
    "desc": "Aluminium windows supplied and fitted across London — slim, strong frames with more glass and a modern finish. Free quotes on 07399 331633.",
    "intro": "Aluminium windows have slimmer, stronger frames than uPVC, so you get more glass, more light and a clean modern look — ideal for extensions, modern homes and flats.",
    "offer": ["Casement and tilt & turn aluminium windows", "Slim sightlines for maximum daylight", "Powder-coated colours, including black and anthracite grey", "Dual colour — one colour outside, another inside", "Double glazed sealed units", "Removal of old windows and tidy finishing"],
    "benefits": ["Strong frames that stay straight and true", "More glass and more light than bulkier frames", "Colour finishes that won't need painting", "A sharp, modern look inside and out"],
    "faqs": [
      ("Aluminium or uPVC — which should I choose?", "uPVC is warm and great value, and it's the most popular choice for homes. Aluminium costs more but gives slimmer frames and a more modern look. We'll talk you through both when we quote."),
      ("Can the inside be a different colour from the outside?", "Yes — dual-colour frames are available, for example anthracite grey outside and white inside."),
    ],
  },
  {
    "slug": "french-doors", "group": "Doors", "name": "French Doors", "short": "French doors", "tag": "A classic pair of doors to the garden",
    "icon": "door", "img": "french-doors-before-after", "alt": "Worn aluminium sliding patio door before, and the new white uPVC French doors with side panels we fitted after",
    "title": "French Doors London | Sam Double Glazing Ltd",
    "desc": "uPVC and aluminium French doors supplied and fitted across London, with optional side panels. Free, no-obligation quotes — 07399 331633.",
    "intro": "French doors are a pair of doors that open from the middle — a classic, affordable way to open a kitchen or living room up to the garden.",
    "offer": ["uPVC and aluminium French doors", "Outward or inward opening", "Side panels and top lights for extra light", "Georgian bar options for a traditional look", "Multi-point locking and secure hinges", "Fitting into existing or new openings"],
    "benefits": ["More light and easy garden access", "Suits both period and modern homes", "Often the most affordable garden door", "Warm double glazed panels"],
    "faqs": [
      ("Can French doors fit a small opening?", "Yes — French doors suit smaller openings well. Adding side panels makes the opening feel wider and lets in more light."),
      ("Bifold, sliding or French doors?", "It depends on the size of the opening and how you use the room. Our <a href=\"{R}blog/bifold-vs-sliding-vs-french-doors/\">comparison guide</a> explains the differences."),
    ],
  },
  {
    "slug": "patio-doors", "group": "Doors", "name": "Patio Doors", "short": "Patio doors", "tag": "Big glass panels that slide open",
    "icon": "bifold", "img": "illus-patio-doors", "alt": "Illustration of a sliding patio door partly open",
    "title": "Patio Doors London | uPVC Sliding Doors | Sam Double Glazing",
    "desc": "uPVC sliding patio doors supplied, fitted and replaced across London and Essex. No call-out charge. Free quotes for new patio doors and glass.",
    "intro": "Looking for patio doors in London? Patio doors include sliding, French and bi-fold styles. This page focuses on uPVC sliding patio doors; we also install <a href=\"{R}services/french-doors/\">French doors</a> and <a href=\"{R}services/bifold-doors/\">bi-fold doors</a>. Sam Double Glazing Ltd supplies and fits double glazed uPVC patio doors for homes across London and Essex, including Stratford, Walthamstow, Hornchurch and Upminster. Sliding panels bring daylight into your home without taking up swing space. We can replace an existing patio door or fit into a suitable new opening, and can replace just the glass if the door itself is still sound.",
    "offer": ["uPVC sliding patio doors", "Two, three and four panel layouts", "Smooth-running sliding tracks", "Secure multi-point locking", "White, grey and woodgrain finishes", "Replacement of old, stiff patio doors"],
    "benefits": ["Lots of daylight and a clear view", "No swing space needed", "Warm double glazed panels", "Good value for wide openings"],
    "faqs": [
      ("My old patio door is hard to slide — can you help?", "If the door is worn out, we can quote for a new one made to fit the opening. Send a photo of the whole door and your postcode."),
      ("What's the difference between patio and aluminium sliding doors?", "Both slide. Aluminium sliding doors have slimmer frames and can take larger panels; uPVC patio doors are often a more affordable option. Thermal performance depends on the complete door specification. See our <a href=\"{R}services/aluminium-sliding-doors/\">aluminium sliding doors</a> for wider glazing options."),
      ("How much do sliding patio doors cost in London?", "The price depends on the opening size, number of panels, frame finish, glazing and installation requirements. Send us photos and approximate measurements for a free initial quote."),
      ("Can you replace an existing patio door?", "Yes. We can measure the existing opening and recommend a suitable replacement, including the frame, glazing, locking and threshold options."),
      ("Do you cover my area?", "Yes. We cover all of London and nearby Essex, with no call-out charge. Contact us with your postcode and photos to discuss your installation."),
      ("Can I get a quote on WhatsApp?", "Yes. Send a photo of the existing door or opening, approximate width and height, and your postcode to 07399 331633. We will confirm what further measurements are needed."),
    ],
  },
  {
    "slug": "bifold-doors", "group": "Doors", "name": "Bi-fold Doors", "short": "Bi-fold doors", "tag": "Open the whole wall to the garden",
    "icon": "bifold", "img": "illus-bifold-doors", "alt": "Charcoal aluminium bi-fold doors folded open onto a garden patio",
    "h1": "Aluminium Bifold Doors",
    "title": "Aluminium Bifold Doors London & Essex | Supplied & Fitted | Sam Double Glazing",
    "desc": "Aluminium bifold doors supplied and fitted across London and Essex. 2 to 6 panel layouts, made to measure, 10-year frame guarantee. Free quotes: 07399 331633.",
    "extra": """
<h2>Bifold door sizes and panel layouts</h2>
<p>Bifold doors are made to measure, so the layout starts from the width of your opening. We keep each panel between about 600 mm and 1,000 mm wide: narrower than that and the doors look busy, wider and each leaf gets heavy to fold. As a rough guide:</p>
<ul class="ticks">
 <li><strong>Around 1.8 m wide:</strong> 2 or 3 panels</li>
 <li><strong>Around 2.4 m wide:</strong> 3 panels</li>
 <li><strong>Around 3 m wide:</strong> 3 or 4 panels</li>
 <li><strong>Around 3.6 m wide:</strong> 4 or 5 panels</li>
 <li><strong>Around 4.8 m wide:</strong> 5 or 6 panels</li>
</ul>
<p>With three panels you have two choices. All three can fold together to one side, which clears the whole opening. Or two can fold while the third works as an independent everyday door (a traffic door), hinged on the left or the right. You also choose whether the doors fold inwards or outwards and which side they stack on. We confirm the final layout at the free survey.</p>
<p>Want to see it first? Build your doors in our <a href="{R}design-your-window/">3D configurator</a>, pick the number of panels and the colour, and send the design to us.</p>
<h2>Bifold doors or sliding doors?</h2>
<p>Bifolds open almost the full width, so the room and the garden become one space in summer. The trade-off is more frame: every panel has its own uprights, so there is a little less glass when the doors are shut. <a href="{R}services/aluminium-sliding-doors/">Aluminium sliding doors</a> are the opposite. They have larger panes and a clearer view when closed, but one panel always stays in the opening. If the doors will be open on most warm days, choose bifolds. If you mainly want the view and the light all year, choose sliders. Our <a href="{R}blog/bifold-vs-sliding-vs-french-doors/">bifold, sliding and French doors guide</a> compares all three.</p>
<h2>How much do bifold doors cost?</h2>
<p>The price depends on the width and height of the opening, the number of panels, the colour, the glass and the threshold. Because every set is made to order, we give a fixed written price after measuring. For a quick estimate, send the opening size, your postcode and a photo on WhatsApp, or send a design from the configurator: designs sent between 7am and 10pm get an estimate within an hour.</p>
<h2>Broken or misted glass in a bifold door?</h2>
<p>You do not need a new set of doors. We replace the glass in the panel you have. <strong>The guide price is £250 to £350 per panel, fitted.</strong> Glass in doors has to be toughened, which usually takes 3 to 4 days to make. See <a href="{R}services/door-glass-replacement/">door glass replacement</a>.</p>
<h2>From survey to fitting</h2>
<p>We survey free of charge, usually the next day. If the doors are going into a new extension, we work with your builder to agree the opening size and threshold before anything is manufactured. The doors are then made to measure, and we confirm the lead time with your quote. We fit them and clear away afterwards. Frames are guaranteed for 10 years, glass for 10 years and locking mechanisms for 5 years.</p>
<h2>Bifold doors across London and Essex</h2>
<p>From our base in Ilford we fit bifold doors across <a href="{R}areas/east-london/">East London</a> and the rest of <a href="{R}areas/">London</a>, and into Essex, including <a href="{R}double-glazing-romford/">Romford</a>, <a href="{R}double-glazing-hornchurch/">Hornchurch</a>, <a href="{R}double-glazing-upminster/">Upminster</a>, <a href="{R}double-glazing-brentwood/">Brentwood</a>, <a href="{R}double-glazing-chelmsford/">Chelmsford</a>, Loughton and Chigwell.</p>
""",
    "intro": "Bi-fold doors fold back like a concertina so you can open almost the whole width of the room to the garden — perfect for kitchens, extensions and summer.",
    "offer": ["Aluminium bi-fold doors", "2 to 6 panel layouts", "Fold inward or outward, to the left or right", "A 'traffic door' for everyday use", "Low threshold options", "Colours including black, anthracite grey and white"],
    "benefits": ["Opens the full width of the opening", "Brings the garden into the room", "Secure locking on every panel", "Warm double glazed panels"],
    "faqs": [
      ("What is a traffic door?", "A single panel that opens on its own, like a normal door, so you don't have to fold the whole set back for everyday use."),
      ("How many panels do I need?", "It depends on the width of the opening — we keep each panel a sensible width so the doors look right and run smoothly, and we'll recommend a layout with your quote."),
      ("Are bifold doors better than sliding doors?", "Neither is better for every home. Bifolds open almost the full width of the opening. Sliding doors have bigger panes and slimmer sightlines when closed. See our <a href=\"{R}blog/bifold-vs-sliding-vs-french-doors/\">comparison guide</a>."),
      ("Do you fit uPVC bifold doors?", "We supply bifold doors in aluminium only. Aluminium is stronger, so the frames can be slimmer and the panels stay square as they fold."),
      ("Can you fit bifold doors in a new extension?", "Yes. We agree the opening size and threshold with your builder first, then measure once the opening is formed, before the doors are made."),
      ("What guarantee comes with bifold doors?", "Frames 10 years, glass 10 years and locking mechanisms 5 years. We are fully insured."),
    ],
  },
  {
    "slug": "aluminium-sliding-doors", "group": "Doors", "name": "Aluminium Sliding Doors", "short": "Aluminium sliding doors", "tag": "Slim frames and huge glass panels",
    "icon": "bifold", "img": "illus-sliding-doors", "alt": "Dark framed aluminium sliding patio doors opening onto a garden",
    "title": "Aluminium Sliding Doors London | Sam Double Glazing Ltd",
    "desc": "Aluminium sliding patio doors supplied and fitted in London and Essex. Slim frames, double glazing and free quotes from our Ilford-based team.",
    "intro": "Looking for aluminium sliding doors in London? Sam Double Glazing Ltd supplies and installs aluminium sliding patio doors for extensions, kitchen renovations and existing openings. We cover all of London and nearby Essex, with no call-out charge, including Stratford, Walthamstow, Hornchurch and Upminster. Slim frames and large glazed panels bring natural light into your home without needing swing space. We help you choose a suitable panel layout, frame finish, glazing and threshold for your opening.",
    "offer": ["Two, three and four panel aluminium sliders", "Slim frames for maximum glass", "Smooth, easy-running rollers", "Multi-point locking", "Powder-coated colours, single or dual colour", "Fitting into extensions and existing openings"],
    "benefits": ["The most glass and the best view", "No swing space needed", "Strong, long-lasting frames", "Modern, minimal look"],
    "faqs": [
      ("Sliding doors or bi-fold doors?", "Sliding doors give bigger panes of glass and a better view when closed; bi-folds open more of the width. Our <a href=\"{R}blog/bifold-vs-sliding-vs-french-doors/\">guide</a> compares them."),
      ("Are aluminium sliding doors secure?", "We offer multi-point locking and suitable safety glazing. The exact security specification depends on the chosen system."),
      ("How much do aluminium sliding doors cost in London?", "The price depends on the opening size, panel configuration, profile, glazing, finish and installation requirements. Send your approximate dimensions, postcode and photos for a free initial quote."),
      ("Can you fit aluminium sliding doors in a new extension?", "Yes. We can work with your builder to confirm the opening dimensions, threshold and installation requirements before manufacture."),
      ("What is the difference between aluminium and uPVC patio doors?", "Aluminium systems can accommodate slim frames and larger glass panels depending on the profile. uPVC is often a more economical option. Compare our <a href=\"{R}services/patio-doors/\">patio doors</a> or <a href=\"{R}services/bifold-doors/\">bi-fold doors</a>."),
      ("Can I get a free quote on WhatsApp?", "Yes. Send photographs or drawings, approximate width and height, preferred colour and postcode to 07399 331633. We will confirm what further information is needed."),
    ],
  },
  {
    "slug": "conservatories", "group": "Conservatories & roofs", "name": "Conservatories", "short": "Conservatories", "tag": "Extra living space full of light",
    "icon": "home", "img": "illus-conservatory", "alt": "Illustration of a white conservatory",
    "title": "Conservatories London | Sam Double Glazing Ltd",
    "desc": "uPVC conservatories designed, supplied and fitted across London, plus repairs and glass replacement for existing conservatories. Free quotes: 07399 331633.",
    "intro": "A conservatory adds a bright extra room to your home — a dining space, playroom, office or somewhere to enjoy the garden all year.",
    "extra": """
<h2>Conservatory glass replacement</h2>
<p>Misted, cracked or broken glass in a conservatory window or door can be changed without replacing the frame, as long as the frame is sound. We measure the unit, have a new one made to size and fit it. New glass is guaranteed for 10 years.</p>
<p>Send a photo of the whole conservatory and a close-up of the pane, with your postcode. Glass prices depend on size and type: see our <a href="{R}repair-prices/">repair price guide</a>. For doors, hinges and other faults, see <a href="{R}conservatory-glass-door-repairs/">conservatory glass, window and door repairs</a>.</p>
""",
    "offer": ["New uPVC conservatories in a range of styles", "Double glazed windows and doors throughout", "Replacement of failed or misted conservatory glass", "Repairs to conservatory doors, locks and hinges", "Help with layout and design"],
    "benefits": ["More living space without moving house", "Natural light all year round", "Direct access to the garden", "Low-maintenance uPVC frames"],
    "faqs": [
      ("Do I need planning permission for a conservatory?", "Many conservatories fall under permitted development, but it depends on the size, position and your property. We'll explain what applies when we survey, and you can check with your local council."),
      ("Can you replace glass in my existing conservatory?", "Yes — we replace misted, cracked or broken conservatory glass units. See <a href=\"{R}services/double-glazed-glass-replacement/\">glass replacement</a>."),
    ],
  },
  {
    "slug": "roof-lanterns", "group": "Conservatories & roofs", "name": "Roof Lanterns", "short": "Roof lanterns", "tag": "Daylight for flat roofs and extensions",
    "icon": "skylight", "img": "card-roof-lanterns", "alt": "White roof lantern fitted on a flat roof",
    "video": {"hero": True, "src": "videos/roof-lantern-flat-roof.mp4", "poster": "roof-lantern-video-poster", "title": "Roof lantern we fitted on a flat-roof extension", "caption": "A walk around one of our recent installs: a pyramid roof lantern on a flat-roof extension in London, with LED strip lighting around the inside."},
    "title": "Roof Lanterns London | Sam Double Glazing Ltd",
    "desc": "Roof lanterns supplied and fitted across London for flat-roof extensions, kitchens and orangeries. Free, no-obligation quotes — 07399 331633.",
    "intro": "A roof lantern is a glazed roof light that sits on a flat roof, flooding the room below with daylight — ideal for kitchen extensions and orangeries.",
    "offer": ["Aluminium roof lanterns for flat roofs", "Sizes to suit your extension", "Double glazed, energy-efficient glass", "Self-cleaning and solar-control glass options", "Replacement of old or leaking roof lights"],
    "benefits": ["Far more daylight than wall windows", "Makes deep extensions feel open and bright", "Slim, modern frames", "Warm double glazing"],
    "faqs": [
      ("Do you also fit flat rooflights?", "Yes. If you prefer a lower, frameless look, we also fit <a href=\"{R}services/flat-rooflights/\">flat rooflights with stepped glass units</a>."),
      ("Will a roof lantern make the room too hot?", "Solar-control glass helps keep the room comfortable in summer. We'll recommend the right glass for which way your roof faces."),
      ("Can you replace an existing roof light?", "Yes — we can replace old, leaking or misted roof lights with a modern roof lantern."),
    ],
  },
  {
    "slug": "flat-rooflights", "group": "Conservatories & roofs", "name": "Flat Rooflights (Stepped Glass Units)", "short": "Flat rooflights", "tag": "Frameless flat glass skylights for flat roofs",
    "icon": "skylight", "img": "flat-rooflight-stepped-unit", "alt": "Frameless flat rooflight with a stepped double glazed unit fitted on a flat roof",
    "title": "Flat Rooflights & Frameless Skylights London | Sam Double Glazing",
    "desc": "Frameless flat rooflights with stepped double glazed units, supplied and fitted on flat roofs across London. Free quote and photo pricing: 07399 331633.",
    "intro": "A flat rooflight is a sheet of double glazing that sits on a raised upstand on your flat roof. We use a stepped glass unit: the top pane is larger than the one below, so it overhangs the upstand with no frame on top. The result is a clean, frameless look from inside and outside, and as much daylight as possible for an extension, kitchen or landing.",
    "offer": ["Frameless flat rooflights with stepped double glazed units", "Made to measure for new or existing upstands", "Toughened and laminated safety glass options", "Solar-control and self-cleaning glass options", "Replacement of old domed or framed roof lights with a flat glass unit"],
    "benefits": ["No frame on top, so it looks clean from below", "Flat glass lets in more light than small domed roof lights", "Rain runs off the overhanging top pane", "Warm double glazing for extensions and kitchens"],
    "faqs": [
      ("What is a stepped glass unit?", "It is a double glazed unit where the outer pane is bigger than the inner pane. The inner pane drops into the upstand and the outer pane sits over the top edge, so no frame is needed on top."),
      ("What is the difference between a flat rooflight and a roof lantern?", "A flat rooflight is a single flat sheet of glass on the roof. A <a href=\"{R}services/roof-lanterns/\">roof lantern</a> is a raised, pyramid-shaped glazed roof. Flat rooflights are lower and more discreet; lanterns give more height and a feature look."),
      ("Can you fit one on my existing flat roof?", "Usually yes, if there is an existing opening and upstand, or one can be formed. Send photos and rough sizes on WhatsApp and we will tell you what is needed."),
      ("Do you repair rooflights?", "We supply and fit new flat rooflights. We do not offer repairs on existing rooflights."),
    ],
  },
  {
    "slug": "misted-glass-replacement", "group": "Glass & repairs", "name": "Misted Double Glazing Repair in London", "h1": "Misted & Blown Double Glazing Repairs in London", "short": "Misted glass replacement", "tag": "Clear glass again — no new window needed",
    "icon": "glass", "img": "card-misted-glass", "alt": "Misted window before and the same window clear after the sealed glass units were replaced",
    "title": "Misted & Blown Double Glazing Repairs London | Free Quote",
    "extra": """
<h2>How much does a misted or blown unit cost to replace?</h2>
<p><strong>Double glazed window units cost from £100 to £250 fitted, depending on size.</strong> Toughened safety glass, patterned glass and door-sized units cost more. Quotes are free, there is no call-out charge, and the new glass is guaranteed for 10 years. See the <a href="{R}repair-prices/">repair price guide</a> for the full list.</p>
<p>In Ilford? Read <a href="{R}misted-double-glazing-repairs-ilford/">misted double glazing repairs in Ilford</a>.</p>
""",
    "desc": "Misted double glazing repair in Ilford, East London and nearby Essex. Replace foggy or blown glass without changing sound frames. Free quote: 07399 331633.",
    "intro": "Are your double glazed windows cloudy, foggy, steamed up or misted between the panes? Sam Double Glazing Ltd provides misted double glazing repair across London and nearby Essex, with no call-out charge, including Ilford, Barking, Dagenham, Romford, Walthamstow, Loughton and Chigwell. We replace failed sealed glass units while keeping your existing frames where sound. Send us photos, your postcode and approximate glass sizes on WhatsApp for a free, no-obligation quote.",
    "offer": ["New sealed glass units made to measure", "Fitted into your existing uPVC or aluminium frames", "Clear, obscure and toughened glass", "Windows, doors and conservatories", "New glazing packers and seals where needed"],
    "benefits": ["300+ glass units replaced across London", "Window units from £100 to £250 fitted, depending on size", "Much cheaper than a new window", "Usually done in a single visit once the unit is made", "Glass – 10 years guarantee"],
    "faqs": [
      ("Why is my double glazing misty between the panes?", "The seal around the unit has failed and moist air has got in. Wiping won't help — the unit needs replacing. Our <a href=\"{R}blog/misted-double-glazing-how-to-fix-it/\">misted glass guide</a> explains more."),
      ("Do I need a whole new window?", "Usually not. If the frame is sound, we just replace the sealed glass unit."),
      ("How much does misted double glazing repair cost?", "As a guide, a double glazed window unit costs from £100 to £250 fitted, depending on size. Thickness, safety glass and access also affect the price. Send photos, approximate sizes and your postcode for a free quote before booking."),
      ("What is a blown double glazed unit?", "It is the same thing as a misted unit. The edge seal has failed, damp air has got between the panes and the unit no longer insulates as it should. The cure is a new sealed unit in the existing frame."),
      ("Can you remove condensation from between the glass panes?", "Condensation between panes usually means the sealed unit has failed. We replace the failed unit rather than just cleaning the glass. Condensation on the room-facing surface may instead be a ventilation issue."),
      ("How long does glass replacement take?", "We confirm the lead time when quoting. Once the made-to-measure sealed unit is ready, fitting can usually be completed in one visit."),
      ("Do you repair other window faults?", "Yes. We also provide <a href=\"{R}services/window-door-repairs/\">window and door repairs</a>, including faulty hinges and locking mechanisms. We assess whether repair or replacement is appropriate."),
    ],
  },
  {
    "slug": "double-glazed-glass-replacement", "group": "Glass & repairs", "name": "Double Glazed Glass Replacement", "short": "Glass replacement", "tag": "Broken, cracked or old glass units replaced",
    "icon": "glass", "img": "card-misted-glass-panes", "alt": "Four misted window panes before and the same window clear after the glass units were replaced",
    "figure": {"img": "frosted-glass-unit-fitted", "alt": "New frosted (obscure) double glazed unit fitted in a white uPVC window", "title": "Frosted and obscure glass", "caption": "A new frosted double glazed unit we fitted for privacy. We supply clear, frosted and patterned obscure glass, with toughened safety glass where it is needed."},
    "title": "Double Glazed Glass Replacement London | Sam Double Glazing",
    "desc": "Replace broken or cracked double glazed glass in Ilford, East London and nearby Essex without replacing sound frames. Free quotes: 07399 331633.",
    "intro": "Our glaziers replace broken, cracked or old double glazed units in windows, doors and conservatories across London, including Ilford, Dagenham, Loughton and Chigwell. Where the frame is sound, we fit a new made-to-measure sealed unit without replacing the whole window.",
    "offer": ["Broken and cracked glass units replaced", "<a href=\"{R}services/door-glass-replacement/\">Door glass replaced</a> without changing the door", "Toughened and laminated safety glass", "Obscure (frosted) glass for privacy", "Upgrades to more energy-efficient glass", "Windows, doors and conservatory roofs"],
    "benefits": ["Safe and secure again quickly", "Warmer rooms with modern glass", "No need to replace the frame", "Open 7 days, 7am – 10pm"],
    "faqs": [
      ("My glass is broken — how quickly can you help?", "Call us on <a href=\"tel:{TEL}\">{PHONE}</a> — we're open 7 days, 7am to 10pm. We'll make the window or door safe and secure and arrange the new glass unit."),
      ("Do doors need safety glass?", "Glass in and around doors, and low-level glass, usually needs to be toughened or laminated safety glass. We'll always fit the right type."),
    ],
  },
  {
    "slug": "window-door-repairs", "group": "Glass & repairs", "name": "Window & Door Repairs", "h1": "Double Glazing Repairs", "short": "Window & door repairs", "tag": "Hinges, locks, handles and dropped doors",
    "icon": "wrench", "img": "card-window-hinge", "alt": "Rusted window hinge before and new hinge after",
    "figure": {"img": "illus-upvc-door-rubbing-sill", "alt": "Illustration: a dropped uPVC door rubbing on the sill at the lock side", "title": "Dropped doors that rub on the floor", "caption": "Illustration. When a uPVC door drops, the bottom corner on the lock side starts to drag on the sill and the locks stop lining up. We realign and re-pack the door so it closes and locks freely again."},
    "title": "Double Glazing Repairs East London | Window & Door Repairs | Sam Double Glazing",
    "desc": "Double glazing repairs in Ilford, East London and nearby Essex: uPVC window and door hinges, locks, handles and misted glass fixed. Free quotes: 07399 331633.",
    "intro": "We carry out double glazing repairs on uPVC and aluminium windows and doors across London and nearby Essex, with no call-out charge. Most faults don't need a new window or door: we replace worn parts such as hinges, handles and locks, adjust dropped doors and change misted glass units.",
    "extra": """
<h2>uPVC window repairs</h2>
<p>See <a href="{R}services/upvc-window-repairs/">uPVC window repairs</a> for faults, causes and guide prices. In short: a window that drops, sticks or will not pull in tight usually needs <a href="{R}services/window-hinge-repair/">new hinges</a>. A handle that spins or will not turn points to the <a href="{R}services/window-handle-lock-repair/">handle or the locking mechanism</a>. A whistle or a draught from a closed window is normally a <a href="{R}services/draughty-window-seal-replacement/">worn seal</a>. And mist between the panes means the glass unit has failed and needs <a href="{R}services/misted-glass-replacement/">replacing</a>, with the frame left in place.</p>
<h2>uPVC door repairs</h2>
<p>Doors that catch on the sill, need lifting to lock or have a floppy handle are covered on our <a href="{R}services/upvc-door-repairs/">uPVC door repairs</a> page. For gearboxes, cylinders and multi-point locks, see <a href="{R}services/door-lock-repair/">door lock repair and replacement</a>. For patio, French and bifold doors, see <a href="{R}services/patio-door-repair/">patio and French door repair</a>.</p>
<h2>Double glazing repair costs</h2>
<p>Typical fitted prices for glass units, hinges, handles and lock mechanisms are listed on our <a href="{R}repair-prices/">repair price guide</a>. Quotes are free and there is no call-out charge. Send a photo and your postcode and we will give you a fixed price before any work starts.</p>
<h2>Local double glazing repairs</h2>
<p><a href="{R}double-glazing-repairs-ilford/">Double glazing repairs in Ilford</a> · <a href="{R}double-glazing-repairs-romford/">Double glazing repairs in Romford</a> · <a href="{R}window-repairs-dagenham/">Dagenham</a> · <a href="{R}window-repairs-loughton/">Loughton</a> · <a href="{R}window-repairs-chigwell/">Chigwell</a></p>
""",
    "offer": ["<strong>Hinges</strong> — stiff, sagging or broken hinges replaced", "<strong>Locks and handles</strong> — faulty multi-point locks and snapped handles", "<strong>Dropped uPVC doors</strong> — adjusted and re-packed so they close and lock", "<strong>Patio, French and bifold doors</strong> — misted or broken glass replaced", "<strong>Draughty frames</strong> — seals and gaskets replaced"],
    "benefits": ["Usually far cheaper than replacing", "Security restored", "Draughts and leaks stopped", "Send a photo for a quick price"],
    "faqs": [
      ("My uPVC door has dropped and won't lock — do I need a new one?", "Usually not. A dropped door can normally be adjusted and re-packed so it closes and locks properly again."),
      ("Can you repair windows you didn't fit?", "Yes — we repair most uPVC and aluminium windows and doors, whoever fitted them."),
      ("Is it worth repairing 20 or 25-year-old double glazing?", "Usually, yes. If the frames are still straight and solid, new glass units, hinges and locks give the windows many more years for much less than replacing them. If the frames themselves have failed, we will tell you and quote for new ones."),
      ("How much do double glazing repairs cost?", "It depends on the part. Typical fitted prices are on our <a href=\"{R}repair-prices/\">repair price guide</a>, and every quote is free with no call-out charge."),
    ],
  },
  {
    "slug": "upvc-window-repairs", "group": "Glass & repairs", "name": "uPVC Window Repairs", "h1": "uPVC Window Repairs in London", "short": "uPVC window repairs", "tag": "Windows that won't close, lock or open", "repair": True,
    "icon": "window", "img": "card-window-hinge-top", "alt": "Worn top hinge on a uPVC window before, and the new hinge we fitted after",
    "title": "uPVC Window Repairs London | Handles from £60 | Free Quotes",
    "desc": "Window won't close, lock or open? uPVC windows repaired across London. Handles from £60, hinges from £150 a pair, fitted. No call-out charge. 07399 331633.",
    "intro": "Window won't close, lock or open? Send a photo on WhatsApp and get an estimate within 1 hour, 7am to 10pm. We repair uPVC and aluminium windows anywhere in London, and there is no call-out charge.",
    "offer": ["<strong><a href=\"{R}services/window-hinge-repair/\">Hinges</a>:</strong> windows that drop, stick or leave a gap", "<strong><a href=\"{R}services/window-handle-lock-repair/\">Handles</a>:</strong> loose, snapped or spinning, or the key is lost",
              "<strong>Locking mechanisms:</strong> windows stuck shut or stuck open", "<strong><a href=\"{R}services/draughty-window-seal-replacement/\">Seals</a>:</strong> draughts and whistling when the window is shut",
              "<strong><a href=\"{R}services/misted-glass-replacement/\">Glass</a>:</strong> misted, cracked or broken panes changed, frame kept"],
    "benefits": ["Usually far cheaper than a new window", "Most hinges, handles and locks are done in one visit", "Parts guaranteed for 5 years and new glass for 10 years", "No call-out charge, and you know the price before work starts"],
    "extra": """
<h2>What is wrong with your window, and what does it cost?</h2>
<p>These are guide prices and include supply and fitting. The final price depends on size, type of glass, access and your location. Send a photo for an exact quote.</p>
<div class="ptable"><table><thead><tr><th>What you see</th><th>Usual cause</th><th>Guide price, fitted</th></tr></thead><tbody>
<tr><td>Window drops, sticks or leaves a gap</td><td>Worn hinges</td><td>Pair of hinges: £150 to £250</td></tr>
<tr><td>Handle is loose, snapped or the key is lost</td><td>Broken handle</td><td>New handle: from £60</td></tr>
<tr><td>Handle turns but the window will not open or lock</td><td>Failed locking mechanism</td><td>New mechanism: from £150</td></tr>
<tr><td>Mist or water between the two panes</td><td>Failed glass unit</td><td>New glass unit: £100 to £250</td></tr>
<tr><td>Cracked or smashed glass</td><td>Broken glass unit</td><td>New glass unit: £100 to £250. Small toughened unit: from £140</td></tr>
<tr><td>Cold air or whistling when it is shut</td><td>Flat or shrunken seals</td><td>Priced from your photo</td></tr>
</tbody></table></div>
<h2>Window stuck open tonight?</h2>
<p>Do not force the handle, because that can break the lock inside the window. Take a photo from indoors and send it with your postcode, or call <a href="tel:{TEL}">{PHONE}</a>. We are open 7 days a week, 7am to 10pm. We are not a 24-hour service, but WhatsApp messages sent overnight are answered by 8am.</p>
<h2>How a window repair works</h2>
<ol>
<li><strong>Send two photos and your postcode.</strong> One of the whole window and one close-up of the problem. Tell us which floor it is on.</li>
<li><strong>Get your estimate.</strong> Within 1 hour, 7am to 10pm. Many repairs can be priced from photos.</li>
<li><strong>We visit.</strong> Usually the next day if we need to measure or check a part. The visit is free.</li>
<li><strong>We fix it.</strong> Most hinges, handles and locks are done in one visit. Glass is measured first and then fitted.</li>
</ol>
<p>Repairs up to £250 need no deposit. You pay when the work is finished.</p>
<h2>More than one window to fix?</h2>
<p>Tell us about anything else in the house that is misted, stiff or hard to lock, and send one photo per room. We price each repair on its own line, so you can decide what to do now and what can wait.</p>
<h2>Repair or a new window?</h2>
<p>If the frame is straight and solid, a repair is nearly always the better buy. If the frame is cracked or warped, or the parts are no longer made, we will tell you and price a <a href="{R}services/upvc-windows/">new uPVC window</a> instead.</p>
<h2>Where we repair windows</h2>
<p>We are based in Ilford, so East London is closest: <a href="{R}double-glazing-repairs-ilford/">Ilford</a>, Barking, <a href="{R}window-repairs-dagenham/">Dagenham</a>, <a href="{R}double-glazing-repairs-romford/">Romford</a>, Stratford, Walthamstow, Wanstead and Woodford. We also travel across the rest of London.</p>
""",
    "faqs": [
      ("How much does it cost to repair a uPVC window in London?", "As a guide, a new handle is from £60, a pair of hinges £150 to £250 and a locking mechanism from £150, all fitted. A new double glazed unit is £100 to £250. Quotes are free and there is no call-out charge."),
      ("Why won't my uPVC window close?", "Usually the hinges are worn, the window has dropped, or the lock no longer lines up with the frame. Our guide to <a href=\"{R}blog/window-wont-close/\">windows that won't close</a> explains more."),
      ("Can you repair a window another company fitted?", "Yes. We repair most uPVC and aluminium windows, whoever fitted them. A photo of the hinge, handle or lock helps us bring the right part."),
      ("How soon can you come?", "For most repairs we can visit the next day. Broken glass is measured the same day and can be boarded up if the house is not secure."),
      ("Which windows do you not repair?", "We do not repair tilt and turn windows, roof windows or rooflights."),
      ("Is the repair guaranteed?", "Yes. Parts fitted during a repair are guaranteed for 5 years and replacement glass for 10 years."),
    ],
  },
  {
    "slug": "window-hinge-repair", "group": "Glass & repairs", "name": "Window Hinge Repair", "short": "Window hinge repair", "tag": "Sagging, stiff or broken hinges fixed",
    "icon": "wrench", "img": "card-window-hinge", "alt": "Rusted uPVC window hinge before and new hinge after",
    "video": {"voice": True, "src": "videos/window-hinge-replacement-3d.mp4", "poster": "window-hinge-3d-poster", "duration": "PT59S", "date": "2026-12-26T21:05:00+00:00", "title": "How we replace worn window hinges", "caption": "A 3D animation of the job, step by step: why the window drops and scrapes, how the glass is held while the old friction stay hinges come off, and how the new pair is fitted and set square. The drop is shown bigger than real life.",
              "transcript": ["You pull it shut, and it scrapes the frame. You open the window, and it drops. And there\u2019s still a cold gap in the corner.", "It could be worn window hinges. Look what\u2019s hiding at the top and the bottom. It\u2019s called a friction stay. These hinges support the opening window, and help keep it aligned.", "Over the years, the joints wear out. The arm goes loose. So the corner sags, and the window can\u2019t sit flat.", "First, I hold the glass with suction lifters. Then I undo the frame screws, top and bottom, and lift the window out.", "I match the new pair. Matching length, and stack height. The new hinges go on the window first. Then I lift it back in, screw them to the frame, and adjust it, nice and square.", "Now, watch. It opens smoothly. It stays where you leave it. And it closes flat against the frame. No gap. No scraping.", "I\u2019m Sam, from Sam Double Glazing. A pair of window hinges starts from one hundred and fifty pounds, fitted. Send me a photo of yours on WhatsApp."]},
    "title": "Window Hinge Repair London | uPVC Hinges Replaced | Sam Double Glazing Ltd",
    "desc": "uPVC and aluminium window hinges repaired and replaced across London. Windows that sag, stick, won't close or won't lock fixed in one visit. Free quotes: 07399 331633.",
    "intro": "If a window drops, sticks, won't close properly or swings open in the wind, the hinges are usually worn out. We replace the hinges and set the window back in line, so it opens, closes and locks properly again.",
    "offer": ["Friction stay hinges replaced on casement windows", "Easy-clean and egress (fire escape) hinges", "Sagging sashes lifted and re-packed", "Restrictors fitted on upper-floor windows", "Locking checked and adjusted after the repair"],
    "benefits": ["Usually done in one visit", "Far cheaper than a new window", "Window closes, seals and locks properly again", "Send a photo or short video for a quick price"],
    "faqs": [
      ("How do I know if my window hinges need replacing?", "Common signs are a window that drops when you open it, rubs on the frame, won't stay open, won't close flush or only locks if you push hard. Rust or cracks on the metal hinge arms are another sign."),
      ("Can you match the hinges on my old windows?", "Usually, yes. Send us a photo of the hinge and the length of the hinge arm, and we'll bring the right size. We repair most uPVC and aluminium windows, whoever fitted them."),
      ("Is a broken hinge dangerous?", "It can be. A window with a failed hinge can drop out of line or swing open, and on upper floors that is a safety risk. It's worth fixing early."),
    ],
  },
  {
    "slug": "door-lock-repair", "group": "Glass & repairs", "name": "Door Lock & Mechanism Repair", "h1": "uPVC Door Lock Repair & Replacement", "short": "Door lock repair", "tag": "uPVC doors that won't lock or open",
    "icon": "door", "img": "door-handle-spinning-poster", "alt": "uPVC door handle spinning loosely because the lock mechanism has failed",
    "video": {"hero": True, "src": "videos/door-handle-spinning.mp4", "poster": "door-handle-spinning-poster", "title": "A uPVC door handle that spins without locking", "duration": "PT4S", "caption": "Video from one of our call-outs: the handle turns freely but the door will not lock or open properly. This usually means the gearbox or the handle spindle has failed, and we replace it."},
    "title": "uPVC Door Lock Repair & Replacement London | Multi-Point Locks | Sam Double Glazing",
    "extra": """<h2>uPVC door stuck shut?</h2>
<p>Do not force the handle or the key, because that can turn a small repair into a new lock. Send a photo of the whole door and one of the handle, with your postcode, or call <a href="tel:{TEL}">{PHONE}</a>. Tell us if it is your only way in or out. A new door gearbox starts at £190 fitted. If the door has only dropped, realigning it may be enough.</p>
<p>Door catching on the sill, draughty or damaged as well? See all our <a href="{R}services/upvc-door-repairs/">uPVC door repairs</a>.</p>""",
    "desc": "uPVC door locks, multi-point mechanisms (gearboxes), handles and cylinders repaired and replaced across London. Free quotes: 07399 331633.",
    "intro": "When a uPVC door won't lock, the handle goes floppy or you have to lift it hard, the problem is usually the multi-point mechanism or a door that has dropped. We find the cause, fix the door's alignment and replace only the parts that have failed.",
    "offer": ["Multi-point locking mechanisms (gearboxes) replaced", "Floppy or snapped handles replaced", "Euro cylinders replaced, including anti-snap cylinders", "Dropped doors adjusted so the lock lines up again", "Hinges and keeps adjusted or replaced", "uPVC front, back, French and patio doors"],
    "benefits": ["Security restored the same visit where possible", "We fix the cause, not just the lock", "No new door needed in most cases", "Send a photo of the edge of the door for a quick price"],
    "faqs": [
      ("My uPVC door won't lock — is it the lock or the door?", "Often it's both. When a door drops even a few millimetres, the locking points stop lining up and forcing the handle strains the mechanism. We adjust the door first, then replace the mechanism if it has been damaged."),
      ("What should I send for a quote?", "A photo of the whole door, a photo of the metal strip on the edge of the door (where the lock points are), and a short note of what happens when you lift the handle."),
      ("Can you upgrade to an anti-snap cylinder?", "Yes. We can fit an anti-snap euro cylinder when we repair the lock, or on its own."),
    ],
  },
  {
    "slug": "upvc-door-repairs", "group": "Glass & repairs", "name": "uPVC Door Repairs", "short": "uPVC door repairs", "tag": "Dropped doors, locks, handles and hinges fixed", "repair": True,
    "icon": "door", "img": "illus-upvc-door-rubbing-sill", "alt": "Illustration: a dropped uPVC door rubbing on the sill at the lock side", "img_caption": "Illustration: a dropped uPVC door dragging on the sill.",
    "video": {"voice": True, "src": "videos/dropped-upvc-door-repair-3d.mp4", "poster": "dropped-upvc-door-3d-poster", "duration": "PT71S", "date": "2026-12-26T19:00:00+00:00", "title": "How we fix a dropped uPVC door", "caption": "A 3D animation of the repair, step by step: why the lock side drops, how the top hinge is adjusted, and how the glass is packed (toe and heeled) so the door closes and locks again. The drop is shown bigger than real life.",
              "transcript": ["Every morning, the same fight with this door. You push it. You lift the handle. And it still won\u2019t lock.", "The door isn\u2019t finished. It\u2019s dropped. The lock side has sunk by a few millimetres, so it drags on the frame, and the lock can\u2019t find its keep.", "Why does it happen? The glass is heavy. If it isn\u2019t supported properly, the handle side of the door can drop over time.", "So first, I go to the hinges. These are flag hinges. The cover comes off the top one, the Allen key goes in, and I turn it a little at a time. The corner lifts.", "Sometimes, that\u2019s not enough. So now, I make the glass do the work. The beads come off. I pack the bottom hinge corner, then lift the handle side, and pack the opposite top corner. Now the glass works like a brace, right across the door, and it holds that corner up. In the trade, we call it toe and heel.", "Beads back on. Closes smoothly. Handle up. Turn the key. Locked.", "I\u2019m Sam, from Sam Double Glazing. If your door is dragging, don\u2019t force it. You could break the lock. Send me a video on WhatsApp, and I\u2019ll tell you what it needs."]},
    "figure": {"title": "The most common fault: a dropped door", "caption": "When a uPVC door drops, the bottom corner on the lock side drags on the sill and the locking points stop lining up with the frame."},
    "h1": "uPVC Door Repairs in London & East London",
    "title": "uPVC Door Repairs London | Locks, Hinges & Dropped Doors | Sam Double Glazing",
    "desc": "uPVC door repairs in London: dropped doors, failed multi-point locks, handles, hinges and panels fixed. Open 7 days. Call 07399 331633.",
    "intro": "A uPVC door that catches, will not lock or lets in a draught can nearly always be repaired. We fix front doors, back doors and French doors across London with no call-out charge, replacing only the parts that have failed.",
    "offer": ["<strong>Dropped doors</strong> realigned and re-packed (toe and heeled) so they close without lifting", "<strong>Multi-point locks and gearboxes</strong> <a href=\"{R}services/door-lock-repair/\">repaired or replaced</a>",
              "<strong>Cylinders</strong> replaced, with an anti-snap option", "<strong>Handles</strong> that are floppy, stiff or snapped replaced", "<strong>Hinges</strong> adjusted or replaced",
              "<strong>Door panels</strong> that are cracked, faded or kicked in <a href=\"{R}services/door-panel-replacement/\">replaced</a>", "<strong>Seals</strong> replaced to stop draughts and rattles",
              "<strong><a href=\"{R}services/door-glass-replacement/\">Door glass</a></strong> that is misted or broken replaced with toughened units"],
    "benefits": ["Far cheaper than a new door when the frame is sound", "The door locks properly again, so the house is secure", "We fix the cause, not just the symptom", "Parts fitted during repairs guaranteed for 5 years, glass for 10 years", "Free quote from a photo and no call-out charge"],
    "extra": """
<h2>What is wrong with your uPVC door?</h2>
<p>Most faults show up as one of a handful of symptoms. Here is what each one usually means.</p>
<ul class="ticks">
 <li><strong>It catches on the sill or frame.</strong> The door has dropped on the lock side. The glass or panel inside a uPVC door acts as its brace, and when the packers holding it slip, the door sags. We re-pack it diagonally (called toe and heeling) and adjust the hinges.</li>
 <li><strong>You have to lift the door or the handle hard to lock it.</strong> The hooks and bolts no longer line up with the keeps in the frame, again usually because the door has dropped. Forcing it is what breaks the gearbox, so get it adjusted early.</li>
 <li><strong>The handle is floppy or does not spring back.</strong> Either the springs in the handle have gone or the gearbox behind it has failed.</li>
 <li><strong>The key will not turn, or turns without locking.</strong> The cylinder or the gearbox has failed. If the door is stuck shut, do not force it: call us.</li>
 <li><strong>There is a draught or a rattle when it is shut.</strong> The seals have flattened or the door is not pulling in tight against the frame.</li>
 <li><strong>It sticks in hot weather.</strong> uPVC expands in the sun, dark colours most of all. A small adjustment gives it the clearance it needs.</li>
</ul>
<p>Door stuck shut? See <a href="{R}services/door-lock-repair/">door lock repair</a> for what to do first.</p>
<h2>uPVC French door repairs</h2>
<p>French doors have two leaves that must line up with each other as well as with the frame, so a small drop on one side is enough to stop them locking. We realign the leaves, adjust or replace the hinges, and replace the lock mechanism or the bolts on the second door if they have failed.</p>
<h2>Repair or a new door?</h2>
<p>If the frame is straight and the door itself is not warped or split, a repair is the sensible choice: the parts that wear out (lock, handles, hinges, seals, panel and glass) can all be replaced on their own. A new door makes sense when the frame is damaged, the door has bowed, or parts for an old lock are no longer made. In that case we can show you <a href="{R}services/front-doors/">new uPVC and composite doors</a>. We will always tell you which it is before you spend anything.</p>
<h2>How a uPVC door repair works</h2>
<p>Send a photo of the whole door, a close-up of the metal strip on its edge, and a line about what it does. Many repairs can be priced from that. Adjustments, handles and cylinders are normally done in one visit. If a gearbox or hinge has to be ordered, we confirm the return date with you. Door glass has to be toughened, which takes about 3 to 4 days to make.</p>
<p>We are open 7 days a week, 7am to 10pm. Repairs up to £250 need no deposit and are paid for on completion. Typical prices are on our <a href="{R}repair-prices/">repair price guide</a>.</p>
<h2>uPVC door repairs near you</h2>
<p>We cover all of London, with most of our door repairs in East London and nearby Essex: <a href="{R}double-glazing-repairs-ilford/">Ilford</a>, <a href="{R}double-glazing-repairs-romford/">Romford</a>, <a href="{R}window-repairs-dagenham/">Dagenham</a>, <a href="{R}double-glazing-barking-dagenham/">Barking</a>, <a href="{R}double-glazing-walthamstow/">Walthamstow</a>, <a href="{R}double-glazing-hornchurch/">Hornchurch</a>, <a href="{R}window-repairs-loughton/">Loughton</a> and <a href="{R}window-repairs-chigwell/">Chigwell</a>. For patio and French doors see <a href="{R}services/patio-door-repair/">patio and French door repair</a>.</p>
""",
    "faqs": [
      ("Why has my uPVC door dropped?", "The glass or panel in the door holds it square. Over the years the packers under it settle or slip, and the hinges wear, so the lock side sinks a few millimetres. Re-packing the door and adjusting the hinges lifts it back."),
      ("My uPVC door will not lock. Is it the lock or the door?", "Often both. A dropped door stops the locking points lining up, and forcing the handle then damages the gearbox. We realign the door first and replace the mechanism only if it has failed."),
      ("How much does a uPVC door repair cost?", "It depends on what has failed. Typical fitted prices are on our <a href=\"{R}repair-prices/\">repair price guide</a>. Quotes are free and there is no call-out charge."),
      ("Can a uPVC door be adjusted without new parts?", "Yes, very often. If nothing is broken, realigning the door and adjusting the hinges and keeps is all it needs."),
      ("Do you repair composite doors?", "No. We repair uPVC doors only. If you want to replace a composite door, we can supply and fit a new uPVC or composite door."),
      ("How quickly can you repair my door?", "We are open 7 days a week, 7am to 10pm. Adjustments, handles and cylinders are normally done in one visit. If a part has to be ordered, we confirm the return date with you."),
    ],
  },
  {
    "slug": "emergency-glass-replacement", "group": "Glass & repairs", "name": "Broken Glass Replacement & Emergency Board-Up", "h1": "Emergency Glazier: Broken Glass Replacement & Board-Up", "short": "Emergency glass replacement", "tag": "Boarded up today, measured today, fitted next day",
    "icon": "glass", "img": "emergency-board-up-door", "alt": "Sliding door with broken glass made safe and secure with a timber emergency board-up", "emergency": True,
    "video": {"src": "videos/broken-door-glass-replaced-v2.mp4", "poster": "broken-door-glass-video-poster", "duration": "PT34S", "title": "Broken back door glass replaced", "caption": "One of our jobs from start to finish: the broken back door glass, the new sealed unit being fitted (sped up), and the finished door."},
    "title": "Emergency Glazier London | Broken Glass & Same-Day Board-Up | Sam Double Glazing",
    "desc": "Emergency glazier for broken window and door glass in London. Same-day board-up, measured same day, glass fitted next day. Open 7 days 7am–10pm: 07399 331633.",
    "intro": "Broken window or door glass after a break-in, an accident or storm damage? Call our emergency glaziers or WhatsApp a photo. We can board it up the same day so your home is safe and secure, measure the glass the same day, and fit the new sealed unit the next day in most cases.",
    "extra": """
<h2>Emergency glazier hours</h2>
<p>Our glaziers answer the phone and attend from 7am to 10pm, seven days a week. We are not a 24-hour service. If glass breaks overnight, WhatsApp a photo and your postcode: late messages are answered by 8am.</p>
<p>In Ilford? See <a href="{R}broken-glass-replacement-ilford/">broken glass replacement in Ilford</a>. In East London? See our local page: <a href="{R}emergency-glazier-east-london/">emergency glazier in East London</a>, covering Ilford, Romford, Barking, Dagenham and Walthamstow.</p>
""",
    "offer": ["Broken double glazed units in windows and doors", "Cracked glass in <a href=\"{R}services/door-glass-replacement/\">front, back, French, patio and bifold doors</a>", "Toughened and laminated safety glass", "Obscure (frosted) glass for bathrooms and front doors", "Conservatory glass", "Broken glass cleared away safely"],
    "benefits": ["No call-out charge and a free quote", "Open 7 days a week, 7am – 10pm", "Same-day board-up to keep your home secure", "Same-day measuring, next-day fitting for standard units", "Toughened glass usually in 3–4 days, with a faster option on request", "Glass guaranteed for 10 years"],
    "faqs": [
      ("Is there a call-out charge?", "No. There is no call-out charge and the quote is free. You only pay for the work you agree to."),
      ("How quickly can you replace broken glass?", "We usually measure the same day you call and fit a standard double glazed unit the next day. Toughened safety glass takes about 3–4 days to make, and a next-day option is available for an extra charge."),
      ("Do I need toughened glass?", "Building rules require safety glass in some places, such as glass in and next to doors and low-level glass near the floor. We'll tell you which type your window or door needs when we measure."),
      ("Can I claim on my insurance?", "Many home insurance policies cover accidental glass breakage. We can give you a written quote and invoice to send to your insurer."),
      ("Can you board up a broken window today?", "Yes. If the glass can't be replaced straight away, we board the opening up the same day so your home is safe and secure until the new glass is fitted."),
      ("Are you a 24-hour emergency glazier?", "No. We are open 7 days a week from 7am to 10pm. WhatsApp messages sent overnight are answered by 8am."),
    ],
  },
  {
    "slug": "front-doors", "group": "Doors", "name": "uPVC & Composite Front Doors", "short": "Front doors", "tag": "Secure, warm entrance doors made to measure", "menu": False,
    "icon": "door", "img": "front-door-before-after-full", "alt": "Before and after: old blue timber front door replaced with a new white uPVC front door",
    "title": "uPVC & Composite Front Doors London | Supplied & Fitted | Sam Double Glazing Ltd",
    "desc": "Made-to-measure uPVC and composite front and back doors supplied and fitted across London, with multi-point locking. Free quotes: 07399 331633.",
    "intro": "A new front door makes a home warmer, quieter and harder to break into. We measure, supply and fit made-to-measure uPVC and composite front and back doors across London, and take the old door and frame away.",
    "offer": ["<a href=\"{R}door-styles/\">Browse our door panel styles</a> — over 50 designs with model codes", "<a href=\"{R}composite-door-styles/\">Browse our composite door styles and colours</a> — solid, timber-look front doors", "uPVC front and back doors", "Side panels and top lights made to match", "Multi-point locking with an anti-snap cylinder option", "Clear, obscure or decorative glass", "Letterboxes, knockers, spy holes and door chains", "Old door and frame removed and taken away"],
    "benefits": ["Fewer draughts and a warmer hallway", "Multi-point locking on every door", "Made to measure, so it fits older openings properly", "10-Year Frame Guarantee: Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years"],
    "faqs": [
      ("What is the difference between a uPVC and a composite door?", "A uPVC door is lighter and usually costs less. A composite door is thicker and heavier, with a solid core and a timber-look skin, so it feels more like a traditional wooden door. Both are fitted with multi-point locking. We'll show you both and you choose."),
      ("My door only needs a new lock or a new panel. Do I need a whole new door?", "Often not. If the frame is sound we can repair the <a href=\"{R}services/door-lock-repair/\">lock or mechanism</a> or <a href=\"{R}services/door-panel-replacement/\">replace the door panel</a> instead, which costs much less."),
      ("How long does it take to fit a front door?", "Most front doors are fitted in a few hours on one visit. The door is made to measure first, and we confirm the lead time with your quote."),
    ],
  },
  {
    "slug": "patio-door-repair", "group": "Glass & repairs", "name": "Patio & French Door Repair", "short": "Patio door repair", "tag": "Patio, French and bifold door glass, and French doors that won't lock", "menu": False, "repair": True,
    "icon": "wrench", "img": "work-rosewood-french-doors", "alt": "Rosewood-effect uPVC French doors fitted in a brick wall",
    "title": "Patio & French Door Repair London | Glass, Locks & Hinges",
    "desc": "Broken or misted patio, French and bifold door glass replaced across London. French doors realigned, locks and hinges fixed. Free quotes: 07399 331633.",
    "intro": "Broken or misted glass in a patio, French or bifold door? French doors that have dropped or will not lock? In most cases we can repair the doors you have, without the cost of new ones.",
    "offer": ["<a href=\"{R}services/door-glass-replacement/\">Misted or broken glass</a> in patio, French and bifold doors replaced with toughened units", "Dropped French doors realigned so they close and lock", "French door locks, handles and cylinders replaced", "French door hinges adjusted or replaced", "Worn seals on French doors replaced to cut draughts"],
    "benefits": ["Far cheaper than new doors", "Locks properly, so the back of the house is secure", "New glass guaranteed for 10 years, other parts for 5 years", "Send a photo for a quick price"],
    "faqs": [
      ("Can you replace just the glass in a patio or bifold door?", "Yes. If the door is sound, we take out the old glass and fit a new toughened unit made to the same size. Sliding door glass is £250 to £450 fitted and bifold door glass is £250 to £350 a panel, as a guide."),
      ("My French doors will not lock. Can you fix them?", "In most cases, yes. We realign the doors first so the locking points meet the frame again, then replace the lock mechanism only if it has failed."),
      ("What should I send for a quote?", "A photo of the whole door, a close-up of the problem and your postcode. For glass, add the rough width and height if you can."),
    ],
  },
  {
    "slug": "window-handle-lock-repair", "group": "Glass & repairs", "name": "Window Handle & Lock Repair", "h1": "Window Handle & Lock Replacement and Repair", "short": "Window handle & lock repair", "tag": "Broken handles, lost keys and windows stuck shut", "menu": False, "repair": True,
    "icon": "key", "img": "ba-misted-glass-3-after", "alt": "White uPVC window with opening sashes and handles",
    "video": {"voice": True, "src": "videos/window-handle-spinning-repair-3d.mp4", "poster": "window-handle-spinning-3d-poster", "duration": "PT60S", "date": "2026-12-26T21:05:00+00:00", "title": "Window handle spinning? How we find the fault and fix it", "caption": "A 3D animation of the repair: how we test whether the handle or the gearbox behind it has failed, and how each one is replaced without changing the window.",
              "transcript": ["Your window handle just spins, and nothing locks. You may not need a new window.", "There are two common causes. The handle, or the gearbox hidden behind it. And there\u2019s an easy way to tell.", "I open the window, lift off both screw covers, take out two screws, and the handle comes away. This square bar is the spindle. It turns the gearbox, and the gearbox slides the locks. So I put a new spindle in, and turn it.", "If the locks move, the handle or spindle is likely faulty. A new one goes on, two screws, done.", "But if they stay still, the gearbox may have failed. So I undo the screws along the edge, and the whole strip comes out. A new one goes in, matched to the old one, and screwed back tight. The handle goes back on. And I test it, while the window\u2019s still open.", "Now I shut it. Handle round. The locks slide across, and grab the frame. Locked.", "I\u2019m Sam, from Sam Double Glazing. A new handle starts from sixty pounds, fitted. Send me a photo of yours on WhatsApp."]},
    "title": "Window Handle & Lock Replacement London | Repairs",
    "desc": "Broken, loose or jammed window handles and locking mechanisms repaired and replaced across London. Windows stuck shut or open, lost keys. Free quotes: 07399 331633.",
    "intro": "If a window handle spins, snaps off, will not turn or leaves the window stuck shut, the handle or the locking mechanism inside the window has failed. We replace the handle, the mechanism or both, and leave the window opening, closing and locking as it should.",
    "extra": """
<h2>How much does a window handle or lock replacement cost?</h2>
<p><strong>A new window handle starts at £60 and a new locking mechanism starts at £150, both fitted.</strong> The price depends on the handle or mechanism your window needs. Quotes are free and there is no call-out charge. See the full <a href="{R}repair-prices/">repair price guide</a>.</p>
<h2>Window restrictors</h2>
<p>A restrictor stops a window opening more than a small gap, so a child cannot climb or fall out. We <a href="{R}window-restrictor-fitting/">fit child-safe restrictors</a> to upper-floor windows. Send a photo of the open window and tell us how many you need. Running a care home? See <a href="{R}care-home-window-repairs/">window restrictor repairs for care homes</a>.</p>
<h2>More window faults</h2>
<p>Handle fine but the window drops, sticks or leaves a gap? See <a href="{R}services/upvc-window-repairs/">uPVC window repairs</a>.</p>
""",
    "offer": ["Broken, loose and spinning handles replaced", "Locking mechanisms (espagnolette and shootbolt gear) replaced", "Windows stuck shut or stuck open released and repaired", "New locking handles where the keys are lost", "Child-safe restrictors fitted on upper-floor windows", "Hinges checked and adjusted at the same visit"],
    "benefits": ["Usually done in one visit", "Window locks again, which insurers expect on the ground floor", "No new window needed in most cases", "Send a photo of the handle for a quick price"],
    "faqs": [
      ("My handle turns but the window will not open. What is wrong?", "The locking mechanism inside the window has usually broken, so the handle is no longer connected to the locks. We release the window without damaging the frame and fit a new mechanism. See <a href=\"{R}blog/window-handle-spinning/\">why a window handle spins</a>."),
      ("I have lost the window keys. Can you help?", "Yes. The simplest fix is to fit new locking handles, which come with new keys. It is quick and inexpensive."),
      ("Can you match my existing handles?", "Usually. Send a photo of the handle and tell us the colour. White, chrome, black and gold are the common finishes."),
    ],
  },
  {
    "slug": "draughty-window-seal-replacement", "group": "Glass & repairs", "name": "Draughty Window & Door Seal Replacement", "short": "Draughty windows & seals", "tag": "Worn rubber seals and gaps fixed", "menu": False, "repair": True,
    "icon": "leaf", "img": "illus-worn-window-seal", "alt": "Illustration: a worn, cracked rubber seal coming loose from a white uPVC window",
    "title": "Draughty Windows & Door Seal Replacement London | Sam Double Glazing Ltd",
    "desc": "Draughty uPVC and aluminium windows and doors fixed across London: worn rubber seals replaced, hinges and locks adjusted so they close tight. Free quotes: 07399 331633.",
    "intro": "Feeling a draught or hearing wind whistle through a closed window or door? The rubber seals have usually flattened or shrunk with age, or the window no longer pulls tight against the frame. We replace the seals and adjust the hinges and locks so it closes firmly again.",
    "offer": ["Flattened, shrunk or missing rubber seals replaced", "Hinges and locking points adjusted so the window pulls in tight", "Dropped doors realigned to close the gap", "Brush seals replaced on sliding doors", "Failed sealant around the frame renewed (see <a href=\"{R}leaking-window-door-repair/\">leaking windows and doors</a> if rain is getting in)", "Letterboxes checked, and <a href=\"{R}trickle-vent-fitting/\">trickle vents fitted</a> if the room needs more air"],
    "benefits": ["A warmer, quieter room without new windows", "Lower heat loss in winter", "Helps stop condensation and damp around the frame", "Usually done in one visit"],
    "faqs": [
      ("Do draughty windows mean I need new windows?", "Not usually. If the frames are sound, new seals and an adjustment cure most draughts for a fraction of the price of new windows. If a frame is warped or damaged we will tell you honestly."),
      ("Is a draught the same as misted glass?", "No. A draught comes from the seals around the opening part of the window. Mist between the two panes means the glass unit itself has failed. See <a href=\"{R}services/misted-glass-replacement/\">misted glass replacement</a>."),
      ("How do I find where the draught is coming from?", "On a windy day, hold the back of your hand near the edges of the closed window. Tell us where you feel it and send a photo, and we can usually say what the cause is."),
    ],
  },
  {
    "slug": "toughened-safety-glass", "group": "Glass & repairs", "name": "Toughened & Safety Glass", "short": "Toughened & safety glass", "tag": "Safety glass for doors, low windows and side panels", "menu": False, "repair": True, "glass": True,
    "icon": "glass", "img": "toughened-glass-before-after", "alt": "Shattered toughened glass in a top-opening window before, and the new clear toughened double glazed unit fitted after",
    "title": "Toughened & Safety Glass London | Double Glazed Units | Sam Double Glazing Ltd",
    "desc": "Toughened and laminated safety glass double glazed units made to measure and fitted across London, for doors, side panels and low-level windows. Free quotes: 07399 331633.",
    "intro": "Glass in doors, next to doors and close to the floor has to be safety glass. We measure, supply and fit toughened and laminated double glazed units into your existing frames, and tell you plainly which type each opening needs.",
    "offer": ["<a href=\"{R}services/door-glass-replacement/\">Door glass</a>: toughened units for doors, French doors and patio doors", "Safety glass for side panels and low-level windows", "Laminated glass where extra security is wanted", "Obscure (frosted) toughened glass for bathrooms and front doors", "Units made with a hole for a <a href=\"{R}services/cat-flap-in-glass/\">cat flap</a>", "Broken safety glass cleared away and the opening made safe"],
    "benefits": ["Meets the safety glazing rules for doors and low-level glass", "Toughened glass is several times stronger than ordinary glass", "If it does break, it crumbles into small pieces rather than sharp shards", "Glass guaranteed for 10 years"],
    "faqs": [
      ("Where is safety glass required?", "In general: glass in doors, glass in side panels next to a door, and glass that comes down close to the floor. We check each opening when we measure and tell you what is needed."),
      ("How long does toughened glass take?", "Toughened glass is made to the exact size and cannot be cut afterwards, so it usually takes about 3–4 days. A faster option is available for an extra charge. If the old glass is broken we can board the opening up the same day."),
      ("How can I tell if my glass is already toughened?", "Toughened glass normally has a small stamp or kitemark etched in one corner. Send us a photo if you are not sure."),
    ],
  },
  {
    "slug": "door-glass-replacement", "group": "Glass & repairs", "name": "Door Glass Replacement", "h1": "Door Glass Replacement: New Glass in Your Existing Door", "short": "Door glass replacement", "tag": "Broken or misted door glass changed, the door stays", "menu": False, "repair": True, "glass": True,
    "icon": "glass", "img": "door-glass-before-after", "alt": "Shattered glass in a white uPVC back door before, and the same door with new clear glass after",
    "video": {"src": "videos/broken-door-glass-replaced-v2.mp4", "poster": "broken-door-glass-video-poster", "duration": "PT34S", "title": "Broken back door glass replaced", "caption": "One of our jobs from start to finish: the broken back door glass, the new sealed unit being fitted (sped up), and the finished door."},
    "title": "Door Glass Replacement London | Back, Front, French & Patio Doors",
    "desc": "Broken or misted glass in a back, front, French, patio or bi-fold door? We replace the glass and keep the door. Guide prices, 10-year guarantee. 07399 331633.",
    "intro": "Cracked, smashed or misted glass in a door does not mean you need a new door. If the door itself is sound, we take out the old glass and fit a new toughened double glazed unit made to the same size.",
    "extra": """
<h2>How much does it cost to replace the glass in a door?</h2>
<p><strong>As a guide, a standard toughened unit for a uPVC door costs £250 to £350, supplied and fitted.</strong> The price depends on the size, the type of glass and access.</p>
<div style="overflow-x:auto"><table style="width:100%;min-width:480px;border-collapse:collapse" aria-label="Guide prices for door glass replacement">
<thead><tr style="border-bottom:2px solid currentColor"><th style="text-align:left;padding:.6rem">Door</th><th style="text-align:left;padding:.6rem">Guide price, supplied and fitted</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #d5dbe3"><td style="padding:.6rem">uPVC door, standard size, toughened</td><td style="padding:.6rem">£250 to £350</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><td style="padding:.6rem">Bi-fold door, per panel</td><td style="padding:.6rem">£250 to £350</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><td style="padding:.6rem">Sliding patio door</td><td style="padding:.6rem">£250 to £450</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><td style="padding:.6rem">Leaded, Georgian bar or patterned glass</td><td style="padding:.6rem">Quoted from a photo</td></tr>
</tbody></table></div>
<p style="margin-top:1rem">See all <a href="{R}repair-prices/">repair prices</a>. The quote is free and there is no call-out charge.</p>
<h2>Does door glass have to be toughened?</h2>
<p>In most doors, yes. The <a href="https://www.planningportal.co.uk/permission/common-projects/doors-and-windows/building-regulations" rel="noopener">Planning Portal</a> lists glass in a door up to 1500mm from the floor as a critical area for safety glazing. The same goes for a side panel within 300mm of the door. We fit <a href="{R}services/toughened-safety-glass/">toughened or laminated safety glass</a> in these places.</p>
<h2>How long does it take?</h2>
<p>We usually measure the same day if the glass is broken, and board the door up if the house is not secure. Toughened glass cannot be cut to size afterwards, so it is made to measure and takes about 3 to 4 days. A next-day option costs 20% extra. If the glass has just been smashed, see <a href="{R}services/emergency-glass-replacement/">emergency glass replacement</a>.</p>
<h2>What to send for a price</h2>
<ul>
<li>A photo of the whole door, and one of the damaged glass</li>
<li>The rough width and height of the glass you can see</li>
<li>Whether the glass is clear, frosted, patterned or leaded</li>
<li>Your postcode</li>
</ul>
""",
    "offer": ["Back door and front door glass in uPVC and aluminium doors", "French door and side panel glass", "Sliding patio door glass", "Bi-fold door panels", "Clear, frosted and patterned glass", "Glass made with a hole for a <a href=\"{R}services/cat-flap-in-glass/\">cat flap</a>"],
    "benefits": ["The door, lock and handle stay as they are", "Toughened safety glass where the rules ask for it", "Old glass cleared up and taken away", "Glass guaranteed for 10 years"],
    "faqs": [
      ("Can you replace the glass in a door without replacing the door?", "Yes, if the door is sound. The glass sits behind clip-in beads. We take those out, change the glass unit and put the beads back."),
      ("Can misted door glass be replaced?", "Yes. Mist between the two panes means the seal has failed. We fit a new sealed unit into the same door."),
      ("Do you replace glass in composite doors?", "We do not repair composite doors. Send a photo if you are not sure which type you have and we will tell you."),
      ("Can you replace glass in a wooden door?", "Send us a photo first. Many wooden doors have single glazing and are glazed differently, so we will tell you honestly whether it is a job for us."),
      ("Do I have to be at home?", "Someone needs to let us in to measure and fit. For the first estimate, photos are enough."),
    ],
  },
  {
    "slug": "cat-flap-in-glass", "group": "Glass & repairs", "name": "Cat Flap in Glass Doors & Windows", "h1": "Cat Flap Fitter London: Cat Flaps in Glass Doors & Windows", "short": "Cat flap in glass", "tag": "A new glass unit made with the hole in it", "menu": False, "repair": True, "glass": True,
    "icon": "glass", "img": "card-back-door", "alt": "White uPVC back door with a glazed upper panel",
    "title": "Cat Flap Fitter London | Cat Flaps in Glass Doors & Windows",
    "desc": "Cat flap fitter for glass doors, patio doors and double glazed windows across London. New toughened unit made with the hole, fitted in 3–4 days. 07399 331633.",
    "extra": """
<h2>How a cat flap is fitted in double glazing</h2>
<p>We are glaziers, so the cat flap goes in the right way. First we measure the glass unit in your door or window and agree where the flap will sit. A new toughened double glazed unit is then made with the hole already cut and sealed, which takes about 3 to 4 days. On the day, the old unit comes out, the new one goes in with the flap fixed in place, and the old glass is taken away. Fitting takes around an hour.</p>
<h2>Choosing the flap</h2>
<p>Tell us the make and model before the glass is ordered. Every flap needs its own size of hole, and some need a separate glass-mounting adaptor. Microchip flaps, which open only for your own cat, are a popular choice. The hole cannot be changed once the glass is made, so pick a model you are happy to keep.</p>
<h2>Cat flap in glass door cost</h2>
<p>The cost is mainly the new toughened unit, so it depends on the size of the glass. Send a photo of the door, the rough glass size and your postcode and we will give you a fixed price before anything is ordered. Quotes are free and there is no call-out charge.</p>
<p>In Ilford or East London? See our local page: <a href="{R}cat-flap-fitter-east-london/">cat flap fitter in Ilford and East London</a>.</p>
""",
    "intro": "You cannot cut a hole in a double glazed unit that is already in the door. To fit a cat flap in glass, we measure the existing unit, have a new toughened unit made with the hole in the right place, and fit it into your door or window with the flap.",
    "offer": ["Cat flaps in glazed uPVC and aluminium back doors", "Cat flaps in French doors, patio doors and low windows", "New toughened double glazed unit made with the hole", "Fitted with the cat flap you choose, including microchip flaps", "Or a cat flap in a solid <a href=\"{R}services/door-panel-replacement/\">uPVC door panel</a>", "Old unit taken away"],
    "benefits": ["No need for a new door", "Toughened safety glass, as required in doors", "The frame and locks are left untouched", "Glass guaranteed for 10 years"],
    "faqs": [
      ("Can you cut a hole in my existing glass?", "No. Double glazed units are sealed, and toughened glass cannot be cut at all once it is made. A new unit is made to size with the hole already in it."),
      ("How long does it take?", "We measure first, then the toughened unit usually takes about 3–4 days to make. Fitting takes around an hour."),
      ("Do I buy the cat flap or do you?", "Either. Tell us which flap you want before we order the glass, because each make needs a different size of hole."),
      ("Does a cat flap in a glass door affect home insurance?", "Policies differ, so check with your insurer, as some ask to be told about changes to an outside door. We replace only the glass unit, in toughened safety glass, and leave the door's frame and locks as they were."),
      ("Can a cat flap go in a patio door or a window?", "Yes. It can go in a sliding patio door, a French door or a low window, as long as the flap clears the frame and, on a sliding door, the fixed panel behind it."),
    ],
  },
  {
    "slug": "door-panel-replacement", "group": "Glass & repairs", "name": "uPVC Door Panel Replacement", "short": "Door panel replacement", "tag": "A new panel in your existing door", "menu": False, "repair": True,
    "icon": "door", "img": "front-door-before-after-full", "alt": "Old blue front door before, and the new white uPVC panel door we fitted after", "panel_styles": True,
    "title": "uPVC Door Panel Replacement London | New Door Panels Fitted | Sam Double Glazing Ltd",
    "desc": "Cracked, faded, damaged or dated uPVC door panels replaced across London. A new panel fitted into your existing door and frame. Free quotes: 07399 331633.",
    "intro": "If the frame and locks on your uPVC door are still good, there is no need to replace the whole door. We take out the cracked, faded or kicked-in panel and fit a new one into the same door, which changes the look of the door for much less than a new one.",
    "offer": ["<a href=\"#panel-styles\">Choose from our door panel designs</a>: over 50 styles with model codes, further down this page", "Damaged, cracked or faded door panels replaced", "Plain, moulded and part-glazed panel designs", "Panels with a cat flap", "Break-in damage made secure and repaired", "Glazed sections replaced with toughened glass", "Lock and hinges checked at the same visit"],
    "benefits": ["Much cheaper than a new door", "The door looks new from the street", "Frame, hinges and locks stay as they are", "Send a photo and the panel size for a quick price"],
    "faqs": [
      ("Can any uPVC door have its panel replaced?", "Most can. The panel is held in by beads, the same way glass is. We measure the panel size and thickness and order a new one to fit."),
      ("My door was kicked in. Can it be repaired?", "Usually. If only the panel is damaged we can make the door secure and fit a new panel. If the frame or lock was also damaged we will check those too. See <a href=\"{R}services/door-lock-repair/\">door lock repair</a>."),
      ("Can I change the style or have glass in the new panel?", "Yes. You can change from a plain panel to a moulded or part-glazed design. Send a photo of the door and tell us what you would like."),
    ],
  },
]

REGIONS = [
  {"slug": "north-london", "name": "North London",
   "places": ["Islington", "Camden", "Haringey", "Barnet", "Enfield", "Highgate", "Finchley", "Tottenham", "Wood Green", "Hampstead"],
   "postcodes": ["N1","N2","N3","N4","N5","N6","N7","N8","N9","N10","N11","N12","N13","N14","N15","N16","N17","N18","N19","N20","N21","N22","NW1","NW2","NW3","NW4","NW5","NW6","NW7","NW8","NW9","NW10","NW11","EN1","EN2","EN3","EN4"],
   "intro": "From Victorian terraces in Islington and Haringey to family homes in Barnet and Enfield, we fit and repair windows and doors right across North London."},
  {"slug": "east-london", "name": "East London",
   "places": ["Ilford", "Barking", "Dagenham", "Romford", "Stratford", "Walthamstow", "Leyton", "East Ham", "Hackney", "Bow", "Woodford", "Chadwell Heath", "Whitechapel", "Chigwell", "Redbridge", "Gants Hill", "Barkingside", "Seven Kings", "Goodmayes", "Newbury Park", "Wanstead", "Woodford Green", "Leytonstone", "Forest Gate", "Manor Park", "Beckton", "Chingford", "Hornchurch", "Upminster", "Rainham", "Harold Wood", "Gidea Park", "Collier Row"],
   "postcodes": ["E1","E2","E3","E4","E5","E6","E7","E8","E9","E10","E11","E12","E13","E14","E15","E16","E17","E18","E20","IG1","IG2","IG3","IG4","IG5","IG6","IG7","IG8","IG11","RM1","RM2","RM3","RM5","RM6","RM7","RM8","RM9","RM10","RM11","RM12","RM13","RM14"],
   "intro": "Our base is in Ilford, so East London is home. We cover every E, IG and RM postcode — from Stratford and Hackney to Barking, Dagenham and Romford."},
  {"slug": "south-london", "name": "South London",
   "places": ["Croydon", "Lewisham", "Greenwich", "Bromley", "Brixton", "Peckham", "Clapham", "Streatham", "Wimbledon", "Sutton", "Bexleyheath", "Woolwich", "Mitcham", "Sydenham", "Erith", "Sidcup", "Welling", "Thamesmead", "Abbey Wood"],
   "postcodes": ["SE1","SE2","SE3","SE4","SE5","SE6","SE7","SE8","SE9","SE10","SE11","SE12","SE13","SE14","SE15","SE16","SE17","SE18","SE19","SE20","SE21","SE22","SE23","SE24","SE25","SE26","SE27","SE28","SW2","SW4","SW8","SW9","SW11","SW12","SW15","SW16","SW17","SW18","SW19","SW20","CR0","CR4","CR7","BR1","BR2","BR3","SM1","SM4","DA6","DA7"],
   "intro": "We fit and repair windows and doors across South London — Croydon, Lewisham, Greenwich, Bromley, Wandsworth, Lambeth, Southwark and beyond."},
  {"slug": "west-london", "name": "West London",
   "places": ["Ealing", "Hammersmith", "Fulham", "Chiswick", "Acton", "Shepherd's Bush", "Hounslow", "Harrow", "Wembley", "Richmond", "Kingston", "Uxbridge"],
   "postcodes": ["W2","W3","W4","W5","W6","W7","W8","W9","W10","W11","W12","W13","W14","SW3","SW5","SW6","SW7","SW10","SW13","SW14","TW1","TW2","TW3","TW4","TW5","TW7","TW8","TW9","UB1","UB2","UB3","UB5","UB6","UB8","HA0","HA1","HA2","HA3","HA9","KT1","KT2","KT3"],
   "intro": "From Ealing and Hammersmith to Harrow, Hounslow and Richmond, we supply, fit and repair windows and doors across West London."},
  {"slug": "central-london", "name": "Central London",
   "places": ["City of London", "Westminster", "Soho", "Mayfair", "Marylebone", "Holborn", "Clerkenwell", "Pimlico", "Victoria", "Covent Garden"],
   "postcodes": ["EC1","EC2","EC3","EC4","WC1","WC2","W1","SW1"],
   "intro": "Flats, mansion blocks and period homes in Central London — replacement windows and doors, misted glass replacement and repairs."},
]

GALLERY = [
  ("work-rosewood-french-doors", "Rosewood uPVC French doors", "Doors", "doors", "Rosewood-effect uPVC French doors fitted in a brick wall"),
  ("work-white-french-door", "White uPVC French door with side panel", "Doors", "doors", "White uPVC door with a fixed glazed side panel"),
  ("work-rosewood-window", "Rosewood uPVC window", "Windows", "windows", "Rosewood-effect uPVC casement window with top opener"),
  ("work-white-windows-back-door", "White uPVC windows and back door", "Windows", "windows", "White uPVC windows and a half-glazed back door"),
  ("work-back-door-windows", "New back door and windows", "Doors", "doors", "New white uPVC back door and windows fitted on a rear wall"),
  ("work-roof-lantern", "Roof lantern", "Roofs", "roof", "White roof lantern fitted on a flat roof"),
]
HOME_WORK = [g[0] for g in GALLERY]

HOME_FAQS = [
  ("How much do new windows or doors cost?", "Every job is different: the price depends on the size, style, material and number of windows or doors. Send a photo and rough sizes on WhatsApp and we'll reply with a free estimate within 1 hour, 7am to 10pm. We measure for free and give you the final price in writing before you order. For glass, hinges, handles and locks, see our <a href=\"{R}repair-prices/\">repair price list</a>."),
  ("How long does fitting take?", "We'll confirm the fitting time with your quote. As a general guide, a single window takes a few hours and a typical house is often done in one to two days. Repairs, such as replacing a misted glass unit, are usually finished in one visit."),
  ("What guarantee do you give?", "Our 10-Year Frame Guarantee: Frames – 10 years, Glass – 10 years, Locking mechanisms – 5 years. We're also fully insured."),
  ("Which areas do you cover?", "All of London — North, East, South, West and Central London, including every E, IG and RM postcode. See <a href=\"{R}areas/\">areas we cover</a>."),
  ("My glass is broken — can you help quickly?", "Yes — we're open 7 days a week, 7am to 10pm. Call <a href=\"tel:{TEL}\">{PHONE}</a> and we'll make it safe and arrange the new glass."),
]

POSTS = [
  {
    "slug": "misted-double-glazing-how-to-fix-it", "cat": "Repairs",
    "title": "Misted double glazing: why it happens and how to fix it", "seo_title": "Misted Double Glazing: Why It Happens & How to Fix It",
    "h1": "Misted double glazing: why it happens and how to fix it without a new window",
    "desc": "Condensation between your window panes means the sealed unit has failed. Here's why it happens, why wiping won't help, and how it's fixed without replacing the whole window.",
    "img": "card-misted-glass", "alt": "Misted window before and clear after the glass was replaced", "mins": 4,
    "body": """
<p>If your windows look cloudy or have droplets of water <em>between</em> the two panes of glass, you're not alone — it's one of the most common window problems we see across London. The good news is that it usually doesn't mean you need a new window.</p>

<h2>Inside, outside or in between?</h2>
<p>First, check where the condensation is. Our guide to <a href="{R}blog/condensation-on-windows-inside-outside-between/">condensation on windows</a> covers each one in more detail.</p>
<ul>
<li><strong>On the inside of the glass (room side):</strong> this is normal condensation from cooking, showers, drying clothes and breathing. Better ventilation, such as opening <a href="{R}trickle-vent-fitting/">trickle vents</a> and using extractor fans, usually sorts it out.</li>
<li><strong>On the outside of the glass:</strong> on cool mornings this can actually be a good sign. It means your glazing is keeping the heat inside, so the outer pane stays cold.</li>
<li><strong>Between the panes:</strong> this means the sealed unit has failed. This is the one that needs fixing.</li>
</ul>

<h2>Why the seal fails</h2>
<p>A double glazed window is built around a <strong>sealed glass unit</strong>: two panes of glass with a spacer bar around the edge and a sealed gap between them. The spacer contains a drying agent that keeps the gap free of moisture.</p>
<p>Over the years, sunshine, temperature changes and movement in the frame can weaken the seal. Once it fails, damp air gets in, the drying agent becomes saturated, and moisture condenses on the inside faces of the glass — exactly where you can't wipe it.</p>
<p>Common causes include age, a unit that was badly fitted or not packed properly, blocked drainage in the frame, and damage to the edge of the glass.</p>

<h2>Why it's worth fixing</h2>
<ul>
<li>A failed unit doesn't insulate as well, so the room loses more heat.</li>
<li>Misting gets worse over time, and can leave permanent white staining on the glass.</li>
<li>It makes the window look tired, which matters if you're selling or letting.</li>
</ul>

<h2>The fix: a new sealed unit, not a new window</h2>
<p>In most cases we don't need to touch the frame. We measure the glass, have a new sealed unit made to size, then remove the old unit and fit the new one into your existing frame, with new glazing packers and seals where needed.</p>
<p>It's usually much cheaper than replacing the whole window, and it's normally done in a single visit once the new unit is ready.</p>
<p>If the frame itself is damaged, rotten or badly draughty, we'll tell you honestly and quote for a replacement window instead.</p>

<h2>What about "de-misting" services?</h2>
<p>Some companies drill holes in the glass to dry out the gap. It can improve the look for a while, but it doesn't restore the seal, so we recommend a new sealed unit for a lasting fix.</p>

<h2>Get a price</h2>
<p>Send us a photo of the misted window with a rough size, and we'll give you a free quote. Glass is guaranteed for 10 years.</p>
"""
  },
  {
    "slug": "bifold-vs-sliding-vs-french-doors", "cat": "Doors",
    "title": "Bifold vs sliding vs French doors: which suits your home?", "seo_title": "French vs Sliding vs Bifold Doors: Which to Choose?",
    "h1": "French vs sliding vs bifold doors: which should you choose?",
    "desc": "French, sliding or bifold doors? A side-by-side comparison of opening width, light, space, security and cost, from a London door fitter.",
    "img": "hero-french-doors-clean", "alt": "Anthracite grey French doors with side panels opening onto a garden", "mins": 6,
    "body": """
<p><strong>The short answer:</strong> choose <strong>French doors</strong> for a small opening or a tight budget, <strong>sliding doors</strong> for the most glass and the best view when they are shut, and <strong>bifold doors</strong> if you want to open almost the whole wall to the garden.</p>

<h2>French, sliding and bifold doors compared</h2>
<div style="overflow-x:auto"><table style="width:100%;min-width:560px;border-collapse:collapse" aria-label="French, sliding and bifold doors compared">
<thead><tr style="border-bottom:2px solid currentColor"><th style="text-align:left;padding:.6rem">&nbsp;</th><th style="text-align:left;padding:.6rem">French doors</th><th style="text-align:left;padding:.6rem">Sliding doors</th><th style="text-align:left;padding:.6rem">Bifold doors</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Best for</th><td style="padding:.6rem">Smaller openings, period homes</td><td style="padding:.6rem">Views and light</td><td style="padding:.6rem">Wide openings, entertaining</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">How much opens</th><td style="padding:.6rem">Both doors, but not the side panels</td><td style="padding:.6rem">About half on a two-panel door</td><td style="padding:.6rem">Almost the full width</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">View when closed</th><td style="padding:.6rem">Good, better with side panels</td><td style="padding:.6rem">Best: fewest frames</td><td style="padding:.6rem">More upright frames in view</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Space needed</th><td style="padding:.6rem">Room for the doors to swing</td><td style="padding:.6rem">None</td><td style="padding:.6rem">Room for the folded stack at one side</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Everyday use</th><td style="padding:.6rem">Open one door</td><td style="padding:.6rem">Slide one panel</td><td style="padding:.6rem">Use the traffic door, if the layout has one</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Material we fit</th><td style="padding:.6rem">uPVC or aluminium</td><td style="padding:.6rem">uPVC or aluminium</td><td style="padding:.6rem">Aluminium</td></tr>
<tr><th style="text-align:left;padding:.6rem">Usual cost</th><td style="padding:.6rem">Often the lowest</td><td style="padding:.6rem">Depends on glass size and material</td><td style="padding:.6rem">Usually the highest for the same width</td></tr>
</tbody></table></div>

<h2>Start with the width of your opening</h2>
<p>Width rules out more options than anything else, so measure it first. As a rough guide:</p>
<ul>
<li><strong>Up to about 1.8m:</strong> French doors usually make the best use of the space. Bifold panels would be narrow and mostly frame.</li>
<li><strong>About 1.8m to 3m:</strong> all three can work. French doors with side panels, a two-panel slider or a three-panel bifold are all common here.</li>
<li><strong>Over 3m:</strong> sliding or bifold doors. Choose by whether you care more about the view when shut or the gap when open.</li>
</ul>
<p>You can try sizes, colours and layouts for yourself with our <a href="{R}design-your-window/">3D door and window designer</a>.</p>

<h2>French doors</h2>
<p><a href="{R}services/french-doors/">French doors</a> are a pair of doors that open from the middle, usually outwards. They suit smaller openings and older houses, and they are often the most affordable of the three. The doors need clear space to swing, so check for steps, planters and garden furniture. Side panels let in more light and make a small opening feel wider.</p>

<h2>Sliding doors</h2>
<p><a href="{R}services/patio-doors/">Sliding patio doors</a> have large panes that glide past each other. With fewer uprights they give the clearest view of the garden all year, and they take up no floor space inside or out. The trade-off is that part of the opening always stays covered by glass. <a href="{R}services/aluminium-sliding-doors/">Aluminium sliding doors</a> can carry bigger panes in slimmer frames than uPVC.</p>

<h2>Bifold doors</h2>
<p><a href="{R}services/bifold-doors/">Bifold doors</a> fold back on themselves like a concertina, so almost the whole width opens. They come into their own in summer and in kitchen extensions. When they are shut, every panel has its own frame, so the view is more broken up. An odd number of panels usually gives you a traffic door, a single panel you can use every day without folding the rest.</p>

<h2>Which lets in the most light?</h2>
<p>For the same opening, sliding doors normally have the most glass because there are fewer frames. Bifolds have the least when closed. For most of a British year the doors are shut, so it is worth thinking about how the room looks in January as well as July.</p>

<h2>Security and safety glass</h2>
<p>All three can be fitted with multi-point locking. Glass in doors has to be safety glass, so we use toughened or laminated units. We explain the locking on every door we quote for.</p>

<h2>Do you need permission?</h2>
<p>Swapping existing doors for new ones of a similar size does not normally need planning permission, but conservation areas, flats and listed buildings can be different, so check with your council. Replacement doors that are mostly glass do need to meet building regulations, and we can provide <a href="{R}blog/do-i-need-a-fensa-certificate/">FENSA certification</a> through our registered partner. Making an opening wider is structural work and needs building control.</p>

<h2>Still not sure?</h2>
<p>Send us a photo of the opening with a rough width and height, and tell us how you use the room. We will recommend one and give you a free quote.</p>
"""
  },
]

# ---------------------------------------------------------------- town pages (local search and AI answers)
# Each town gets its own page at /double-glazing-<slug>/ with content written for that town.
TOWNS = [
  {"slug": "romford", "name": "Romford", "region": "east-london",
   "places": ["Romford town centre", "Gidea Park", "Collier Row", "Harold Wood", "Harold Hill", "Hornchurch", "Upminster", "Elm Park", "Rush Green", "Chadwell Heath"],
   "postcodes": ["RM1", "RM2", "RM3", "RM5", "RM7", "RM11", "RM12", "RM14"],
   "lead": "Looking for double glazing in Romford? We supply and fit uPVC and aluminium windows and doors, replace misted glass and carry out repairs across Romford, Collier Row, Gidea Park and Harold Wood from our base in Ilford. For high-level glass replacement in Romford, send a photo taken from a safe spot at ground level so we can assess access before quoting.",
   "homes": "Most homes around Romford, Collier Row and Harold Wood are 1930s semis and post-war houses, many still on their first or second set of double glazing. Older glazing like this often has misted units, dropped doors and worn hinges, which we can usually repair without replacing the whole window. Gidea Park also has older Edwardian and garden-suburb homes in a conservation area, where we can advise on styles that suit the house."},
  {"slug": "barking-dagenham", "name": "Barking & Dagenham", "region": "east-london",
   "places": ["Barking", "Dagenham", "Becontree", "Chadwell Heath", "Barking Riverside", "Upney", "Marks Gate", "Castle Point"],
   "postcodes": ["IG11", "RM6", "RM8", "RM9", "RM10"],
   "lead": "Barking and Dagenham sits right next to Ilford, so we are close by for window and door repairs, glass replacement and new installations.",
   "homes": "Large parts of the borough, especially around Becontree, are 1920s and 1930s houses where windows have been replaced over the years, often at different times and in different styles. Many are now rented, so we work with landlords and letting agents as well as homeowners. Newer flats in Barking town centre and Barking Riverside often need hinge, handle and lock repairs rather than new windows."},
  {"slug": "walthamstow", "name": "Walthamstow", "region": "east-london",
   "places": ["Walthamstow", "Walthamstow Village", "Higham Hill", "Blackhorse Road", "Leyton", "Leytonstone", "Chingford", "Highams Park"],
   "postcodes": ["E17", "E10", "E11", "E4"],
   "lead": "Looking for double glazing in Walthamstow E17? Sam Double Glazing Ltd supplies and fits uPVC and aluminium windows, French doors, patio doors and aluminium sliding doors, and repairs existing glazing across Waltham Forest from our Ilford base. Send your postcode, photographs and approximate sizes for a free quote.",
   "homes": "Walthamstow is mostly Victorian and Edwardian terraces, many of them flats or rented homes. Typical jobs here are misted double glazing, draughty windows and back doors that have dropped and no longer lock. Walthamstow Village is a conservation area, so if you live there it is worth checking with the council before changing the style of front windows."},
  {"slug": "woodford-wanstead", "name": "Woodford & Wanstead", "region": "east-london",
   "places": ["Woodford", "Woodford Green", "South Woodford", "Woodford Bridge", "Wanstead", "Snaresbrook", "Aldersbrook"],
   "postcodes": ["E18", "E11", "IG8"],
   "lead": "Woodford and Wanstead are only minutes from our Ilford base, so we are close by for new windows and doors, glass replacement and repairs.",
   "homes": "Homes here range from large Edwardian and 1930s houses to modern flats. Bigger homes often want aluminium bifold or sliding doors to the garden and slim aluminium windows, while older double glazing in the area often just needs new sealed glass units or hinge repairs. Parts of Wanstead and Woodford are conservation areas, so we can advise on window styles that suit the street.",
   "title": "Double Glazing Wanstead & Woodford | Windows & Doors",
   "extra": """
<h2>Double glazing in Wanstead</h2>
<p>We cover the whole of Wanstead, from the High Street and Snaresbrook to the Aldersbrook estate, along with South Woodford and Woodford Green. Many of the houses are Edwardian or from between the wars, with bay windows at the front and wide garden openings at the back. Bay windows need each section measured separately, so we always survey before anything is made.</p>
<p>If your house is in a conservation area, check with Redbridge Council before you change the style, colour or material of the front windows. Replacing only the glass, or repairing the hinges and locks, keeps the look of the window as it is.</p>
<h2>Repairs in Wanstead and Woodford</h2>
<ul class="ticks">
 <li><a href="{R}services/misted-glass-replacement/">Misted double glazing</a>: a new sealed unit in your existing frame, guaranteed for 10 years.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinges</a> that have dropped or will not pull the window in tight.</li>
 <li><a href="{R}services/upvc-door-repairs/">uPVC doors</a> that catch on the sill or have to be lifted to lock.</li>
 <li><a href="{R}services/emergency-glass-replacement/">Broken glass</a>: measured the same day, with standard units normally fitted the next day.</li>
</ul>
<h2>New garden doors and extensions</h2>
<p>Planning a rear extension? We supply and fit <a href="{R}services/bifold-doors/">bifold</a>, <a href="{R}services/aluminium-sliding-doors/">sliding</a> and <a href="{R}services/french-doors/">French doors</a>, and work from your builder's opening sizes. Our guide to <a href="{R}blog/bifold-vs-sliding-vs-french-doors/">French, sliding and bifold doors</a> compares them side by side.</p>
""",
   "extra_faqs": [("Can I change the windows in a Wanstead conservation area?", "Often, but the style may matter. Check with Redbridge Council before changing the design, colour or material of front windows. Repairs and like-for-like glass replacement keep the existing look."),
                  ("How quickly can you visit Wanstead or Woodford?", "We are based nearby in Ilford and open 7 days, 7am to 10pm. We can usually visit the next day, and broken glass is measured the same day.")]},
  {"slug": "hornchurch", "name": "Hornchurch", "region": "east-london",
   "places": ["Hornchurch", "Emerson Park", "Elm Park", "Ardleigh Green", "South Hornchurch"],
   "postcodes": ["RM11", "RM12", "RM13"],
   "lead": "Sam Double Glazing Ltd supplies and fits double glazed windows and doors in Hornchurch, including uPVC replacements, composite entrance doors and garden doors. Our Ilford-based team also repairs existing windows and replaces misted sealed units.",
   "homes": "For a kitchen extension or garden-facing room in Hornchurch, we can advise on French, sliding and bi-fold door layouts, glazing and threshold options. For existing windows, we check whether the frame is sound before recommending glass replacement or a complete new window. Send photos and rough opening sizes for an initial quotation."},
  {"slug": "upminster", "name": "Upminster", "region": "east-london",
   "places": ["Upminster", "Cranham", "Upminster Bridge", "North Ockendon"],
   "postcodes": ["RM14", "RM12"],
   "lead": "Looking for double glazing in Upminster? We supply and install made-to-measure uPVC and aluminium windows and doors, and offer repairs to existing double glazing, from our base in Ilford.",
   "homes": "For home renovations in Upminster and Cranham, we can discuss window opening styles, frame colours, secure locking and larger glazed doors for extensions. If a window is cloudy between the panes or a door is difficult to close, we assess whether replacing the sealed glass unit or repairing the hardware is a practical alternative to a full replacement. Contact us with your postcode to arrange a quote."},
  {"slug": "lewisham", "name": "Lewisham", "region": "south-london",
   "places": ["Lewisham", "Hither Green", "Catford", "Ladywell", "Brockley", "Forest Hill", "Sydenham"],
   "postcodes": ["SE13", "SE6", "SE4", "SE23", "SE26"],
   "lead": "Looking for aluminium sliding doors in Lewisham? Sam Double Glazing Ltd supplies and fits slim-frame aluminium sliding patio doors, uPVC windows, French doors and other double glazing across Lewisham and South London. Send us your drawings, approximate opening dimensions and postcode for a free initial quote.",
   "homes": "For a rear extension or kitchen renovation, aluminium sliding doors can maximise the glazed area without requiring swing space. We discuss panel configurations, frame colours, glazing, locking and threshold details with you or your builder before manufacture. For existing windows and doors in Lewisham, we also assess misted sealed units, worn hinges and faulty locks to see whether repairs are suitable instead of full replacement. We serve Lewisham from our Ilford base, not from a separate local showroom."},
  {"slug": "stratford-newham", "name": "Stratford & Newham", "region": "east-london",
   "places": ["Stratford", "Forest Gate", "Manor Park", "East Ham", "West Ham", "Plaistow", "Canning Town", "Upton Park", "Beckton"],
   "postcodes": ["E15", "E7", "E12", "E6", "E13", "E16", "E20"],
   "lead": "Need misted glass replaced or a window or door repaired in Stratford or anywhere in Newham? We are a short drive away in Ilford, so we can measure quickly, replace failed glass units in your existing frames and fix hinges, handles and locks. Send a photo and your postcode for a free quote.",
   "homes": "Newham has a real mix: Victorian terraces in Forest Gate, Manor Park and East Ham, and newer flats around Stratford, the Olympic Park, Canning Town and Beckton. In the older houses we mostly replace misted sealed units and repair back doors that have dropped. In the newer blocks the usual jobs are worn window hinges, restrictors and handles, and toughened glass in balcony and patio doors. Many homes here are rented, so we often work with landlords and letting agents."},
  {"slug": "bethnal-green-tower-hamlets", "name": "Bethnal Green & Tower Hamlets", "region": "east-london",
   "places": ["Bethnal Green", "Bow", "Mile End", "Stepney", "Whitechapel", "Poplar", "Limehouse", "Wapping", "Isle of Dogs", "Canary Wharf"],
   "postcodes": ["E2", "E3", "E1", "E14", "E1W"],
   "lead": "Looking for misted glass replacement or window repairs in Bethnal Green, Bow or elsewhere in Tower Hamlets? We replace foggy and broken double glazed units without changing the frame, and repair hinges, handles and locks on uPVC windows and doors. Send a photo for a free quote.",
   "homes": "Tower Hamlets is mostly flats: converted Victorian houses around Bethnal Green and Bow, council and housing association blocks, and modern developments in Wapping, Limehouse and the Isle of Dogs. Upper-floor windows are usually done from inside, so a photo taken from inside and a note of which floor you are on helps us plan the job. Typical work here is misted units, toughened glass for doors and low-level panes, and window hinges that no longer hold the sash."},
  {"slug": "east-ham-manor-park", "name": "East Ham & Manor Park", "region": "east-london", "near": ["stratford-newham", "barking-dagenham", "leyton-leytonstone"],
   "places": ["East Ham", "Manor Park", "Little Ilford", "Upton Park", "Beckton", "Forest Gate"],
   "postcodes": ["E6", "E12", "E7", "E13"],
   "lead": "East Ham and Manor Park are just across the River Roding from our Ilford base, so we can usually measure quickly. We replace misted and broken glass in your existing frames, repair doors, hinges, handles and locks, and fit new uPVC and aluminium windows and doors.",
   "homes": "Most streets in East Ham and Manor Park are Victorian and Edwardian terraces, many divided into flats or let to tenants. The jobs we see most often here are misted sealed units, back doors that have dropped and no longer lock, and worn hinges on upstairs windows. Because so many homes are rented, we regularly work for landlords and letting agents and can arrange access with tenants directly."},
  {"slug": "leyton-leytonstone", "name": "Leyton & Leytonstone", "region": "east-london", "near": ["walthamstow", "woodford-wanstead", "stratford-newham", "east-ham-manor-park"],
   "places": ["Leyton", "Leytonstone", "Lea Bridge", "Cann Hall", "Harrow Green", "Whipps Cross"],
   "postcodes": ["E10", "E11", "E15"],
   "lead": "Need double glazing repaired or replaced in Leyton or Leytonstone? From our Ilford base we replace misted and broken glass, fix draughty windows, dropped doors and failed locks, and supply and fit new uPVC and aluminium windows and doors across E10 and E11.",
   "homes": "Leyton and Leytonstone are mostly Victorian and Edwardian terraces, with many houses converted into flats. Older double glazing in these houses often has misted units and tired seals, which we can usually put right without replacing the whole window. A few streets in Leytonstone are in conservation areas, so check with the council before changing the style of windows at the front of the house."},
  {"slug": "chadwell-heath-goodmayes", "name": "Chadwell Heath & Goodmayes", "region": "east-london", "near": ["romford", "barking-dagenham", "gants-hill-barkingside"],
   "places": ["Chadwell Heath", "Goodmayes", "Seven Kings", "Marks Gate", "Little Heath", "Becontree Heath"],
   "postcodes": ["RM6", "IG3", "RM8"],
   "lead": "Chadwell Heath, Goodmayes and Seven Kings are minutes from our Ilford base along the High Road. We repair windows and doors, replace misted and broken glass, and fit new uPVC and aluminium windows, French doors and patio doors.",
   "homes": "This stretch between Ilford and Romford is mainly 1930s terraces and semis, with some Victorian houses nearer the railway. Many are on their first or second set of double glazing, so misted units, worn hinges and uPVC doors that have dropped are common. In most cases we can repair what is there, and we will say so before quoting for anything new."},
  {"slug": "gants-hill-barkingside", "name": "Gants Hill & Barkingside", "region": "east-london", "near": ["woodford-wanstead", "chadwell-heath-goodmayes", "buckhurst-hill"],
   "places": ["Gants Hill", "Barkingside", "Clayhall", "Newbury Park", "Redbridge", "Fullwell Cross", "Hainault"],
   "postcodes": ["IG2", "IG5", "IG6", "IG4"],
   "lead": "Gants Hill, Barkingside and Clayhall are on our doorstep in Ilford, so this is one of the areas we reach fastest. We fit new windows and doors, replace misted and broken glass, and repair hinges, handles and locks.",
   "homes": "North of the A12 the housing is mostly 1930s semis and detached houses, many with extensions at the back. Homeowners here often ask us about bi-fold or sliding doors for a kitchen extension, and about replacing misted glass in older double glazing rather than changing every window. We are happy to do one unit or a whole house."},
  {"slug": "chingford", "name": "Chingford", "region": "east-london", "near": ["walthamstow", "woodford-wanstead", "buckhurst-hill", "enfield"],
   "places": ["Chingford", "North Chingford", "South Chingford", "Chingford Mount", "Highams Park", "Chingford Hatch"],
   "postcodes": ["E4"],
   "lead": "Looking for double glazing in Chingford E4? Sam Double Glazing Ltd supplies and fits uPVC and aluminium windows and doors, replaces misted and broken glass, and repairs existing windows and doors across Chingford and Highams Park from our Ilford base.",
   "homes": "Chingford has Edwardian houses around North Chingford and Highams Park and a great many 1930s semis and terraces across the rest of E4. Typical jobs are misted sealed units, draughty windows with worn seals, and garden doors for rear extensions. If your home is one of the older properties near the forest, ask us about window styles that keep the character of the house."},
  {"slug": "buckhurst-hill", "name": "Buckhurst Hill", "region": None, "near": ["woodford-wanstead", "chingford", "gants-hill-barkingside"],
   "places": ["Buckhurst Hill", "Roding Valley", "Loughton", "Chigwell", "Woodford Green"],
   "postcodes": ["IG9", "IG10", "IG7"],
   "lead": "Buckhurst Hill is a short drive from our Ilford base. We supply and fit uPVC and aluminium windows, French, sliding and bi-fold doors, and repair existing double glazing, including misted glass, hinges, handles and locks.",
   "homes": "Buckhurst Hill has large Victorian and Edwardian houses near the station and the forest, with 1930s and later homes around them. Larger houses often want aluminium sliding or bi-fold doors and slim aluminium windows, while older double glazing usually just needs new sealed glass units or hardware. We also cover neighbouring <a href=\"../window-repairs-loughton/\">Loughton</a> and <a href=\"../window-repairs-chigwell/\">Chigwell</a>.", "homes_html": True},
  {"slug": "brentwood", "name": "Brentwood", "ba_titles": ["Old sliding patio door replaced with French doors"], "region": None, "near": ["upminster", "hornchurch", "romford", "chelmsford"],
   "places": ["Brentwood", "Shenfield", "Hutton", "Warley", "Pilgrims Hatch", "Ingatestone"],
   "postcodes": ["CM13", "CM14", "CM15", "CM4"],
   "lead": "We cover Brentwood, Shenfield and Hutton from our Ilford base, straight up the A12. We supply and fit made-to-measure uPVC and aluminium windows and doors, replace misted and broken glass, and repair windows and doors that no longer close or lock properly.",
   "homes": "Brentwood and Shenfield have a mix of Victorian houses near the centre, inter-war semis and detached houses, and newer estates. For renovations and extensions we can advise on bi-fold, sliding and French doors and on frame colours. For existing glazing we check whether the frame is sound before recommending a new glass unit, a repair or a replacement window. We travel to Brentwood from Ilford and do not have a separate local showroom."},
  {"slug": "enfield", "name": "Enfield", "region": "north-london", "near": ["chingford", "walthamstow"],
   "places": ["Enfield Town", "Bush Hill Park", "Winchmore Hill", "Palmers Green", "Southgate", "Edmonton", "Ponders End", "Enfield Lock"],
   "postcodes": ["EN1", "EN2", "EN3", "N9", "N13", "N14", "N18", "N21"],
   "lead": "Sam Double Glazing Ltd covers Enfield and the surrounding area from our Ilford base, around the North Circular. We replace misted and broken double glazed units, repair windows and doors, and supply and fit new uPVC and aluminium windows and doors.",
   "homes": "Enfield ranges from Edwardian terraces in Bush Hill Park and Palmers Green to 1930s semis in Winchmore Hill and Southgate and post-war houses towards Ponders End and Enfield Lock. The most common requests are misted sealed units, dropped uPVC doors and worn window hinges. Send your postcode and a few photos and we will give you a price before we travel. We serve Enfield from Ilford, not from a local branch."},
  {"slug": "dartford-bexleyheath", "name": "Dartford & Bexleyheath", "region": None, "near": ["lewisham", "grays-thurrock"],
   "places": ["Dartford", "Bexleyheath", "Crayford", "Barnehurst", "Erith", "Bexley", "Welling"],
   "postcodes": ["DA1", "DA2", "DA5", "DA6", "DA7", "DA8", "DA16"],
   "lead": "We cover Dartford, Bexleyheath and Crayford from our Ilford base, across the Dartford Crossing. We replace misted and broken double glazed units, repair windows and doors, and supply and fit new uPVC and aluminium windows and doors.",
   "homes": "Bexleyheath, Barnehurst and Welling are largely 1930s semis and bungalows, and Dartford has Victorian terraces near the centre with newer estates around it. Many of these homes have double glazing that is now old enough for the sealed units to mist up and the hinges and door mechanisms to wear. Send your postcode and photos and we will price the work before visiting. We travel here from Ilford and have no separate local showroom."},
  {"slug": "chelmsford", "name": "Chelmsford", "region": None, "near": ["brentwood", "romford"],
   "places": ["Chelmsford", "Great Baddow", "Springfield", "Chelmer Village", "Broomfield", "Writtle", "Galleywood"],
   "postcodes": ["CM1", "CM2", "CM3"],
   "lead": "We travel to Chelmsford from our Ilford base along the A12 for new windows and doors, misted and broken glass replacement, and window and door repairs. Send your postcode, a few photos and rough sizes for a free quote before we visit.",
   "homes": "Chelmsford has Victorian and inter-war houses close to the centre, large estates from the 1970s and 1980s in Springfield, Chelmer Village and Great Baddow, and newer homes on the edges of the city. On the estates, original double glazing is now at the age where sealed units mist, handles fail and doors drop, and these can usually be repaired. For extensions we can advise on bi-fold, sliding and French doors. We serve Chelmsford from Ilford, not from a local branch."},
  {"slug": "grays-thurrock", "name": "Grays & Thurrock", "region": None, "near": ["upminster", "hornchurch", "barking-dagenham", "dartford-bexleyheath"],
   "places": ["Grays", "Chafford Hundred", "Tilbury", "Purfleet", "South Ockendon", "West Thurrock", "Stanford-le-Hope"],
   "postcodes": ["RM15", "RM16", "RM17", "RM18", "RM19", "RM20", "SS17"],
   "lead": "We cover Grays, Chafford Hundred, Tilbury and the rest of Thurrock from our Ilford base, down the A13. We replace misted and broken glass, including toughened glass in French and patio doors, repair windows and doors, and fit new uPVC and aluminium windows and doors.",
   "homes": "Grays and Tilbury have older terraces and inter-war houses, while Chafford Hundred and parts of Purfleet and South Ockendon are newer estates. On the newer estates the original double glazing is now at the age where sealed units mist up and window hinges and door locks wear out, and most of this can be repaired without new frames. Send your postcode and photos and we will give you a price before travelling."},
]


POSTS += [
  {
    "slug": "misted-glass-replacement-cost-london", "cat": "Prices",
    "title": "How much does misted glass replacement cost in London?", "seo_title": "Misted Glass Replacement Cost London (2026) | Sam Double Glazing Ltd",
    "h1": "How much does it cost to replace misted double glazing in London?",
    "desc": "Misted double glazing replacement prices in London: window units from £100 to £250 fitted depending on size, small toughened units from £140. What affects the price and how long it takes.",
    "img": "card-misted-glass", "alt": "Misted window before and the same window clear after the sealed glass units were replaced", "mins": 3,
    "body": """
<p><strong>Short answer:</strong> with us, a double glazed window unit costs from <strong>£100 to £250 fitted</strong>, depending on size, and a small toughened unit starts at <strong>£140</strong>. The final price also depends on the type of glass, access and location. Send a photo on WhatsApp and we will give you a price, usually within the hour.</p>

<h2>Why it is cheaper than a new window</h2>
<p>When double glazing mists up between the panes, the seal on the glass unit has failed. The frame is usually fine. We make a new sealed unit to the exact size and fit it into your existing frame, so you only pay for the glass, not a whole new window.</p>

<h2>What changes the price</h2>
<ul>
<li><strong>Size:</strong> the bigger the pane, the more the unit costs.</li>
<li><strong>Toughened glass:</strong> doors, panes near the floor and glass next to doors must be toughened safety glass, which costs more.</li>
<li><strong>Obscure or patterned glass:</strong> for bathrooms and front doors.</li>
<li><strong>Number of units:</strong> doing several at once in one visit works out better value per unit.</li>
<li><strong>Access:</strong> upper-floor panes that can only be reached from outside may need extra planning.</li>
</ul>

<h2>How long it takes</h2>
<p>We measure, the units are made to size, then we come back and fit them. Toughened glass usually takes 3–4 days to make, with a faster option on request. Fitting itself is usually done in one visit.</p>

<h2>Is it worth replacing just the glass?</h2>
<p>If the frame opens, closes and locks properly, yes — new glass clears the view and keeps the room warmer, for a fraction of the cost of a new window. If the frame itself is damaged or rotten, we will tell you honestly and quote for a new window instead.</p>

<h2>Guarantee</h2>
<p>Replacement glass is guaranteed for 10 years. See our <a href="{R}repair-prices/">repair prices</a> or <a href="{R}services/misted-glass-replacement/">misted glass replacement</a> page, or <a href="{R}contact/">get a free quote</a>.</p>
"""
  },
]

# ---------------------------------------------------------------- extra advice posts (questions people ask AI and Google)
POSTS += [
  {
    "slug": "do-i-need-a-fensa-certificate", "cat": "Regulations",
    "title": "Do I need a FENSA certificate for new windows?", "seo_title": "Do I Need a FENSA Certificate for New Windows? | Sam Double Glazing Ltd",
    "h1": "Do I need a FENSA certificate for new windows and doors?",
    "desc": "When a FENSA (or similar) certificate is needed, when it isn't, and what happens with repairs, glass replacement and extensions. Plain-English guide for London homeowners.",
    "img": "card-upvc-windows-clean", "alt": "White uPVC window with a top opener", "mins": 4,
    "body": """
<p><strong>Short answer:</strong> in England, if you replace a whole window or external door, the work must meet Building Regulations. The easiest way to prove it is a certificate from a registered installer scheme such as FENSA. Repairs and replacing just the glass in an existing frame do not normally need one.</p>

<h2>Why the certificate matters</h2>
<p>Replacing a window or door changes how warm and safe your home is, so it is controlled by Building Regulations. A certificate from a competent person scheme (FENSA is the best known) shows the work was done to the rules and registered with your local council. When you sell your home, your buyer's solicitor will usually ask for it.</p>

<h2>When you need one</h2>
<ul>
<li>Replacing a complete window, including the frame.</li>
<li>Replacing a complete external door that is more than half glazed.</li>
<li>Replacing roof windows or rooflights.</li>
</ul>
<p>The alternative to a scheme certificate is to apply to your council's building control yourself, which usually costs more and takes longer.</p>

<h2>When you normally don't</h2>
<ul>
<li><strong>Misted or broken glass:</strong> replacing just the sealed glass unit in an existing frame is a repair. See <a href="{R}services/misted-glass-replacement/">misted glass replacement</a>.</li>
<li><strong>Repairs:</strong> new hinges, handles, locks, mechanisms and seals. See <a href="{R}services/window-door-repairs/">window and door repairs</a>.</li>
<li><strong>Extensions and new builds:</strong> the windows are signed off by building control as part of the whole extension.</li>
</ul>

<h2>How it works with us</h2>
<p>For full window replacement where we supply and install the windows, FENSA certification is provided through our FENSA-registered partner. We'll tell you at the quote stage whether your job needs a certificate. Repairs and glass replacement don't need one, and every new installation comes with our guarantee: frames 10 years, glass 10 years, locking mechanisms 5 years.</p>

<h2>Lost your certificate?</h2>
<p>If your windows were fitted by a FENSA-registered company, you can usually get a replacement certificate from FENSA's website using your address.</p>
"""
  },
  {
    "slug": "landlords-epc-c-2030-windows", "cat": "Landlords",
    "title": "EPC C by 2030: what landlords need to know about windows", "seo_title": "EPC C by 2030 for Landlords: Do Windows Help? | Sam Double Glazing Ltd",
    "h1": "EPC C by 2030: what landlords need to know about windows and doors",
    "desc": "Private rented homes in England and Wales must reach EPC C by 1 October 2030. What the rule means, where windows and doors fit in, and cheap fixes to do first.",
    "img": "card-misted-glass", "alt": "Misted double glazed window before replacement", "mins": 5,
    "body": """
<p><strong>Short answer:</strong> the government has confirmed that privately rented homes in England and Wales will need to reach EPC band C (or the equivalent under the new EPC system) by 1 October 2030. Windows and doors are only one part of the rating, but failed glass, draughts and single glazing all pull a score down.</p>

<h2>The key dates</h2>
<ul>
<li><strong>Now:</strong> the legal minimum for letting is still EPC band E.</li>
<li><strong>Before 1 October 2029:</strong> a home with an EPC of C or above under the current rating is treated as compliant until that certificate expires.</li>
<li><strong>1 October 2030:</strong> all private tenancies must meet the new standard.</li>
</ul>
<p>The detailed regulations can still change before 2030, so check the latest guidance on <a href="https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update" rel="nofollow">GOV.UK</a> before planning big work.</p>

<h2>Where windows and doors fit in</h2>
<p>An EPC looks at the whole home: insulation, heating, hot water, lighting and glazing. Insulation and heating usually make the biggest difference, but glazing still counts, and tenants notice cold, draughty rooms straight away.</p>
<ul>
<li><strong>Single glazing:</strong> replacing it with modern double glazing is a real improvement.</li>
<li><strong>Misted double glazing:</strong> a failed sealed unit insulates less well. Replacing just the glass unit is much cheaper than a new window.</li>
<li><strong>Draughts:</strong> dropped doors, worn hinges and tired seals let heat out. These are usually quick repairs.</li>
</ul>

<h2>Cheap fixes to do first</h2>
<p>Before replacing whole windows, check what can be repaired. New sealed glass units, hinges, seals and door adjustments often fix the problem for a fraction of the price, and they are worth doing anyway when a tenant reports a fault. Ask your EPC assessor which improvements would change your rating most.</p>

<h2>Help for landlords and agents</h2>
<p>We work with landlords and letting agents across London: price from photos with no call-out charge, deal with tenants directly, and send before and after photos when the job is done. For full replacements we can provide FENSA certification through our registered partner. <a href="{R}contact/">Send us photos</a> or WhatsApp {PHONE}.</p>
"""
  },
  {
    "slug": "dropped-upvc-door-repair-or-replace", "cat": "Repairs",
    "title": "Dropped uPVC door or stiff window: repair or replace?", "seo_title": "Dropped uPVC Door or Stiff Window: Repair or Replace? | Sam Double Glazing Ltd",
    "h1": "Dropped uPVC door or stiff window: repair or replace?",
    "desc": "Door catching, won't lock, or a window that's hard to close? Most of these are repairs, not replacements. How to tell the difference, and what a repair involves.",
    "img": "card-window-hinge", "alt": "uPVC window hinge being repaired", "mins": 4,
    "body": """
<p><strong>Short answer:</strong> most dropped uPVC doors and stiff windows can be repaired. New hinges, an adjustment, re-packing the glass or a new locking mechanism usually fixes them for far less than a new door or window.</p>

<h2>Common signs</h2>
<ul>
<li>The door catches on the frame or the floor.</li>
<li>You have to lift the handle hard to lock the door.</li>
<li>A window sags, won't close properly or lets in draughts.</li>
<li>The key turns but the lock doesn't fully engage.</li>
</ul>

<h2>Why it happens</h2>
<p>Doors and windows are heavy, and over the years hinges wear and the glass can settle in the frame. Once the sash or door drops even a few millimetres, the locking points stop lining up, and forcing the handle can then damage the mechanism.</p>

<h2>What a repair usually involves</h2>
<ul>
<li><strong>Adjusting or replacing hinges</strong> to lift the door or sash back into line.</li>
<li><strong>Re-packing the glass unit</strong> so the weight sits correctly in the frame.</li>
<li><strong>Replacing the locking mechanism</strong> (gearbox) if it has been strained.</li>
<li><strong>Replacing worn seals</strong> to stop draughts.</li>
</ul>
<p>Most repairs are done in one visit. A photo or short video on WhatsApp is often enough for us to bring the right parts first time.</p>

<h2>When replacement makes more sense</h2>
<p>If the frame is cracked, badly warped or rotten, if the door has been forced in a break-in, or if parts are no longer made for an old system, a new door or window can be better value. We'll tell you honestly which it is.</p>

<h2>Don't leave it</h2>
<p>A door that only locks if you force it can fail completely, leaving your home insecure. Fixing it early is usually the cheapest option. See <a href="{R}services/window-door-repairs/">window and door repairs</a> or send us a photo on WhatsApp ({PHONE}).</p>
"""
  },
]

POSTS += [
  {
    "slug": "condensation-on-windows-inside-outside-between", "cat": "Repairs",
    "title": "Condensation on windows: inside, outside or between the glass?", "seo_title": "Condensation on Windows: Inside, Outside or Between the Glass?",
    "h1": "Condensation on windows: inside, outside or between the glass?",
    "desc": "Water on your windows in the morning? Where it sits tells you what is wrong. How to check in one minute, what you can do yourself, and when glass needs replacing.",
    "img": "ba-misted-glass-3-before", "alt": "Double glazed window with moisture trapped between the panes, before we replaced the units", "mins": 5,
    "body": """
<p><strong>Short answer:</strong> water you can wipe off inside the room is moisture from the air in your home. Water on the outside of the glass is normal. Mist between the two panes, which you cannot reach from either side, means the sealed glass unit has failed and needs replacing.</p>

<h2>The one-minute check</h2>
<p>Run a dry finger or cloth over the wet patch from inside, then from outside.</p>
<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse" aria-label="What the position of condensation means">
<thead><tr style="border-bottom:2px solid currentColor"><th style="text-align:left;padding:.6rem">Where it wipes off</th><th style="text-align:left;padding:.6rem">What it is</th><th style="text-align:left;padding:.6rem">What to do</th></tr></thead>
<tbody>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Inside the room</th><td style="padding:.6rem">Moist indoor air on cold glass</td><td style="padding:.6rem">More ventilation and steady heat</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Outside</th><td style="padding:.6rem">Dew on a cold outer pane</td><td style="padding:.6rem">Nothing. It clears as the day warms up</td></tr>
<tr style="border-bottom:1px solid #d5dbe3"><th style="text-align:left;padding:.6rem">Neither side</th><td style="padding:.6rem">Failed seal in the glass unit</td><td style="padding:.6rem">Replace the glass unit, keep the frame</td></tr>
</tbody></table></div>

<h2>Water on the inside of the glass</h2>
<p>Cooking, showers, drying clothes and breathing all put moisture into the air. At night the glass gets cold and the moisture settles on it, so it is worst first thing in the morning. These are everyday things and hard to avoid, so the aim is to let the damp air out.</p>
<ul>
<li>Keep trickle vents open. They are the small slots at the top of many window frames. If your windows have none, we can often <a href="{R}trickle-vent-fitting/">fit trickle vents to the existing frames</a>.</li>
<li>Run the extractor fan while you cook or bathe, and for a while after.</li>
<li>Keep kitchen and bathroom doors shut while they are steamy.</li>
<li>Dry clothes outside if you can, or in one room with the window open and the door closed.</li>
<li>Keep some steady heat on in cold weather if you can afford to.</li>
<li>Wipe the glass and sill in the morning so water does not sit on the seals.</li>
</ul>
<p>New glass can make the surface warmer and reduce this kind of condensation, but it does not remove moisture from the air. If someone tells you new windows alone will cure it, ask how the damp air will get out.</p>

<h2>Water on the outside of the glass</h2>
<p>This often worries people after new windows go in, but it is a good sign. Modern double glazing keeps the heat in the room, so the outer pane stays cold and dew forms on it on clear, still mornings. It is not a fault.</p>

<h2>Mist between the panes</h2>
<p>The gap between the panes is sealed when the unit is made. When the seal fails, damp air gets in and you see fog, droplets or white streaks that no amount of wiping will shift. It does not clear up for good on its own.</p>
<p>You do not usually need a new window. If the frame is sound, we fit a new sealed unit into it. A window unit costs £100 to £250 fitted as a guide, depending on size. Read <a href="{R}blog/misted-double-glazing-how-to-fix-it/">why misted double glazing happens</a> or see <a href="{R}services/misted-glass-replacement/">misted glass replacement</a>.</p>

<h2>Can a failed unit be resealed or dried out?</h2>
<p>Some firms drill the glass and dry the gap. It can look better for a time, but the unit is no longer sealed the way it was made. We replace the unit instead and guarantee the new glass for 10 years.</p>

<h2>If you rent, or you are a landlord</h2>
<p>Tell your landlord or agent early, with photos taken in the morning. Government guidance says landlords should look for the cause of damp and mould and not blame it on how tenants live. You can read <a href="https://www.gov.uk/government/publications/damp-and-mould-understanding-and-addressing-the-health-risks-for-rented-housing-providers/understanding-and-addressing-the-health-risks-of-damp-and-mould-in-the-home--2" rel="noopener">the guidance on GOV.UK</a>. If anyone in the home has breathing problems, or is very young or elderly, report mould straight away.</p>
<p>Landlords and agents: we can check whether the glass, seals and vents are part of the problem. See <a href="{R}awaabs-law-letting-agents/">our damp report planner and Awaab's Law page</a> or <a href="{R}landlords-letting-agents/">how we work with agents</a>.</p>

<h2>Not sure which one you have?</h2>
<p>Send a photo on WhatsApp or call {PHONE}. If it is ordinary condensation we will tell you, and it costs you nothing to ask.</p>
""",
  },
  {
    "slug": "broken-window-glass-what-to-do", "cat": "Emergencies",
    "title": "Broken window glass: what to do in the first hour", "seo_title": "Broken Window Glass? What to Do in the First Hour | Sam Double Glazing Ltd",
    "h1": "Broken or cracked window glass: what to do in the first hour",
    "desc": "A practical checklist for broken or cracked window and door glass at home: staying safe, making the house secure, insurance, and how quickly the glass can be replaced.",
    "img": "card-broken-glass-bathroom", "alt": "Smashed patterned bathroom window glass before and new obscure glass fitted after", "mins": 4,
    "body": """
<p><strong>Short answer:</strong> keep people and pets away from the glass, take photos, and make the opening safe. In a double glazed window the sealed glass unit can usually be replaced without changing the frame, and the house can be boarded up the same day if the new glass can't go in straight away.</p>

<h2>1. Keep everyone safe</h2>
<ul>
<li>Keep children and pets out of the room until the glass is dealt with.</li>
<li>Don't try to pull loose shards out of the frame. Broken glass can drop without warning.</li>
<li>If you have to clear glass from the floor, wear thick gloves and shoes, and use a dustpan rather than your hands.</li>
<li>If the pane is cracked but still in one piece, leave the window shut and don't lean on it.</li>
</ul>

<h2>2. Take photos</h2>
<p>Before anything is moved, photograph the whole window or door and a close-up of the damage. You will need these for your insurer, and they also let a glazier price the job and bring the right materials first time.</p>

<h2>3. Make the house secure</h2>
<p>If only one pane of a double glazed unit is cracked, the window is usually still weather-tight and you can wait for the replacement. If the glass is missing or badly shattered, the opening needs boarding up so the house is secure overnight. We can <a href="{R}services/emergency-glass-replacement/">board it up the same day</a>.</p>

<h2>4. If it was a break-in</h2>
<p>Report it to the police first and keep the crime reference number. Your insurer will ask for it. Don't clean up more than you need to for safety until the police say it's fine.</p>

<h2>5. Check your insurance</h2>
<p>Many home insurance policies cover accidental glass breakage, sometimes as part of buildings cover. Check your policy and the excess before you claim. We can give you a written quote and an invoice to send to your insurer.</p>

<h2>6. Getting the glass replaced</h2>
<ul>
<li><strong>Standard double glazed units</strong> are made to measure. We usually measure the same day you call and fit the new unit the next day.</li>
<li><strong>Toughened safety glass</strong> is needed in and next to doors and in low-level glass near the floor. It is made to the exact size and takes about 3–4 days, with a faster option for an extra charge.</li>
<li><strong>Obscure glass</strong> for bathrooms and front doors can be matched to what you have.</li>
</ul>
<p>In most cases the frame is fine and only the glass needs replacing, so you don't need a new window. See <a href="{R}services/double-glazed-glass-replacement/">double glazed glass replacement</a> and our <a href="{R}repair-prices/">repair prices</a>.</p>

<h2>Need help now?</h2>
<p>We are open 7 days a week, 7am to 10pm, and there is no call-out charge. Send a photo on WhatsApp or call {PHONE} for a free quote.</p>
"""
  },
]
