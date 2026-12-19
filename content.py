"""Page content: services, areas, gallery, FAQs and blog posts."""

SERVICES = [
  {
    "slug": "new-windows-doors", "group": "New installations", "name": "New Windows & Doors", "short": "New windows & doors", "tag": "Installation and replacement across London",
    "icon": "window", "img": "card-new-windows-doors", "alt": "Anthracite grey French doors with side panel fitted by Sam Double Glazing Ltd",
    "title": "New Windows & Doors London | Sam Double Glazing Ltd",
    "desc": "New uPVC and aluminium windows and doors installed and replaced across London — French, patio, bi-fold and sliding doors. Free quotes: 07399 331633.",
    "intro": "We install and replace uPVC and aluminium windows and doors across London — measured, supplied and fitted by our own team, with the old frames taken away.",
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
    "icon": "window", "img": "card-upvc-windows", "alt": "White uPVC windows and back door fitted by Sam Double Glazing Ltd",
    "title": "uPVC Windows London | Sam Double Glazing Ltd",
    "desc": "Made-to-measure uPVC windows supplied and fitted across London. Warmer, quieter, more secure homes. Free quotes — call or WhatsApp 07399 331633.",
    "intro": "Made-to-measure uPVC double glazed windows, supplied and fitted by our own team across London — warmer, quieter and more secure rooms with no painting ever again.",
    "offer": ["Casement and tilt & turn windows", "Replacement of single glazing or old double glazing", "White, anthracite grey, black and woodgrain (golden oak, rosewood) finishes", "Clear or obscure (frosted) glass", "Multi-point locking and child-safe restrictors", "Removal of your old windows and tidy making-good"],
    "benefits": ["Rooms stay warmer and lose less heat", "Less outside noise from traffic and neighbours", "Better security with multi-point locking", "No painting — just wipe the frames clean"],
    "energy": True,
    "faqs": [
      ("How long do uPVC windows last?", "Good quality uPVC windows that are fitted properly last for many years with very little maintenance. Our 10-Year Frame Guarantee covers Frames – 10 years, Glass – 10 years and Locking mechanisms – 5 years."),
      ("Do you remove the old windows?", "Yes. We take out the old frames, fit the new windows, seal and finish them, and take the old windows away."),
    ],
  },
  {
    "slug": "aluminium-windows", "group": "Windows", "name": "Aluminium Windows", "short": "Aluminium windows", "tag": "Slim frames, more glass, a modern look",
    "icon": "window", "img": "card-aluminium-windows", "alt": "Slim dark grey aluminium window frame",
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
    "icon": "door", "img": "card-french-doors", "alt": "White uPVC French door with side panel fitted by Sam Double Glazing Ltd",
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
    "icon": "bifold", "img": "card-french-doors", "alt": "White uPVC French patio doors with side panel fitted by Sam Double Glazing Ltd",
    "title": "Patio Doors London | uPVC Sliding Doors | Sam Double Glazing",
    "desc": "uPVC sliding patio doors supplied, fitted and replaced in London and Essex. Based in Ilford. Free quotes for new patio doors and repairs.",
    "intro": "Looking for patio doors in London? Patio doors include sliding, French and bi-fold styles. This page focuses on uPVC sliding patio doors; we also install <a href=\"{R}services/french-doors/\">French doors</a> and <a href=\"{R}services/bifold-doors/\">bi-fold doors</a>. The pictured installation is a white uPVC French door with a side panel. Based in Ilford, Sam Double Glazing Ltd supplies and fits double glazed uPVC patio doors for homes in East London and across London and Essex, including Stratford, Walthamstow, Hornchurch and Upminster. Sliding panels bring daylight into your home without taking up swing space. We can replace an existing patio door or fit into a suitable new opening, and can assess whether an old door can be repaired instead.",
    "offer": ["uPVC sliding patio doors", "Two, three and four panel layouts", "Smooth-running sliding tracks", "Secure multi-point locking", "White, grey and woodgrain finishes", "Replacement of old, stiff patio doors"],
    "benefits": ["Lots of daylight and a clear view", "No swing space needed", "Warm double glazed panels", "Good value for wide openings"],
    "faqs": [
      ("My old patio door is hard to slide — can you help?", "Often the rollers or track can be repaired. If the door is worn out, we'll quote for a replacement. See <a href=\"{R}services/window-door-repairs/\">window and door repairs</a>."),
      ("What's the difference between patio and aluminium sliding doors?", "Both slide. Aluminium sliding doors have slimmer frames and can take larger panels; uPVC patio doors are often a more affordable option. Thermal performance depends on the complete door specification. See our <a href=\"{R}services/aluminium-sliding-doors/\">aluminium sliding doors</a> for wider glazing options."),
      ("How much do sliding patio doors cost in London?", "The price depends on the opening size, number of panels, frame finish, glazing and installation requirements. Send us photos and approximate measurements for a free initial quote."),
      ("Can you replace an existing patio door?", "Yes. We can measure the existing opening and recommend a suitable replacement, including the frame, glazing, locking and threshold options."),
      ("Do you cover my area?", "We are based in Ilford and cover East London, Greater London and nearby Essex. Contact us with your postcode and photos to discuss your installation."),
      ("Can I get a quote on WhatsApp?", "Yes. Send a photo of the existing door or opening, approximate width and height, and your postcode to 07399 331633. We will confirm what further measurements are needed."),
    ],
  },
  {
    "slug": "bifold-doors", "group": "Doors", "name": "Bi-fold Doors", "short": "Bi-fold doors", "tag": "Open the whole wall to the garden",
    "icon": "bifold", "img": "illus-bifold-doors", "alt": "Charcoal aluminium bi-fold doors folded open onto a garden patio",
    "title": "Bifold Doors London | Sam Double Glazing Ltd",
    "desc": "Aluminium bi-fold doors supplied and fitted across London. Fold the whole wall open to the garden. Free quotes — 07399 331633.",
    "intro": "Bi-fold doors fold back like a concertina so you can open almost the whole width of the room to the garden — perfect for kitchens, extensions and summer.",
    "offer": ["Aluminium bi-fold doors", "2 to 6 panel layouts", "Fold inward or outward, to the left or right", "A 'traffic door' for everyday use", "Low threshold options", "Colours including black, anthracite grey and white"],
    "benefits": ["Opens the full width of the opening", "Brings the garden into the room", "Secure locking on every panel", "Warm double glazed panels"],
    "faqs": [
      ("What is a traffic door?", "A single panel that opens on its own, like a normal door, so you don't have to fold the whole set back for everyday use."),
      ("How many panels do I need?", "It depends on the width of the opening — we keep each panel a sensible width so the doors look right and run smoothly, and we'll recommend a layout with your quote."),
    ],
  },
  {
    "slug": "aluminium-sliding-doors", "group": "Doors", "name": "Aluminium Sliding Doors", "short": "Aluminium sliding doors", "tag": "Slim frames and huge glass panels",
    "icon": "bifold", "img": "illus-sliding-doors", "alt": "Dark framed aluminium sliding patio doors opening onto a garden",
    "title": "Aluminium Sliding Doors London | Sam Double Glazing Ltd",
    "desc": "Aluminium sliding patio doors supplied and fitted in London and Essex. Slim frames, double glazing and free quotes from our Ilford-based team.",
    "intro": "Looking for aluminium sliding doors in London? Sam Double Glazing Ltd supplies and installs aluminium sliding patio doors for extensions, kitchen renovations and existing openings. Based in Ilford, we cover East London, Greater London and nearby Essex, including Stratford, Walthamstow, Hornchurch and Upminster. Slim frames and large glazed panels bring natural light into your home without needing swing space. We help you choose a suitable panel layout, frame finish, glazing and threshold for your opening.",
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
    "title": "Roof Lanterns London | Sam Double Glazing Ltd",
    "desc": "Roof lanterns supplied and fitted across London for flat-roof extensions, kitchens and orangeries. Free, no-obligation quotes — 07399 331633.",
    "intro": "A roof lantern is a glazed roof light that sits on a flat roof, flooding the room below with daylight — ideal for kitchen extensions and orangeries.",
    "offer": ["Aluminium roof lanterns for flat roofs", "Sizes to suit your extension", "Double glazed, energy-efficient glass", "Self-cleaning and solar-control glass options", "Replacement of old or leaking roof lights"],
    "benefits": ["Far more daylight than wall windows", "Makes deep extensions feel open and bright", "Slim, modern frames", "Warm double glazing"],
    "faqs": [
      ("Will a roof lantern make the room too hot?", "Solar-control glass helps keep the room comfortable in summer. We'll recommend the right glass for which way your roof faces."),
      ("Can you replace an existing roof light?", "Yes — we can replace old, leaking or misted roof lights with a modern roof lantern."),
    ],
  },
  {
    "slug": "misted-glass-replacement", "group": "Glass & repairs", "name": "Misted Double Glazing Repair in London", "short": "Misted glass replacement", "tag": "Clear glass again — no new window needed",
    "icon": "glass", "img": "card-misted-glass", "alt": "Misted window before and the same window clear after the sealed glass units were replaced",
    "title": "Misted Double Glazing Repair London | Free Quote | Sam",
    "desc": "Misted double glazing repair in Ilford, East London and nearby Essex. Replace foggy or blown glass without changing sound frames. Free quote: 07399 331633.",
    "intro": "Are your double glazed windows cloudy, foggy or misted between the panes? Sam Double Glazing Ltd provides misted double glazing repair in Ilford, East London and nearby Essex, including Barking, Dagenham, Romford, Walthamstow, Loughton and Chigwell. We replace failed sealed glass units while keeping your existing frames where sound. Send us photos, your postcode and approximate glass sizes on WhatsApp for a free, no-obligation quote.",
    "offer": ["New sealed glass units made to measure", "Fitted into your existing uPVC or aluminium frames", "Clear, obscure and toughened glass", "Windows, doors and conservatories", "New glazing packers and seals where needed"],
    "benefits": ["300+ glass units replaced across London", "Small units (about 300×300mm) from £100", "Much cheaper than a new window", "Usually done in a single visit once the unit is made", "Glass – 10 years guarantee"],
    "faqs": [
      ("Why is my double glazing misty between the panes?", "The seal around the unit has failed and moist air has got in. Wiping won't help — the unit needs replacing. Our <a href=\"{R}blog/misted-double-glazing-how-to-fix-it/\">misted glass guide</a> explains more."),
      ("Do I need a whole new window?", "Usually not. If the frame is sound, we just replace the sealed glass unit."),
      ("How much does misted double glazing repair cost?", "The price depends on the glass size, thickness, safety glass requirements and access. Send photos, approximate sizes and your postcode for a free tailored quote before booking."),
      ("Can you remove condensation from between the glass panes?", "Condensation between panes usually means the sealed unit has failed. We replace the failed unit rather than just cleaning the glass. Condensation on the room-facing surface may instead be a ventilation issue."),
      ("How long does glass replacement take?", "We confirm the lead time when quoting. Once the made-to-measure sealed unit is ready, fitting can usually be completed in one visit."),
      ("Do you repair other window faults?", "Yes. We also provide <a href=\"{R}services/window-door-repairs/\">window and door repairs</a>, including faulty hinges and locking mechanisms. We assess whether repair or replacement is appropriate."),
    ],
  },
  {
    "slug": "double-glazed-glass-replacement", "group": "Glass & repairs", "name": "Double Glazed Glass Replacement", "short": "Glass replacement", "tag": "Broken, cracked or old glass units replaced",
    "icon": "glass", "img": "card-broken-glass", "alt": "Cracked window glass before and replaced glass after",
    "title": "Double Glazed Glass Replacement London | Sam Double Glazing",
    "desc": "Replace broken or cracked double glazed glass in Ilford, East London and nearby Essex without replacing sound frames. Free quotes: 07399 331633.",
    "intro": "We replace broken, cracked or old double glazed units in windows, doors and conservatories across London, including Ilford, Dagenham, Loughton and Chigwell. Where the frame is sound, we fit a new made-to-measure sealed unit without replacing the whole window.",
    "offer": ["Broken and cracked glass units replaced", "Toughened and laminated safety glass", "Obscure (frosted) glass for privacy", "Upgrades to more energy-efficient glass", "Windows, doors and conservatory roofs"],
    "benefits": ["Safe and secure again quickly", "Warmer rooms with modern glass", "No need to replace the frame", "Open 7 days, 7am – 10pm"],
    "faqs": [
      ("My glass is broken — how quickly can you help?", "Call us on <a href=\"tel:{TEL}\">{PHONE}</a> — we're open 7 days, 7am to 10pm. We'll make the window or door safe and secure and arrange the new glass unit."),
      ("Do doors need safety glass?", "Glass in and around doors, and low-level glass, usually needs to be toughened or laminated safety glass. We'll always fit the right type."),
    ],
  },
  {
    "slug": "window-door-repairs", "group": "Glass & repairs", "name": "Window & Door Repairs", "short": "Window & door repairs", "tag": "Hinges, locks, handles and dropped doors",
    "icon": "wrench", "img": "card-window-hinge", "alt": "Rusted window hinge before and new hinge after",
    "title": "Window & Door Repairs East London | Sam Double Glazing",
    "desc": "uPVC window and door repairs in Ilford, East London and nearby Essex. Hinges, locks, handles and draughts fixed. Free quotes: 07399 331633.",
    "intro": "Based in Ilford, we repair uPVC and aluminium windows and doors across London and nearby Essex, including Dagenham, Loughton and Chigwell. Most faults don't need a new window or door: we replace worn parts such as hinges, handles and locks, and adjust dropped doors.",
    "offer": ["<strong>Hinges</strong> — stiff, sagging or broken hinges replaced", "<strong>Locks and handles</strong> — faulty multi-point locks and snapped handles", "<strong>Dropped uPVC doors</strong> — adjusted and re-packed so they close and lock", "<strong>Patio and sliding doors</strong> — rollers and tracks repaired", "<strong>Draughty frames</strong> — seals and gaskets replaced"],
    "benefits": ["Usually far cheaper than replacing", "Security restored", "Draughts and leaks stopped", "Send a photo for a quick price"],
    "faqs": [
      ("My uPVC door has dropped and won't lock — do I need a new one?", "Usually not. A dropped door can normally be adjusted and re-packed so it closes and locks properly again."),
      ("Can you repair windows you didn't fit?", "Yes — we repair most uPVC and aluminium windows and doors, whoever fitted them."),
    ],
  },
  {
    "slug": "window-hinge-repair", "group": "Glass & repairs", "name": "Window Hinge Repair", "short": "Window hinge repair", "tag": "Sagging, stiff or broken hinges fixed",
    "icon": "wrench", "img": "card-window-hinge", "alt": "Rusted uPVC window hinge before and new hinge after",
    "title": "Window Hinge Repair London | uPVC Hinges Replaced | Sam Double Glazing Ltd",
    "desc": "uPVC and aluminium window hinges repaired and replaced across London. Windows that sag, stick, won't close or won't lock fixed in one visit. Free quotes: 07399 331633.",
    "intro": "If a window drops, sticks, won't close properly or swings open in the wind, the hinges are usually worn out. We replace the hinges and set the window back in line, so it opens, closes and locks properly again.",
    "offer": ["Friction stay hinges replaced on casement windows", "Easy-clean and egress (fire escape) hinges", "Tilt &amp; turn window hinges and corner gear", "Sagging sashes lifted and re-packed", "Restrictors fitted on upper-floor windows", "Locking checked and adjusted after the repair"],
    "benefits": ["Usually done in one visit", "Far cheaper than a new window", "Window closes, seals and locks properly again", "Send a photo or short video for a quick price"],
    "faqs": [
      ("How do I know if my window hinges need replacing?", "Common signs are a window that drops when you open it, rubs on the frame, won't stay open, won't close flush or only locks if you push hard. Rust or cracks on the metal hinge arms are another sign."),
      ("Can you match the hinges on my old windows?", "Usually, yes. Send us a photo of the hinge and the length of the hinge arm, and we'll bring the right size. We repair most uPVC and aluminium windows, whoever fitted them."),
      ("Is a broken hinge dangerous?", "It can be. A window with a failed hinge can drop out of line or swing open, and on upper floors that is a safety risk. It's worth fixing early."),
    ],
  },
  {
    "slug": "door-lock-repair", "group": "Glass & repairs", "name": "Door Lock & Mechanism Repair", "short": "Door lock repair", "tag": "uPVC doors that won't lock or open",
    "icon": "door", "img": "work-white-french-door", "alt": "White uPVC door with side panel",
    "title": "uPVC Door Lock Repair London | Multi-Point Mechanisms | Sam Double Glazing Ltd",
    "desc": "uPVC and composite door locks, multi-point mechanisms (gearboxes), handles and cylinders repaired and replaced across London. Free quotes: 07399 331633.",
    "intro": "When a uPVC door won't lock, the handle goes floppy or you have to lift it hard, the problem is usually the multi-point mechanism or a door that has dropped. We find the cause, fix the door's alignment and replace only the parts that have failed.",
    "offer": ["Multi-point locking mechanisms (gearboxes) replaced", "Floppy or snapped handles replaced", "Euro cylinders replaced, including anti-snap cylinders", "Dropped doors adjusted so the lock lines up again", "Hinges and keeps adjusted or replaced", "uPVC, composite, French and patio doors"],
    "benefits": ["Security restored the same visit where possible", "We fix the cause, not just the lock", "No new door needed in most cases", "Send a photo of the edge of the door for a quick price"],
    "faqs": [
      ("My uPVC door won't lock — is it the lock or the door?", "Often it's both. When a door drops even a few millimetres, the locking points stop lining up and forcing the handle strains the mechanism. We adjust the door first, then replace the mechanism if it has been damaged."),
      ("What should I send for a quote?", "A photo of the whole door, a photo of the metal strip on the edge of the door (where the lock points are), and a short note of what happens when you lift the handle."),
      ("Can you upgrade to an anti-snap cylinder?", "Yes. We can fit an anti-snap euro cylinder when we repair the lock, or on its own."),
    ],
  },
  {
    "slug": "emergency-glass-replacement", "group": "Glass & repairs", "name": "Broken Glass Replacement & Emergency Board-Up", "short": "Emergency glass replacement", "tag": "Boarded up today, measured today, fitted next day",
    "icon": "glass", "img": "card-broken-glass", "alt": "Cracked window glass before and replaced glass after", "emergency": True,
    "title": "Broken Window Glass Replacement & Board-Up London | Sam Double Glazing Ltd",
    "desc": "Broken or smashed window or door glass? Same-day board-up, measured the same day and new glass fitted the next day across London. Open 7 days, 7am–10pm. Call 07399 331633.",
    "intro": "Broken window or door glass after a break-in, an accident or storm damage? Call or WhatsApp a photo. We can board it up the same day so your home is safe and secure, measure the glass the same day, and fit the new sealed unit the next day in most cases.",
    "offer": ["Broken double glazed units in windows and doors", "Cracked glass in French, patio and bifold doors", "Toughened and laminated safety glass", "Obscure (frosted) glass for bathrooms and front doors", "Conservatory glass", "Broken glass cleared away safely"],
    "benefits": ["Open 7 days a week, 7am – 10pm", "Same-day board-up to keep your home secure", "Same-day measuring, next-day fitting for standard units", "Toughened glass usually in 3–4 days, with a faster option on request", "Glass guaranteed for 10 years"],
    "faqs": [
      ("How quickly can you replace broken glass?", "We usually measure the same day you call and fit a standard double glazed unit the next day. Toughened safety glass takes about 3–4 days to make, and a next-day option is available for an extra charge."),
      ("Do I need toughened glass?", "Building rules require safety glass in some places, such as glass in and next to doors and low-level glass near the floor. We'll tell you which type your window or door needs when we measure."),
      ("Can I claim on my insurance?", "Many home insurance policies cover accidental glass breakage. We can give you a written quote and invoice to send to your insurer."),
      ("Can you board up a broken window today?", "Yes. If the glass can't be replaced straight away, we board the opening up the same day so your home is safe and secure until the new glass is fitted."),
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
  ("How much do new windows or doors cost?", "Every job is different — the price depends on the size, style, material and number of windows or doors. Send us a few photos with rough sizes using the <a href=\"{R}contact/\">quote form</a> or on WhatsApp and we'll give you a free, no-obligation quote. We don't publish prices because every job is measured and made to order."),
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
<p>First, check where the condensation is:</p>
<ul>
<li><strong>On the inside of the glass (room side):</strong> this is normal condensation from cooking, showers, drying clothes and breathing. Better ventilation — opening trickle vents, using extractor fans — usually sorts it out.</li>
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
    "title": "Bifold vs sliding vs French doors: which suits your home?", "seo_title": "Bifold vs Sliding vs French Doors: Which to Choose?",
    "h1": "Bifold vs sliding vs French doors: which suits your London home?",
    "desc": "Bifold, sliding or French doors? A plain-English comparison of light, space, security and cost to help you choose the right garden doors.",
    "img": "card-french-doors", "alt": "White uPVC French door with side panel", "mins": 5,
    "body": """
<p>If you're opening up a kitchen, living room or extension to the garden, the big question is which type of door to choose. Here's a straightforward comparison of the three most popular options.</p>

<h2>Bifold doors</h2>
<p>Bifolds are made of several narrow panels that fold back against each other like a concertina, so you can open almost the whole width of the opening.</p>
<ul>
<li><strong>Best for:</strong> wide openings and people who want an indoor–outdoor feel in summer.</li>
<li><strong>Good to know:</strong> there are more frames across the glass, so the view is a little more broken up when the doors are closed. The folded panels also need space at the side.</li>
<li><strong>Handy extra:</strong> most bifolds can have a "traffic door" — a single panel that opens on its own for everyday use.</li>
</ul>

<h2>Sliding patio doors</h2>
<p>Sliding doors have large glass panels that glide past each other on tracks.</p>
<ul>
<li><strong>Best for:</strong> maximum light and the best view when closed, and rooms where there's no space for doors to swing.</li>
<li><strong>Good to know:</strong> you can only open part of the width at once — usually half on a two-panel door.</li>
<li><strong>Handy extra:</strong> modern aluminium sliders have slim frames and smooth running.</li>
</ul>

<h2>French doors</h2>
<p>French doors are a pair of doors that open from the middle, usually outwards.</p>
<ul>
<li><strong>Best for:</strong> smaller openings, period homes and anyone who wants a classic look.</li>
<li><strong>Good to know:</strong> the doors need clear space to swing open. Adding side panels makes a small opening feel bigger and lets in more light.</li>
<li><strong>Handy extra:</strong> often the most affordable of the three.</li>
</ul>

<h2>Quick comparison</h2>
<ul>
<li><strong>Most light when closed:</strong> sliding doors</li>
<li><strong>Widest opening:</strong> bifold doors</li>
<li><strong>Smallest openings:</strong> French doors</li>
<li><strong>No swing space needed:</strong> sliding doors</li>
</ul>

<h2>uPVC or aluminium?</h2>
<p>uPVC is warm, low maintenance and good value. Aluminium is stronger, so the frames can be slimmer and the glass bigger — which is why it's popular for bifolds and large sliders. Both come in a range of colours.</p>

<h2>Security</h2>
<p>All three types can be fitted with multi-point locking and toughened or laminated safety glass. We'll explain the locking on any door we quote for.</p>

<h2>Still not sure?</h2>
<p>Send us a photo of the opening and rough measurements, tell us how you use the room, and we'll recommend the best option with a free quote.</p>
"""
  },
  {
    "slug": "adding-a-roof-window-to-your-loft", "cat": "Skylights",
    "title": "Adding a roof window to your loft: what to know", "seo_title": "Adding a Roof Window to Your Loft: What to Know",
    "h1": "Adding a roof window to your loft: what to know before you start",
    "desc": "Thinking of adding a roof window or skylight to your loft? Planning rules, Building Regulations, sizing and positioning explained in plain English.",
    "img": "card-roof-lanterns", "alt": "White roof lantern fitted on a flat roof", "mins": 5,
    "body": """
<p>A roof window can turn a dark loft into a bright, usable room. Because it sits in the slope of the roof, it lets in far more daylight than a wall window of the same size. Here's what to think about before you go ahead.</p>

<h2>Do you need planning permission?</h2>
<p>In many cases, no. Roof windows on houses are often allowed under "permitted development", as long as they don't stick out too far from the roof slope and side-facing ones use obscure glass and are high enough or non-opening.</p>
<p>The rules are different for <strong>flats and maisonettes</strong>, <strong>listed buildings</strong> and homes in <strong>conservation areas</strong>, and some London streets have extra restrictions. If any of these apply, check with your local council before you order.</p>

<h2>What about Building Regulations?</h2>
<p>Cutting a new opening in the roof changes the structure, so the roof timbers around the window need to be supported properly. New windows also need to meet the energy-efficiency rules. If the loft is being converted into a bedroom, there are fire-escape requirements too — some roof windows are designed to double as an escape window.</p>
<p>We'll explain what applies to your roof when we quote.</p>

<h2>Choosing the size and position</h2>
<ul>
<li><strong>Height:</strong> place the window so you can see out comfortably when standing, and reach the handle easily.</li>
<li><strong>Width:</strong> sizes are usually chosen to fit between the roof rafters, which avoids extra structural work.</li>
<li><strong>Two smaller or one large?</strong> Two windows side by side often spread light more evenly than one big one.</li>
<li><strong>Which side of the roof:</strong> south-facing windows give the most sunlight but can get warm in summer — blinds help.</li>
</ul>

<h2>Opening styles</h2>
<ul>
<li><strong>Centre-pivot:</strong> the most common type, easy to clean from inside.</li>
<li><strong>Top-hung:</strong> opens outward from the top, giving a clearer view out.</li>
<li><strong>Fixed:</strong> for light only, in places you can't reach.</li>
</ul>

<h2>Replacing an old roof window</h2>
<p>If an existing roof window leaks, has misted glass or is hard to open, it can often be replaced with a modern one of the same size, which keeps the work simple.</p>

<h2>Get a quote</h2>
<p>Send us a photo of the roof and the room, plus a rough idea of size, and we'll give you a free quote.</p>
"""
  },
]

# ---------------------------------------------------------------- town pages (local search and AI answers)
# Each town gets its own page at /double-glazing-<slug>/ with content written for that town.
TOWNS = [
  {"slug": "romford", "name": "Romford", "region": "east-london",
   "places": ["Romford town centre", "Gidea Park", "Collier Row", "Harold Wood", "Harold Hill", "Hornchurch", "Upminster", "Elm Park", "Rush Green", "Chadwell Heath"],
   "postcodes": ["RM1", "RM2", "RM3", "RM5", "RM7", "RM11", "RM12", "RM14"],
   "lead": "Need a door or window repair in Romford? We fix dropped doors, faulty locks and worn hinges, replace misted glass and fit new windows and doors. For high-level glass replacement in Romford, send a photo taken from a safe spot at ground level so we can assess access before quoting.",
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
   "homes": "Homes here range from large Edwardian and 1930s houses to modern flats. Bigger homes often want aluminium bifold or sliding doors to the garden and slim aluminium windows, while older double glazing in the area often just needs new sealed glass units or hinge repairs. Parts of Wanstead and Woodford are conservation areas, so we can advise on window styles that suit the street."},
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
]


POSTS += [
  {
    "slug": "misted-glass-replacement-cost-london", "cat": "Prices",
    "title": "How much does misted glass replacement cost in London?", "seo_title": "Misted Glass Replacement Cost London (2026) | Sam Double Glazing Ltd",
    "h1": "How much does it cost to replace misted double glazing in London?",
    "desc": "Misted double glazing replacement prices in London: small standard units from £100 fitted, small toughened units from £140, bigger units priced by size. What affects the price and how long it takes.",
    "img": "card-misted-glass", "alt": "Misted window before and the same window clear after the sealed glass units were replaced", "mins": 3,
    "body": """
<p><strong>Short answer:</strong> with us, a small standard double glazed unit (about 300 × 300mm) starts at <strong>£100 fitted</strong>, and a small toughened unit starts at <strong>£140</strong>. Bigger units are priced by size. Send a photo on WhatsApp and we will give you a price, usually within the hour.</p>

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
    "img": "card-upvc-windows", "alt": "White uPVC windows and back door", "mins": 4,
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
