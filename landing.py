"""Local landing pages (repairs, emergency glazier, misted glass, cat flaps).

Each entry becomes one page, built by build_landings() in build.py.
In the HTML strings: {R} = path back to the site root, {TEL} = phone link, {PHONE} = phone as shown.
Only facts confirmed by the business are used here. Do not add prices, job locations or services that are not confirmed.
"""

LANDINGS = [
  # ------------------------------------------------------------------ New uPVC windows in Ilford
  {
    "path": "upvc-windows-ilford/",
    "need": "install",
    "crumbs": [("Double glazing Ilford", "double-glazing-ilford/"), ("New uPVC windows", None)],
    "title": "New uPVC Windows Ilford | Supplied & Fitted",
    "desc": "New uPVC windows supplied and fitted in Ilford by a local company. Free survey, made to measure, 10-year guarantee on frames and glass. 07399 331633.",
    "h1": "New uPVC windows in Ilford, supplied and fitted",
    "lead": "We measure, supply and fit new uPVC windows in Ilford, from one bedroom window to the whole house. We are based on Thornton Road, IG1, and the survey and written quote are free.",
    "speed": ["<b>Free home survey</b>, usually the next day",
              "<b>10-year guarantee</b> on frames and glass, 5 years on locking mechanisms",
              "<b>Old windows removed</b> and taken away"],
    "img": "work-rosewood-window", "alt": "New rosewood uPVC window with a top opener, fitted by Sam Double Glazing Ltd",
    "img_caption": "One of our jobs: a rosewood uPVC window with a trickle vent.",
    "wa": "Hi Sam, I'd like a quote for new uPVC windows in Ilford. Number of windows: ____. My postcode is ____. I'll attach photos.",
    "service_name": "New uPVC windows in Ilford", "service_type": "uPVC window supply and installation",
    "areas": ["Ilford", "Seven Kings", "Goodmayes", "Gants Hill", "Newbury Park", "Barkingside", "Redbridge"],
    "sections": """
<h2>Who fits new uPVC windows in Ilford?</h2>
<p>Sam Double Glazing Ltd supplies and fits made-to-measure uPVC windows across Ilford, Seven Kings, Goodmayes, Gants Hill, Newbury Park and Barkingside. We are open 7 days, 7am to 10pm. We measure every opening before anything is ordered, take out the old windows and fit the new ones.</p>
<h2>Choose your windows</h2>
<ul class="ticks">
 <li><strong>Styles:</strong> casement, bay and <a href="{R}services/tilt-and-turn-windows/">tilt and turn</a> windows</li>
 <li><strong>Colours:</strong> white, anthracite grey, black, golden oak and rosewood</li>
 <li><strong>Glass:</strong> clear or frosted, with Georgian bars if you want them</li>
 <li><strong>Double or triple glazing:</strong> triple glazing costs about 15 to 20% more</li>
 <li><strong>Security:</strong> multi-point locking, and child-safe restrictors</li>
 <li><strong>Fresh air:</strong> <a href="{R}trickle-vent-fitting/">trickle vents</a>, so the room can air with the window shut</li>
</ul>
<p>Want to see it first? <a href="{R}design-your-window/">Design your window in 3D</a> and send us the picture for a price.</p>
<h2>Which windows suit your home?</h2>
<div class="ptable"><table><thead><tr><th>Your home</th><th>What often works</th><th>What we check</th></tr></thead><tbody>
<tr><td>Victorian or Edwardian terrace</td><td>A ground-floor bay, with tall, narrow windows upstairs</td><td>Each bay section and opening is measured separately</td></tr>
<tr><td>1930s semi</td><td>Casement windows with top openers in the bay</td><td>Bay shape, and frame lines that match the rest of the house</td></tr>
<tr><td>Flat</td><td>Tilt and turn windows, which can be cleaned from inside</td><td>Your lease or freeholder may need to agree first</td></tr>
<tr><td>Garage or extension</td><td>A new window made to fit a new opening</td><td>We measure when the brickwork is ready</td></tr>
</tbody></table></div>
<h2>How much do new uPVC windows cost in Ilford?</h2>
<p>There is no single price, because every window is made to measure. These things change it most:</p>
<ul>
 <li>the size, and how many parts open</li>
 <li>the colour you choose</li>
 <li>frosted, toughened or triple glazed glass</li>
 <li>a bay, or an upstairs window that is hard to reach</li>
 <li>how many windows you have done together</li>
</ul>
<p>Send photos and rough sizes on WhatsApp for an estimate. After the free survey you get a written quote, valid for 30 days. We are not VAT registered, so no VAT is added.</p>
<h2>From photo to fitted</h2>
<ol>
 <li><strong>Send photos and your postcode.</strong> We reply with an estimate.</li>
 <li><strong>Free survey.</strong> We visit, usually the next day, measure every opening and agree the style, colour and glass.</li>
 <li><strong>Written quote.</strong> Over £250, we need a 50% deposit when you order.</li>
 <li><strong>Your windows are made to measure.</strong> We confirm the lead time with your quote.</li>
 <li><strong>We fit them.</strong> A single window takes a few hours. A typical house often takes one to two days.</li>
</ol>
<h2>FENSA and Building Regulations</h2>
<p>Replacement windows must meet Building Regulations. We are not FENSA registered ourselves. On supply-and-fit window replacements, the FENSA certificate comes through our registered partner, where applicable. Our <a href="{R}blog/do-i-need-a-fensa-certificate/">FENSA guide</a> explains when you need one.</p>
<h2>You may not need new windows</h2>
<p>If the frame is straight and solid and only the glass has misted, we can <a href="{R}misted-double-glazing-repairs-ilford/">change the glass and keep the frame</a> for £100 to £250 per window unit. Stiff hinges, handles and locks can be <a href="{R}double-glazing-repairs-ilford/">repaired</a> too. We will tell you if a repair makes more sense.</p>
""",
    "ba_titles": ["Garage door bricked up with a new window", "Garage door replaced"],
    "ba_h2": "New windows we have fitted", "ba_note": "Real jobs, photographed before and after.",
    "gallery": ["work-white-windows-back-door", "work-back-door-windows", "work-rosewood-window"],
    "area_h2": "New windows near you",
    "area_text": "We fit new windows across Ilford and nearby: <a href=\"{R}double-glazing-gants-hill-barkingside/\">Gants Hill and Barkingside</a>, <a href=\"{R}double-glazing-chadwell-heath-goodmayes/\">Goodmayes and Chadwell Heath</a>, <a href=\"{R}double-glazing-woodford-wanstead/\">Wanstead and Woodford</a>, <a href=\"{R}double-glazing-barking-dagenham/\">Barking and Dagenham</a> and <a href=\"{R}double-glazing-romford/\">Romford</a>. For doors, bifolds and everything else, see <a href=\"{R}double-glazing-ilford/\">double glazing in Ilford</a>.",
    "postcodes": ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6", "RM6", "E11", "E12"],
    "faq_h2": "Questions about new uPVC windows",
    "faqs": [
      ("Can you replace just one window?", "Yes. In Ilford we fit single windows as well as whole houses."),
      ("Can I have a different colour inside and outside?", "Often, yes. It depends on the colour, so tell us what you have in mind and we will confirm it with your quote."),
      ("Do new windows need trickle vents?", "In many homes, yes. If your old windows have vents, the new ones normally need them too. We go through this at the survey."),
      ("Do I need planning permission?", "Like-for-like windows in a house do not normally need it. Flats, listed buildings and conservation areas can be different, so check with Redbridge Council or your freeholder first."),
      ("What guarantee do I get?", "10 years on frames, 10 years on glass and 5 years on locking mechanisms. We also hold public liability insurance."),
    ],
    "side": {"title": "Our guarantee", "items": ["Frames – 10 years", "Glass – 10 years", "Locking mechanisms – 5 years", "Public liability insured", "Free survey and written quote"]},
    "related": [("Double glazing in Ilford", "double-glazing-ilford/"), ("uPVC windows across London", "services/upvc-windows/"), ("Aluminium windows", "services/aluminium-windows/"),
                ("Design your window in 3D", "design-your-window/"), ("Recent work", "our-work/")],
  },
  # ------------------------------------------------------------------ Glazier in London
  {
    "path": "glazier-london/",
    "need": "glass",
    "crumbs": [("Services", "services/"), ("Glazier in London", None)],
    "title": "Glazier in London | Window & Door Glass Replaced",
    "desc": "Glazier covering all of London. Broken, misted and toughened glass replaced in windows and doors. No call-out charge. Photo estimate in 1 hour.",
    "h1": "Glazier for windows and doors across London",
    "lead": "Broken, misted or cracked glass replaced in your existing frame. WhatsApp a photo and get an estimate within 1 hour, 7am to 10pm, 7 days a week.",
    "speed": ["<b>No call-out charge</b> and a free quote",
              "<b>Broken glass measured the same day</b>, standard units usually fitted the next day",
              "<b>Any London address</b>, even for a single unit"],
    "img": "card-misted-glass-panes", "tall": True, "alt": "Four misted panes in one window before, and the same window clear after we replaced the glass units",
    "video": {"src": "videos/broken-door-glass-replaced-v2.mp4", "poster": "broken-door-glass-video-poster", "duration": "PT34S", "title": "See a real job: broken door glass replaced", "caption": "One of our jobs from start to finish: the broken back door glass, the new sealed unit being fitted (sped up), and the finished door."},
    "wa": "Hi Sam, I need a glazier. The glass is in a window / door. My postcode is ____. I'll attach a photo.",
    "service_name": "Glazier in London", "service_type": "Window and door glass replacement",
    "areas": ["London", "East London", "North London", "South London", "West London", "Central London", "Ilford", "Romford"],
    "sections": """
<h2>Glass we replace</h2>
<ul class="ticks">
 <li><a href="{R}services/misted-glass-replacement/">Misted or blown double glazed units</a>, keeping your frame</li>
 <li><a href="{R}services/emergency-glass-replacement/">Broken or cracked window glass</a>, with same-day board-up if your home can't be left as it is</li>
 <li><a href="{R}services/door-glass-replacement/">Door glass</a> in front, back, French, patio and bifold doors</li>
 <li><a href="{R}services/toughened-safety-glass/">Toughened and laminated safety glass</a></li>
 <li>Obscure (frosted) glass for bathrooms and front doors</li>
 <li><a href="{R}services/conservatories/">Conservatory glass</a></li>
 <li><a href="{R}services/cat-flap-in-glass/">Cat flaps fitted into glass</a></li>
</ul>
<p>We fit glass. We don't sell cut-to-size glass or units without fitting, and we do not replace shopfront glass.</p>
<h2>What a glazier costs in London</h2>
<p>These are guide prices, supplied and fitted.</p>
<div class="ptable"><table><thead><tr><th>Job</th><th>Guide price, fitted</th></tr></thead><tbody>
<tr><td>Misted or broken window glass unit</td><td>£100 to £250</td></tr>
<tr><td>Small toughened window unit</td><td>From £140</td></tr>
<tr><td>Toughened glass for a uPVC door (standard size)</td><td>£250 to £350</td></tr>
<tr><td>Bifold door glass (per panel)</td><td>£250 to £350</td></tr>
<tr><td>Sliding door glass</td><td>£250 to £450</td></tr>
</tbody></table></div>
<p>The price depends on size, glass type and access, so send a photo for an exact quote. Repairs up to £250 need no deposit and are paid on completion. Over £250, a 50% deposit is needed. You can pay by cash, card or bank transfer. The full list is on our <a href="{R}repair-prices/">repair price guide</a>.</p>
<h2>How it works</h2>
<ol>
 <li><strong>Send a photo and your postcode</strong> on WhatsApp, or call.</li>
 <li><strong>Get an estimate within 1 hour,</strong> 7am to 10pm. Broken glass is usually measured the same day.</li>
 <li><strong>We fit the new glass.</strong> It is made to measure, and we take the old glass away. Toughened glass usually takes 3 to 4 days, with a faster option on request.</li>
</ol>
<h2>New glass or a whole new window?</h2>
<p>If the frame is straight and solid, only the glass needs changing, and that costs far less than a new window. If the frame is cracked or warped, new glass will not cure it, and we will tell you so and price a <a href="{R}services/new-windows-doors/">new window or door</a> instead. Our <a href="{R}blog/misted-glass-replacement-cost-london/">glass cost guide</a> has more examples.</p>
""",
    "ba_titles": ["Misted top and bottom panes replaced", "Fogged bedroom window cleared", "Misted top pane replaced, obscure glass kept", "Garage door bricked up with a new window",
                  "Old opening fitted with new French doors", "Old wooden front door replaced"],
    "ba_h2": "Before and after: our glass, window and door work", "ba_note": "Real jobs, photographed before and after.",
    "gallery": ["work-rosewood-french-doors", "work-white-french-doors-fitted", "work-rosewood-window", "work-white-windows-back-door", "ba-garage-conversion-after", "roof-lantern-video-poster"],
    "reviews": [3, 0, 2],
    "area_h2": "Where we work",
    "area_text": "We are based on Thornton Road in Ilford and cover <a href=\"{R}areas/\">all of London</a>. East London is closest to us: <a href=\"{R}broken-glass-replacement-ilford/\">Ilford</a>, <a href=\"{R}double-glazing-repairs-romford/\">Romford</a>, <a href=\"{R}double-glazing-barking-dagenham/\">Barking and Dagenham</a>, <a href=\"{R}double-glazing-walthamstow/\">Walthamstow</a>, <a href=\"{R}double-glazing-stratford-newham/\">Stratford</a> and <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a>. Broken glass today? See our <a href=\"{R}emergency-glazier-east-london/\">emergency glazier in East London</a> page.",
    "postcodes": ["IG1", "IG11", "RM1", "RM8", "E4", "E6", "E7", "E11", "E15", "E17", "E18"],
    "faq_h2": "Glazier questions",
    "faqs": [
      ("Can you replace just the glass, not the whole window?", "Yes. If the frame is sound, we replace only the sealed glass unit, which costs far less than a new window."),
      ("Are you a 24-hour glazier?", "No. We answer calls and WhatsApp 7am to 10pm, 7 days a week, and messages sent later are answered by 8am. If your home can't be left open, we can board it up the same day."),
      ("Is there a call-out charge?", "No. Quotes are free."),
      ("Do you cut glass to size?", "No. We supply and fit glass in your windows and doors."),
      ("What guarantee do I get?", "Replacement glass is guaranteed for 10 years, and we are fully insured."),
    ],
    "related": [("Emergency glazier East London", "emergency-glazier-east-london/"), ("Misted glass replacement", "services/misted-glass-replacement/"),
                ("uPVC window repairs", "services/upvc-window-repairs/"), ("Repair price guide", "repair-prices/"), ("Window taken out for a sofa delivery", "sofa-wont-fit-through-door/")],
  },
  # ------------------------------------------------------------------ 1. Double glazing repairs Ilford
  {
    "path": "double-glazing-repairs-ilford/",
    "need": "repair",
    "crumbs": [("Areas", "areas/"), ("Double glazing Ilford", "double-glazing-ilford/"), ("Double glazing repairs Ilford", None)],
    "title": "Double Glazing Repairs Ilford | Window & Door Repairs",
    "desc": "Ilford-based double glazing repairs: misted glass, hinges, locks, handles and dropped doors fixed. Free quotes, open 7 days 7am-10pm. Call 07399 331633.",
    "h1": "Double glazing repairs in Ilford",
    "lead": "We are an Ilford firm, based on Thornton Road in IG1, and most of our week is spent repairing windows and doors within a few miles of home. If a window has misted up, a hinge has gone or a door will not lock, we can usually fix the part that has failed and leave the rest of the window or door exactly as it is.",
    "speed": ["<b>Free quote and no call-out charge</b> anywhere in IG1 to IG6",
              "<b>Open 7 days, 7am to 10pm</b> for calls, visits and repairs",
              "<b>Send a photo on WhatsApp</b> and we can often price it without a visit"],
    "img": "card-window-hinge-top", "tall": True, "alt": "Worn top hinge on a uPVC window before, and the new hinge we fitted after",
    "wa": "Hi Sam, I need a window or door repair in Ilford. My postcode is ____. The problem is ____. I'll attach a photo.",
    "service_name": "Double glazing repairs in Ilford", "service_type": "Double glazing repair",
    "areas": ["Ilford", "Seven Kings", "Goodmayes", "Gants Hill", "Newbury Park", "Barkingside", "Clayhall", "Cranbrook", "Loxford"],
    "sections": """
<h2>Window and door repairs we carry out in Ilford</h2>
<p>These are the jobs Ilford customers call us about most. Each one links to a page that explains the repair in more detail.</p>
<ul class="ticks">
 <li><a href="{R}misted-double-glazing-repairs-ilford/">Misted and blown double glazing</a>: the failed sealed glass unit is replaced and the frame stays.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinges</a>: windows that drop, stick, will not pull in tight or swing open in the wind.</li>
 <li><a href="{R}services/window-handle-lock-repair/">Window handles and locks</a>: handles that spin or snap, lost keys, and windows stuck shut.</li>
 <li><a href="{R}services/upvc-door-repairs/">uPVC door repairs</a>: dropped doors that catch on the sill, doors you have to lift to lock, floppy handles.</li>
 <li><a href="{R}services/door-lock-repair/">Door locks and multi-point mechanisms</a>: gearboxes, cylinders and handles replaced.</li>
 <li><a href="{R}services/draughty-window-seal-replacement/">Draughty windows and worn seals</a>: new rubber seals and an adjustment so the window closes firmly.</li>
 <li><a href="{R}services/patio-door-repair/">Patio and French doors</a>: broken or misted glass, and French doors that will not lock.</li>
 <li><a href="{R}broken-glass-replacement-ilford/">Broken or cracked glass</a>, including <a href="{R}services/toughened-safety-glass/">toughened safety glass</a> for doors and low windows.</li>
</ul>
<h2>Repair or replace? How we decide</h2>
<p>Much of the double glazing in Ilford is now 15 to 30 years old, fitted when the terraces around Seven Kings and Goodmayes and the 1930s semis in Gants Hill, Clayhall and Newbury Park had their original windows changed for uPVC. Frames of that age are usually still sound. What wears out is the glass seal, the hinges and the locking gear, and all of those can be replaced on their own.</p>
<p>So we look at the frame first. If it is straight, solid and not discoloured or cracked, a repair is nearly always the better buy, and we will tell you so. If the frame itself is warped or damaged, or parts for it are no longer made, we will say that too and price a <a href="{R}double-glazing-ilford/">new window or door</a> for you instead. You get the same answer either way: what is wrong, what it needs, and what it costs.</p>
<h2>How a repair works</h2>
<ol>
 <li><strong>Send a photo.</strong> WhatsApp a picture of the whole window or door and a close-up of the problem, with your postcode. Many repairs can be priced from this alone.</li>
 <li><strong>Free visit if needed.</strong> Being local, we can usually call round the next day to measure glass or check which hinge or lock you have. There is no call-out charge.</li>
 <li><strong>Fixed quote.</strong> You get the price before any work starts. See our <a href="{R}repair-prices/">repair price guide</a> for typical costs.</li>
 <li><strong>Repair.</strong> Hinges, handles and many lock mechanisms are fitted in one visit. Glass units are made to measure first and then fitted in a single visit.</li>
</ol>
<h2>How quickly can it be done?</h2>
<p>For broken glass we measure the same day and normally fit a standard double glazed unit the next day. Toughened safety glass has to be made to size and takes about 3 to 4 days. If the house is not secure in the meantime, we board it up the same day. More on that on our <a href="{R}emergency-glazier-east-london/">emergency glazier</a> page.</p>
<h2>Guarantee and insurance</h2>
<p>Replacement glass is guaranteed for 10 years. Other parts we fit during a repair, such as hinges, handles, locks and gearboxes, are guaranteed for 5 years. We carry public liability insurance, and Sam Double Glazing Ltd is a registered company (no. 16634728), so you have a proper invoice and a name to come back to.</p>
""",
    "ba": "window-door-repairs", "ba_note": "These photos are examples of our repair work. We do not publish customers' addresses.",
    "reviews": [1, 0],
    "area_h2": "Areas and postcodes we cover around Ilford",
    "area_text": "Ilford town centre, Seven Kings, Goodmayes, Gants Hill, Newbury Park, Barkingside, Clayhall, Cranbrook and Loxford. Just outside Ilford we also cover <a href=\"{R}double-glazing-chadwell-heath-goodmayes/\">Chadwell Heath</a>, <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a>, <a href=\"{R}double-glazing-barking-dagenham/\">Barking</a> and <a href=\"{R}double-glazing-repairs-romford/\">Romford</a>.",
    "postcodes": ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6"],
    "faq_h2": "Double glazing repair questions from Ilford customers",
    "faqs": [
      ("How much do double glazing repairs cost in Ilford?", "It depends on the part and the size. Our <a href=\"{R}repair-prices/\">repair price guide</a> lists typical fitted prices for glass units, hinges, handles and lock mechanisms. Quotes are free and there is no call-out charge in Ilford."),
      ("Is it worth repairing 20-year-old double glazing?", "Usually, yes. If the uPVC or aluminium frames are still straight and solid, new glass units, hinges and locks will give the windows many more years for much less than replacing them. If the frames have failed, we will tell you honestly and quote for new ones."),
      ("Can you repair windows that another company fitted?", "Yes. We repair most uPVC and aluminium windows and doors, whoever installed them. A photo of the hinge, handle or lock helps us bring the right part."),
      ("How soon can you come out?", "We are based in Ilford and open 7 days a week from 7am to 10pm. For most repairs we can visit the next day, and broken glass is measured the same day."),
      ("Do I have to be at home for the quote?", "Not always. For many repairs a few clear photos and your postcode are enough for a price. We need access only when glass has to be measured or the fault has to be checked in person."),
      ("Do you work for landlords and letting agents in Ilford?", "Yes. We deal with tenants directly, price from photos and send before and after pictures with the invoice. See our page for <a href=\"{R}landlords-letting-agents/\">landlords and letting agents</a>."),
    ],
    "related": [("Double glazing in Ilford (new windows and doors)", "double-glazing-ilford/"), ("Misted double glazing repairs in Ilford", "misted-double-glazing-repairs-ilford/"),
                ("Double glazing repairs in Romford", "double-glazing-repairs-romford/"), ("All window and door repairs", "services/window-door-repairs/")],
  },

  # ------------------------------------------------------------------ 2. Double glazing repairs Romford
  {
    "path": "double-glazing-repairs-romford/",
    "need": "repair",
    "crumbs": [("Areas", "areas/"), ("Double glazing Romford", "double-glazing-romford/"), ("Double glazing repairs Romford", None)],
    "title": "Double Glazing Repairs Romford | Window & Door Repairs",
    "desc": "Window and door repairs in Romford (RM1-RM7): misted units, locks, hinges, handles, dropped doors. Free quote, open 7 days. Call 07399 331633.",
    "h1": "Double glazing repairs in Romford",
    "lead": "Window that will not close, door that needs a shoulder to lock, or glass that has gone cloudy? We repair uPVC and aluminium windows and doors across Romford and the rest of Havering from our base in Ilford, a short drive along the A12.",
    "speed": ["<b>No call-out charge in Romford</b> and the quote is free",
              "<b>Open 7 days, 7am to 10pm</b>, including evenings and Sundays",
              "<b>WhatsApp a photo</b> for a price, often without a visit"],
    "img": "card-misted-glass-panes", "tall": True, "alt": "Four misted double glazed panes before, and the same window clear after we replaced the glass units",
    "wa": "Hi Sam, I need a window or door repair in Romford. My postcode is ____. The problem is ____. I'll attach a photo.",
    "service_name": "Double glazing repairs in Romford", "service_type": "Double glazing repair",
    "areas": ["Romford", "Collier Row", "Gidea Park", "Harold Wood", "Harold Hill", "Rush Green", "Rise Park", "Hornchurch", "Rainham"],
    "sections": """
<h2>uPVC window repairs in Romford</h2>
<p>Most window faults come down to one of four things, and none of them needs a new window:</p>
<ul class="ticks">
 <li><strong>Misted glass.</strong> Moisture between the panes means the sealed unit has failed. We fit a <a href="{R}services/misted-glass-replacement/">new glass unit</a> into the frame you already have.</li>
 <li><strong>Worn hinges.</strong> The window drops, scrapes the frame or leaves a gap on the hinge side. <a href="{R}services/window-hinge-repair/">New hinges</a> put it back in line.</li>
 <li><strong>Handles and locking gear.</strong> The handle spins, snaps or will not turn. We replace the <a href="{R}services/window-handle-lock-repair/">handle or the mechanism</a> inside the window.</li>
 <li><strong>Tired seals.</strong> A whistle or a draught from a closed window is usually a flattened rubber seal, which we <a href="{R}services/draughty-window-seal-replacement/">replace</a>.</li>
</ul>
<h2>uPVC door repairs in Romford</h2>
<p>Back doors and front doors take more punishment than windows. The usual pattern is a door that has dropped a few millimetres on the lock side, so it catches the sill and the hooks no longer meet the keeps. People then lift the handle harder, and that is what breaks the gearbox. We realign the door first and only then replace whatever has been damaged. Read more on our <a href="{R}services/upvc-door-repairs/">uPVC door repairs</a> and <a href="{R}services/door-lock-repair/">door lock repair</a> pages. Broken patio door glass and French doors that will not lock are covered on the <a href="{R}services/patio-door-repair/">patio and French door repair</a> page.</p>
<h2>What Romford homes tend to need</h2>
<p>Collier Row, Rise Park and Harold Wood are mostly 1930s semis and post-war houses, and Harold Hill is a large post-war estate. A great many of these homes are on double glazing that is 15 to 25 years old, which is exactly the age when sealed units start to mist and friction hinges wear out. The frames have generally lasted well, so repairs make sense.</p>
<p>In Gidea Park there are older Edwardian and garden-suburb houses, some inside the conservation area, with leaded or Georgian-bar glass. We can match those patterns when a unit is replaced. Send a close-up of the design with your first photo so we can quote for the right glass.</p>
<h2>Booking a repair</h2>
<p>Send a photo and your postcode on WhatsApp, or call. If we can price from the photo, you get a fixed quote straight away. If glass needs measuring or we need to see which lock you have, we arrange a free visit, usually for the next day. Hinges, handles and many locks are sorted in one visit. Glass is made to measure and fitted once it arrives: standard units normally the day after measuring, toughened safety glass in about 3 to 4 days.</p>
<p>If a window or door has been smashed and the house is not secure, we board it up the same day. See our <a href="{R}emergency-glazier-east-london/">emergency glazier</a> page.</p>
<h2>Guarantee</h2>
<p>New glass units carry a 10-year guarantee. Hinges, handles, locks and other parts fitted during a repair carry 5 years. We are public liability insured, and you receive a written invoice for every job.</p>
""",
    "ba": "misted-glass-replacement", "ba_note": "Examples of glass units we have replaced. These photos show our work across London and Essex, not necessarily in Romford.",
    "area_h2": "Romford areas and postcodes we cover",
    "area_text": "Romford town centre, Collier Row, Rise Park, Gidea Park, Harold Wood, Harold Hill and Rush Green, plus the rest of Havering: <a href=\"{R}double-glazing-hornchurch/\">Hornchurch</a>, <a href=\"{R}double-glazing-upminster/\">Upminster</a>, Elm Park and Rainham. For new windows and doors, see <a href=\"{R}double-glazing-romford/\">double glazing in Romford</a>.",
    "postcodes": ["RM1", "RM2", "RM3", "RM4", "RM5", "RM6", "RM7", "RM11", "RM12", "RM13", "RM14"],
    "faq_h2": "Romford window and door repair questions",
    "faqs": [
      ("Do you charge to come out to Romford?", "No. There is no call-out charge for Romford, Collier Row, Gidea Park, Harold Wood or anywhere else in Havering, and quotes are free."),
      ("Can misted double glazing be repaired without a new window?", "Yes. We replace only the sealed glass unit and keep your frame, as long as the frame is sound. It costs far less than a new window and is fitted in one visit once the unit is made."),
      ("My back door has dropped and will not lock. Can you fix it?", "In most cases, yes. We realign and re-pack the door so the locking points line up again, then check the mechanism. Only parts that have actually failed are replaced."),
      ("How long do repairs take?", "Hinges, handles and many lock mechanisms are done in a single visit. Glass is measured first: a standard unit is normally fitted the next day and toughened glass takes about 3 to 4 days to make."),
      ("Can you match leaded or Georgian-bar glass in Gidea Park?", "Yes, we quote these individually. Send a photo of the whole window and a close-up of the pattern so the new unit can be made to match."),
      ("What are your hours?", "We are open 7 days a week, 7am to 10pm. WhatsApp photos sent later than that are answered by 8am."),
    ],
    "related": [("Double glazing in Romford (new windows and doors)", "double-glazing-romford/"), ("Double glazing repairs in Ilford", "double-glazing-repairs-ilford/"),
                ("Window repairs in Dagenham", "window-repairs-dagenham/"), ("Repair price guide", "repair-prices/")],
  },

  # ------------------------------------------------------------------ 3. Emergency glazier East London
  {
    "path": "emergency-glazier-east-london/",
    "need": "glass",
    "crumbs": [("Areas", "areas/"), ("East London", "areas/east-london/"), ("Emergency glazier East London", None)],
    "title": "Emergency Glazier East London | Same-Day Board-Up",
    "desc": "Broken window in Ilford, Romford, Barking or Walthamstow? Same-day board-up and measure, new glass fitted next day. Open 7 days 7am-10pm. Call 07399 331633.",
    "h1": "Emergency glazier in East London",
    "lead": "Smashed window, cracked door glass or a break-in? Call us now. Our glaziers board the opening up the same day so your home is secure, measure the glass while we are there, and fit the new unit the next day in most cases.",
    "speed": ["<b>Same-day board-up</b> across East London",
              "<b>Measured the same day</b>, standard glass fitted the next day",
              "<b>Open 7 days, 7am to 10pm.</b> We are not a 24-hour service"],
    "img": "toughened-glass-before-after", "tall": True, "alt": "Shattered toughened glass in a top-opening window before, and the same window with new clear glass after",
    "call_first": True,
    "wa": "Hi Sam, I have broken glass and need it made safe. My postcode is ____. I'll attach a photo.",
    "service_name": "Emergency glazier in East London", "service_type": "Emergency glazing and board-up",
    "areas": ["Ilford", "Romford", "Barking", "Dagenham", "Walthamstow", "Leyton", "Leytonstone", "Stratford", "East Ham", "Forest Gate", "Woodford", "Wanstead", "Chingford", "Hornchurch"],
    "sections": """
<h2>What happens when you call our emergency glaziers</h2>
<ol>
 <li><strong>Call or WhatsApp a photo.</strong> Tell us your postcode, which window or door it is, and whether the house can be locked. We tell you when we can be there.</li>
 <li><strong>Made safe the same day.</strong> We clear the broken glass and board up the opening so it is weathertight and secure.</li>
 <li><strong>Measured on the same visit.</strong> We measure the unit and check what type of glass it needs, so nothing has to wait for a second survey.</li>
 <li><strong>New glass fitted.</strong> A standard double glazed unit is normally fitted the next day. Toughened safety glass has to be made to size and takes about 3 to 4 days. If you need toughened glass sooner, a next-day option is available at 20% extra.</li>
</ol>
<h2>Our hours, plainly</h2>
<p>We answer the phone and attend emergencies from 7am to 10pm, seven days a week. We are not a 24-hour glazier and will not pretend to be. If glass breaks overnight, send a WhatsApp photo with your postcode: late messages are answered by 8am.</p>
<h2>Emergency glass we replace</h2>
<ul class="ticks">
 <li>Smashed or cracked double glazed units in uPVC and aluminium windows</li>
 <li>Glass in back doors, front doors, French doors, patio doors and bi-fold doors</li>
 <li><a href="{R}services/toughened-safety-glass/">Toughened and laminated safety glass</a> for doors, side panels and low-level windows</li>
 <li>Obscure (frosted) glass for bathrooms and front doors</li>
 <li>Conservatory glass</li>
 <li>Windows and doors damaged in a break-in. We also repair damaged <a href="{R}services/upvc-door-repairs/">doors</a> and <a href="{R}services/door-lock-repair/">locks</a></li>
</ul>
<p>We work on houses, flats and rented homes. We do not replace shopfront glass.</p>
<h2>While you wait for the glazier</h2>
<p>Keep children and pets out of the room. Do not pull loose pieces out of the frame, because that is how most cuts happen. If the glass is cracked but still in place, a strip of wide tape across the crack will help hold it. After a break-in, report it to the police and note the crime reference number before anything is cleared up, as your insurer will ask for it. Our guide to <a href="{R}blog/broken-window-glass-what-to-do/">what to do in the first hour</a> covers this step by step.</p>
<h2>Insurance claims</h2>
<p>Many home insurance policies cover accidental glass breakage and break-in damage. We give you a written quote before the work and an invoice afterwards, both of which you can send to your insurer.</p>
<h2>What it costs</h2>
<p>There is no call-out charge and the quote is free. The price depends on the size and type of glass, which we confirm when we measure. Typical glass prices are on our <a href="{R}repair-prices/">repair price guide</a>. Replacement glass is guaranteed for 10 years, and we are public liability insured.</p>
""",
    "ba": "emergency-glass-replacement", "ba_note": "One of our broken-glass jobs, before and after.",
    "reviews": [2],
    "area_h2": "East London areas our emergency glaziers cover",
    "area_text": "<a href=\"{R}double-glazing-repairs-ilford/\">Ilford</a>, <a href=\"{R}double-glazing-repairs-romford/\">Romford</a>, <a href=\"{R}double-glazing-barking-dagenham/\">Barking</a> and <a href=\"{R}window-repairs-dagenham/\">Dagenham</a>, <a href=\"{R}double-glazing-walthamstow/\">Walthamstow</a>, <a href=\"{R}double-glazing-leyton-leytonstone/\">Leyton and Leytonstone</a>, <a href=\"{R}double-glazing-stratford-newham/\">Stratford and Newham</a>, <a href=\"{R}double-glazing-east-ham-manor-park/\">East Ham and Manor Park</a>, <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a>, <a href=\"{R}double-glazing-chingford/\">Chingford</a> and <a href=\"{R}double-glazing-hornchurch/\">Hornchurch</a>. Further out? We replace broken glass across the rest of London too: see <a href=\"{R}services/emergency-glass-replacement/\">emergency glazier London</a>.",
    "postcodes": ["IG1", "IG2", "IG3", "IG6", "IG11", "RM1", "RM6", "RM8", "RM9", "RM10", "E4", "E6", "E7", "E10", "E11", "E12", "E13", "E15", "E17", "E18"],
    "faq_h2": "Emergency glazier questions",
    "faqs": [
      ("Are you a 24-hour emergency glazier?", "No. We are open 7 days a week from 7am to 10pm. WhatsApp messages sent overnight are answered by 8am."),
      ("Can you board up a broken window today?", "Yes. If you call during our opening hours we board up the same day across East London, so the property is secure until the new glass is fitted."),
      ("How fast can the glass be replaced?", "We measure on the same visit as the board-up. A standard double glazed unit is normally fitted the next day. Toughened glass takes about 3 to 4 days, or next day for 20% extra."),
      ("Is there a call-out charge?", "No. There is no call-out charge and the quote is free. You pay only for the work you agree to."),
      ("Will my insurance pay for it?", "Many policies cover accidental breakage and break-in damage, but check yours. We provide a written quote and an invoice for your insurer."),
      ("Do I need toughened glass?", "Glass in doors, next to doors and close to the floor has to be safety glass. We check when we measure and tell you which type your opening needs."),
    ],
    "related": [("Emergency glazier London: broken glass replacement", "services/emergency-glass-replacement/"), ("Toughened and safety glass", "services/toughened-safety-glass/"),
                ("Double glazed glass replacement", "services/double-glazed-glass-replacement/"), ("What to do in the first hour", "blog/broken-window-glass-what-to-do/")],
  },

  # ------------------------------------------------------------------ Broken glass replacement Ilford
  {
    "path": "broken-glass-replacement-ilford/",
    "need": "glass",
    "crumbs": [("Areas", "areas/"), ("Double glazing Ilford", "double-glazing-ilford/"), ("Broken glass replacement Ilford", None)],
    "title": "Broken Glass Replacement Ilford | Local Window Glazier",
    "desc": "Broken window or door glass in Ilford? Local glazier: boarded up and measured the same day, standard glass usually fitted next day. Call 07399 331633.",
    "h1": "Broken glass replacement in Ilford",
    "lead": "Cracked or smashed window or door glass in Ilford? We are a local glazier based in IG1. We make the opening safe and measure it the same day, then fit new glass into your existing frame, usually the next day for a standard double glazed unit.",
    "speed": ["<b>Boarded up and measured the same day</b>",
              "<b>Standard double glazed units usually fitted the next day</b>",
              "<b>No call-out charge</b>, and a 10-year guarantee on the new glass"],
    "img": "ba-toughened-window-before", "alt": "Shattered glass in a top-opening window, before we replaced the unit",
    "call_first": True,
    "wa": "Hi Sam, I have broken glass in Ilford. My postcode is ____. It is a window / door. I'll attach a photo.",
    "service_name": "Broken glass replacement in Ilford", "service_type": "Broken window and door glass replacement",
    "areas": ["Ilford", "Seven Kings", "Goodmayes", "Gants Hill", "Newbury Park", "Barkingside", "Clayhall", "Cranbrook", "Loxford"],
    "sections": """
<h2>Can you replace just the broken glass?</h2>
<p>Yes, in most cases. If the frame is sound, only the glass unit needs changing. We take out the beads that hold it, remove the broken glass, fit a new made-to-measure unit and put the beads back. The frame, hinges and locks stay where they are. If the frame was damaged as well, for example in a break-in, we show you and price that separately.</p>
<h2>Which glass do you need?</h2>
<div style="overflow-x:auto"><table style="width:100%;min-width:520px;border-collapse:collapse"><thead><tr><th style="text-align:left;padding:.7rem .6rem;border-bottom:2px solid var(--line)">Where the glass is</th><th style="text-align:left;padding:.7rem .6rem;border-bottom:2px solid var(--line)">What is usually fitted</th><th style="text-align:left;padding:.7rem .6rem;border-bottom:2px solid var(--line)">How soon</th></tr></thead><tbody>
<tr><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Bedroom or living room window</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Standard clear double glazed unit</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Usually the next day</td></tr>
<tr><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Bathroom or WC window</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Obscure (frosted or patterned) unit</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">We confirm when we measure, as it depends on the pattern</td></tr>
<tr><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Door, panel beside a door, or low-level window</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">Toughened safety glass</td><td style="padding:.7rem .6rem;border-bottom:1px solid var(--line);vertical-align:top">About 3 to 4 days, or next day for 20% extra</td></tr>
</tbody></table></div>
<p style="margin-top:1rem">Read more about <a href="{R}services/toughened-safety-glass/">toughened and safety glass</a>.</p>
<h2>What to do first</h2>
<ol>
 <li><strong>Keep people and pets away</strong> and leave loose pieces in the frame.</li>
 <li><strong>Take a photo</strong> of the whole window or door from a safe distance.</li>
 <li><strong>Call or WhatsApp us</strong> with the photo and your postcode. Tell us if the house cannot be locked, so we know to bring boarding.</li>
</ol>
<p>If it was a break-in, report it to the police and keep the crime reference number for your insurer.</p>
<h2>What it costs</h2>
<p>The price depends on the size and type of glass. Our guide price for a standard double glazed window unit is £100 to £250 fitted. Toughened, patterned and door-sized glass costs more. The quote is free and you know the price before we order anything. See the <a href="{R}repair-prices/">repair price guide</a>.</p>
<h2>Broken, or just misted?</h2>
<p>If the glass is whole but cloudy between the panes, the seal has failed and nothing is urgent. That is a different job: see <a href="{R}misted-double-glazing-repairs-ilford/">misted double glazing repairs in Ilford</a>. Outside Ilford, see our <a href="{R}emergency-glazier-east-london/">emergency glazier in East London</a> page.</p>
<h2>Landlords and letting agents</h2>
<p>We can deal with your tenant directly, price from photos and send before and after pictures with the invoice. More on our page for <a href="{R}landlords-letting-agents/">landlords and letting agents</a>.</p>
""",
    "ba": "emergency-glass-replacement", "ba_note": "One of our broken-glass jobs, before and after. We do not publish customers' addresses.",
    "reviews": [3, 2],
    "area_h2": "Where we replace broken glass around Ilford",
    "area_text": "Ilford town centre, Seven Kings, Goodmayes, Gants Hill, Newbury Park, Barkingside, Clayhall, Cranbrook and Loxford. We also cover <a href=\"{R}double-glazing-barking-dagenham/\">Barking and Dagenham</a>, <a href=\"{R}double-glazing-east-ham-manor-park/\">East Ham and Manor Park</a> and <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a>.",
    "postcodes": ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6"],
    "faq_h2": "Broken glass questions from Ilford",
    "faqs": [
      ("Who replaces broken window glass in Ilford?", "Sam Double Glazing Ltd is based in Ilford (IG1) and replaces broken glass in uPVC and aluminium windows and doors. Call or WhatsApp 07399 331633, 7 days a week from 7am to 10pm."),
      ("How quickly can broken glass be replaced?", "We board up and measure the same day. A standard double glazed unit is usually fitted the next day. Toughened glass takes about 3 to 4 days, or next day for 20% extra."),
      ("Do I need a whole new window?", "Usually not. If the frame is sound, we replace only the glass unit."),
      ("Is there a call-out charge?", "No. The visit and the quote are free. You pay only for the work you agree to."),
      ("Can you come at night?", "We are open from 7am to 10pm, not 24 hours. WhatsApp messages sent overnight are answered by 8am."),
    ],
    "related": [("Misted double glazing repairs in Ilford", "misted-double-glazing-repairs-ilford/"), ("Double glazing repairs in Ilford", "double-glazing-repairs-ilford/"),
                ("Emergency glazier East London", "emergency-glazier-east-london/"), ("What to do in the first hour", "blog/broken-window-glass-what-to-do/")],
  },

  # ------------------------------------------------------------------ 4. Misted double glazing repairs Ilford
  {
    "path": "misted-double-glazing-repairs-ilford/",
    "need": "glass",
    "crumbs": [("Areas", "areas/"), ("Double glazing Ilford", "double-glazing-ilford/"), ("Misted double glazing repairs Ilford", None)],
    "title": "Misted Double Glazing Repairs Ilford | Blown Units Replaced",
    "desc": "Misted or blown double glazing in Ilford and East London? We replace just the glass unit, not the frame. 10-year glass guarantee. Free quote: 07399 331633.",
    "h1": "Misted double glazing repairs in Ilford",
    "lead": "Fog, droplets or a milky haze trapped between the two panes means the sealed unit has blown. You do not need a new window. We measure the glass, have a new unit made to size and fit it into your existing frame, from our base in Ilford.",
    "speed": ["<b>More than 300 glass units replaced</b> across London and Essex",
              "<b>10-year guarantee</b> on every new glass unit",
              "<b>Free quote from a photo</b>, small units typically around £100 fitted"],
    "img": "card-misted-glass-panes", "tall": True, "alt": "Four misted panes in one window before, and the same window clear after we replaced the glass units",
    "wa": "Hi Sam, I have misted double glazing in Ilford. My postcode is ____. Rough glass size is ____. I'll attach a photo.",
    "service_name": "Misted double glazing repairs in Ilford", "service_type": "Misted and blown double glazed unit replacement",
    "areas": ["Ilford", "Seven Kings", "Goodmayes", "Gants Hill", "Newbury Park", "Barkingside", "Clayhall", "Barking", "Romford", "Woodford"],
    "sections": """
<p><strong>In short:</strong> misted double glazing cannot be wiped or dried out, but you do not need a new window. If the frame is sound, only the glass unit is replaced. Our guide price is £100 to £250 fitted, with a 10-year guarantee on the glass. Sam Double Glazing Ltd does this work across Ilford from its base in IG1.</p>
<h2>Why double glazing mists up</h2>
<p>A double glazed unit is two panes of glass sealed around the edge, with a spacer bar between them that holds a drying agent. Over the years the edge seal breaks down from sun, frost and standing water in the bottom of the frame. Damp air gets in, the drying agent is used up, and moisture starts to show on the inside faces of the glass where you cannot reach it.</p>
<p>It usually starts as a patch of mist on cold mornings that clears by lunchtime. Later it stays all day and leaves white streaks or water marks. At that point the unit is called "blown". It no longer insulates as well as it did, so the room is colder as well as harder to see out of.</p>
<p>One quick check: if you can wipe the moisture off from inside the room, it is ordinary condensation on the surface, which is a ventilation matter and not a failed unit.</p>
<h2>We replace the glass, not the window</h2>
<p>The glass unit is held in the frame by clip-in beads. We take the beads out, lift out the blown unit, set the new one on fresh packers so it sits square, and refit the beads. Nothing is cut or plastered and there is no mess. The frame, hinges, handles and locks stay as they are, and the new unit is clear the moment it goes in.</p>
<p>We replace misted units in uPVC and aluminium windows, back doors, French doors, patio doors and conservatories. New units can be clear, obscure (frosted) for bathrooms, or toughened safety glass where the rules require it, such as in doors and low-level panes. Leaded and Georgian-bar designs can be matched.</p>
<h2>How much does a misted unit cost to replace in Ilford?</h2>
<p>Price follows size. Our guide price for a double glazed window unit is £100 to £250 fitted, depending on size; a small unit of about 300 × 300 mm is typically around £100. Larger panes, toughened glass and patterned glass cost more. Every unit is priced individually, the quote is free, and there is no call-out charge. The full list is on our <a href="{R}repair-prices/">repair price guide</a>, and there is more detail in our <a href="{R}blog/misted-glass-replacement-cost-london/">misted glass cost article</a>.</p>
<p>If several windows have gone, it is worth doing them together: one visit to measure and one to fit.</p>
<h2>How long it takes</h2>
<p>Send a photo and rough sizes for an estimate. We then visit to measure exactly, usually the next day, because a sealed unit cannot be trimmed once it is made. Standard units are made quickly; toughened units take about 3 to 4 days. Fitting is done in one visit.</p>
<h2>Ten-year glass guarantee</h2>
<p>Every unit we supply and fit is guaranteed for 10 years. We are public liability insured and have replaced more than 300 glass units, so this is everyday work for us and not a sideline.</p>
<p>Is the glass cracked or smashed rather than misted? See <a href="{R}broken-glass-replacement-ilford/">broken glass replacement in Ilford</a>. Is the glass fine but the window stiff, draughty or hard to lock? See <a href="{R}double-glazing-repairs-ilford/">double glazing repairs in Ilford</a>.</p>
""",
    "ba": "misted-glass-replacement", "ba_h2": "Misted units we have replaced: before and after",
    "ba_note": "Real jobs, photographed before and after. We do not publish customers' addresses.",
    "reviews": [0, 1],
    "area_h2": "Where we replace misted double glazing",
    "area_text": "All of Ilford (Seven Kings, Goodmayes, Gants Hill, Newbury Park, Barkingside, Clayhall) and nearby <a href=\"{R}double-glazing-barking-dagenham/\">Barking and Dagenham</a>, <a href=\"{R}double-glazing-repairs-romford/\">Romford</a>, <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a> and <a href=\"{R}double-glazing-walthamstow/\">Walthamstow</a>. Glass unit replacement is the one job we travel anywhere in London for, even for a single unit: see <a href=\"{R}services/misted-glass-replacement/\">misted double glazing repairs in London</a>.",
    "postcodes": ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6", "IG8", "IG11", "RM6", "E11", "E12"],
    "faq_h2": "Misted double glazing questions",
    "faqs": [
      ("Can misted double glazing be repaired, or does it need replacing?", "The frame does not need replacing, but the glass unit does. Once the seal has failed the unit cannot be reliably re-sealed, so we fit a new made-to-measure unit into your existing frame."),
      ("How much does it cost to replace a blown double glazed unit?", "Our guide price is £100 to £250 fitted for a window unit, depending on size. A small unit of about 300 × 300 mm is typically around £100. Send a photo and rough sizes for a free quote."),
      ("Is condensation between the panes a problem if I can live with it?", "It will not clear on its own and it gets worse. A blown unit no longer insulates as it should, and water sitting in the frame can stain the glass permanently. It is cheaper to change the unit than to keep heating a cold room."),
      ("Do you have to replace every unit in the window?", "No. We change only the units that have failed. Units that are still clear are left alone."),
      ("How long does a new double glazed unit last?", "Our units are guaranteed for 10 years, and a well-fitted unit in a frame that drains properly will normally last a good deal longer."),
      ("Is it worth replacing the glass in 20-year-old windows?", "If the frames are still sound, yes. New glass brings back the clear view and the insulation of a sealed unit for a fraction of the cost of new windows. If the frames are failing too, we will say so and quote for replacements."),
    ],
    "related": [("Misted double glazing repairs across London", "services/misted-glass-replacement/"), ("Double glazing repairs in Ilford", "double-glazing-repairs-ilford/"),
                ("Why double glazing mists and how it is fixed", "blog/misted-double-glazing-how-to-fix-it/"), ("Repair price guide", "repair-prices/")],
  },

  # ------------------------------------------------------------------ 5. Cat flap fitter East London
  {
    "path": "cat-flap-fitter-east-london/",
    "need": "other",
    "crumbs": [("Services", "services/"), ("Cat flap in glass", "services/cat-flap-in-glass/"), ("Cat flap fitter East London", None)],
    "title": "Cat Flap Fitter Ilford & East London | Cat Flaps in Glass",
    "desc": "Cat flap fitted in a glass door, patio door or double glazed window. New toughened unit made to size, fitted in 3-4 days. Free quote: 07399 331633.",
    "h1": "Cat flap fitter in Ilford & East London",
    "lead": "Want a cat flap but your back door is mostly glass? As glaziers, this is a job we do properly: we make a new toughened double glazed unit with the hole already in it and fit it, with the flap, into the door or window you have now.",
    "speed": ["<b>Glass doors, patio doors and windows</b>, uPVC and aluminium",
              "<b>New toughened unit in about 3 to 4 days</b>, fitted in around an hour",
              "<b>Free quote from a photo</b> and no call-out charge"],
    "img": "broken-door-glass-video-poster", "alt": "White uPVC back door we re-glazed, with a cat flap in the solid panel below the glass",
    "img_caption": "A back door we re-glazed. On this door the flap sits in the solid panel below the glass, which is the other way to do it.",
    "wa": "Hi Sam, I'd like a cat flap fitted in a glass door or window. My postcode is ____. The flap I want is ____. I'll attach a photo of the door.",
    "service_name": "Cat flap fitting in glass doors and windows in East London", "service_type": "Cat flap installation in double glazing",
    "areas": ["Ilford", "Romford", "Barking", "Dagenham", "Walthamstow", "Leyton", "Stratford", "East Ham", "Woodford", "Wanstead", "Chingford", "Hornchurch"],
    "sections": """
<h2>Why a cat flap in glass needs a glazier</h2>
<p>Glass in a door has to be toughened safety glass, and toughened glass cannot be cut or drilled once it has been made: it would shatter. A double glazed unit is also sealed around its edge, so even if a hole could be cut, the unit would mist up straight away.</p>
<p>The only sound way to do it is to make a new unit. The hole is cut in each pane before the glass is toughened, and the unit is then sealed around the hole as well as around the outside edge. That is glazing work, which is why it is a job for a glazier.</p>
<h2>How we fit a cat flap in a glass door or window</h2>
<ol>
 <li><strong>Send a photo of the door or window</strong> and tell us which flap you would like. We give you a free quote.</li>
 <li><strong>We measure the existing glass unit</strong> and agree with you where the flap will sit. Usually that is a bottom corner, clear of the frame, at a height your cat can step through.</li>
 <li><strong>The new toughened unit is made</strong> with the hole in the right place for your flap. This takes about 3 to 4 days.</li>
 <li><strong>We fit the unit and the flap.</strong> The old glass comes out, the new unit goes in on fresh packers, the flap is fixed and tested, and we take the old unit away. Allow around an hour.</li>
</ol>
<p>Your door stays in use while the new unit is being made.</p>
<h2>Which cat flap should I buy?</h2>
<p>You can buy the flap yourself or ask us to supply one. Either way, we need the make and model before the glass is ordered, because every flap needs its own size of hole, and some models need a separate glass-mounting adaptor. Microchip flaps such as SureFlap, which open only for your own cat, are a popular choice, and simpler manual flaps such as Cat Mate work just as well in glass.</p>
<p>Tell us if you might change the flap later. The hole cannot be altered afterwards, so it is worth picking a model you are happy to keep.</p>
<h2>Where the flap can go</h2>
<ul class="ticks">
 <li><strong>Glazed back doors</strong> in uPVC or aluminium, in the lower glass panel.</li>
 <li><strong>French doors and sliding patio doors</strong>, in a bottom corner of one pane. On a sliding door we check the flap will clear the fixed panel when the door is opened.</li>
 <li><strong>Low windows and glazed side panels</strong>, where the sill is low enough for the cat.</li>
 <li><strong>Solid uPVC door panels.</strong> If your door has a solid panel below the glass, the flap can go in a <a href="{R}services/door-panel-replacement/">new panel</a> instead of the glass.</li>
</ul>
<h2>What does a cat flap in glass cost?</h2>
<p>The cost is mainly the new toughened unit, so it depends on the size of the glass: a small pane in a back door costs less than a full-height patio door panel. Send the photo and rough glass size and we will give you a fixed price before anything is ordered. Quotes are free and there is no call-out charge. The glass is guaranteed for 10 years.</p>
""",
    "area_h2": "Cat flap fitting across East London",
    "area_text": "We fit cat flaps in glass in <a href=\"{R}double-glazing-ilford/\">Ilford</a>, <a href=\"{R}double-glazing-romford/\">Romford</a>, <a href=\"{R}double-glazing-barking-dagenham/\">Barking and Dagenham</a>, <a href=\"{R}double-glazing-walthamstow/\">Walthamstow</a>, <a href=\"{R}double-glazing-leyton-leytonstone/\">Leyton and Leytonstone</a>, <a href=\"{R}double-glazing-stratford-newham/\">Stratford</a>, <a href=\"{R}double-glazing-east-ham-manor-park/\">East Ham</a>, <a href=\"{R}double-glazing-woodford-wanstead/\">Woodford and Wanstead</a>, <a href=\"{R}double-glazing-chingford/\">Chingford</a> and <a href=\"{R}double-glazing-hornchurch/\">Hornchurch</a>. Elsewhere in London, see our <a href=\"{R}services/cat-flap-in-glass/\">cat flap fitter London</a> page.",
    "postcodes": ["IG1", "IG2", "IG3", "IG4", "IG5", "IG6", "IG8", "IG11", "RM1", "RM6", "RM8", "E4", "E6", "E7", "E10", "E11", "E12", "E15", "E17", "E18"],
    "faq_h2": "Cat flap in glass questions",
    "faqs": [
      ("Can you cut a hole for a cat flap in my existing glass?", "No. Toughened glass cannot be cut after it is made, and a double glazed unit is sealed. A new unit is made to size with the hole already in it."),
      ("Does a cat flap in a glass door affect my home insurance?", "Policies differ, so it is worth a quick call to your insurer, as some ask to be told about changes to an outside door. We replace only the glass unit, using toughened safety glass, and the door's frame and locks are left exactly as they were."),
      ("How long does it take to fit a cat flap in double glazing?", "About 3 to 4 days for the toughened unit to be made after we measure, then around an hour to fit it."),
      ("Will the new unit be as warm as the old one?", "Yes. It is a sealed double glazed unit like the one it replaces, sealed around the hole as well as the edge."),
      ("Can I go back to plain glass if I move or no longer need the flap?", "Yes. We can make a plain unit to the same size and swap it in. If you are renting, ask your landlord before fitting a flap."),
      ("Can you fit a cat flap in a uPVC door panel instead?", "Yes. If the lower part of your door is a solid panel, we can fit a new panel with a cat flap in it."),
    ],
    "related": [("Cat flap fitter London: cat flaps in glass", "services/cat-flap-in-glass/"), ("Toughened and safety glass", "services/toughened-safety-glass/"),
                ("uPVC door panel replacement", "services/door-panel-replacement/"), ("uPVC door repairs", "services/upvc-door-repairs/")],
  },
  # ------------------------------------------------------------------ Double glazing repairs Elm Park
  {
    "path": "double-glazing-repairs-elm-park/",
    "need": "repair",
    "crumbs": [("Areas", "areas/"), ("Double glazing Hornchurch", "double-glazing-hornchurch/"), ("Double glazing repairs Elm Park", None)],
    "title": "Double Glazing Repairs Elm Park RM12 | Windows & Doors",
    "desc": "Double glazing repairs in Elm Park RM12: misted glass, hinges, locks, handles and dropped uPVC doors. Free quotes, open 7 days. Call 07399 331633.",
    "h1": "Double glazing repairs in Elm Park",
    "lead": "Misted window, stiff handle or a back door that will not lock? We repair uPVC and aluminium windows and doors in Elm Park and the rest of RM12. We replace the part that has failed and keep your existing frames wherever they are sound.",
    "speed": ["<b>Free quote and no call-out charge</b> in Elm Park",
              "<b>Open 7 days, 7am to 10pm</b>",
              "<b>Send a photo on WhatsApp</b> and we can often price it without a visit"],
    "img": "card-misted-glass", "alt": "Misted window glass before, and the clear new sealed unit after",
    "wa": "Hi Sam, I need a window or door repair in Elm Park. My postcode is ____. The problem is ____. I'll attach a photo.",
    "service_name": "Double glazing repairs in Elm Park", "service_type": "Double glazing repair",
    "areas": ["Elm Park", "Hornchurch", "South Hornchurch", "Rainham"],
    "sections": """
<h2>Window and door repairs in Elm Park</h2>
<ul class="ticks">
 <li><a href="{R}services/misted-glass-replacement/">Misted or blown double glazing</a>: new sealed glass, same frame.</li>
 <li><a href="{R}services/window-hinge-repair/">Window hinges</a>: windows that drop, stick or leave a gap when shut.</li>
 <li><a href="{R}services/window-handle-lock-repair/">Handles and window locks</a>: handles that spin, snap or will not turn.</li>
 <li><a href="{R}services/upvc-door-repairs/">Dropped uPVC doors</a>: doors that rub on the sill or have to be lifted to lock.</li>
 <li><a href="{R}services/door-lock-repair/">Door locks and gearboxes</a>: multi-point mechanisms, cylinders and handles.</li>
 <li><a href="{R}services/patio-door-repair/">Patio and French doors</a>: broken or misted glass, and French doors that will not lock.</li>
 <li><a href="{R}services/double-glazed-glass-replacement/">Broken or cracked glass</a>, including toughened safety glass for doors.</li>
</ul>
<h2>Homes in Elm Park</h2>
<p>Much of Elm Park was built from the mid-1930s as a planned garden suburb around the station, with rows of terraced and semi-detached houses. The original windows in homes of that age have mostly been changed for uPVC since, often a few at a time. So one house can have windows of different ages and makes, and it is common for one or two to fail while the rest are fine.</p>
<p>That is good news for the bill. A misted pane or a worn hinge can be put right on its own, without touching the windows that still work. A photo of the hinge, handle or lock helps us match the right part.</p>
<h2>How it works</h2>
<ol>
 <li><strong>Send a photo.</strong> Show the whole window or door, then a close-up of the problem, and add your postcode.</li>
 <li><strong>Get a price.</strong> Many repairs can be priced from photos. If we need to measure, the visit is free.</li>
 <li><strong>We fix it.</strong> Hinges, handles and many locks are done in one visit. Glass is made to measure first, then fitted.</li>
</ol>
<p>Typical fitted prices are in our <a href="{R}repair-prices/">repair price guide</a>.</p>
<h2>Broken glass</h2>
<p>We measure broken glass the same day and normally fit a standard double glazed unit the next day. Toughened glass takes about 3 to 4 days to make. If the house is not secure, we can board it up the same day. See our <a href="{R}emergency-glazier-east-london/">emergency glazier</a> page.</p>
""",
    "ba": "misted-glass-replacement", "ba_h2": "Before and after: misted glass replaced", "ba_note": "Examples of our work across London and Essex, not necessarily in Elm Park.",
    "area_h2": "Where we cover around Elm Park",
    "area_text": "Elm Park, <a href=\"{R}double-glazing-hornchurch/\">Hornchurch</a>, South Hornchurch and Rainham. We also cover <a href=\"{R}double-glazing-repairs-romford/\">Romford</a>, <a href=\"{R}double-glazing-upminster/\">Upminster</a> and <a href=\"{R}window-repairs-dagenham/\">Dagenham</a>.",
    "postcodes": ["RM12", "RM13", "RM11"],
    "faq_h2": "Questions from Elm Park customers",
    "faqs": [
      ("Do you charge to come out to Elm Park?", "No. There is no call-out charge and quotes are free."),
      ("Can you replace just the misted glass?", "Yes, if the frame is sound. We make a new sealed unit to size and fit it in your existing window. Replacement glass is guaranteed for 10 years."),
      ("How soon can you visit?", "We are based in Ilford and open 7 days, 7am to 10pm. For most repairs we can visit the next day, and broken glass is measured the same day."),
      ("Can you repair windows another company fitted?", "Yes. We repair most uPVC and aluminium windows and uPVC doors, whoever fitted them."),
      ("Do you fit new windows in Elm Park too?", "Yes. See our page for <a href=\"{R}double-glazing-hornchurch/\">double glazing in Hornchurch</a>, which covers Elm Park."),
    ],
    "related": [("Double glazing in Hornchurch", "double-glazing-hornchurch/"), ("Double glazing repairs in Romford", "double-glazing-repairs-romford/"),
                ("Misted glass replacement", "services/misted-glass-replacement/"), ("Repair prices", "repair-prices/")],
  },
]
