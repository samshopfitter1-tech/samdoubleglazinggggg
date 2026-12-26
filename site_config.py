"""Site settings — edit this file, then run `python3 build.py`.

Anything left empty ("") is simply hidden on the site until it is filled in.
"""

DOMAIN = "https://www.samdoubleglazingltd.co.uk"
BRAND = "Sam Double Glazing Ltd"
LEGAL_NAME = "Sam Double Glazing Limited"   # official company name
SHORT_LEGAL = "Sam Double Glazing Ltd"     # correct short form
COMPANY_NO = "16634728"
PHONE_DISPLAY = "07399 331633"
PHONE_TEL = "+447399331633"
WHATSAPP = "447399331633"
EMAIL = "info@samdoubleglazingltd.co.uk"        # shown on the site
FORM_EMAIL = "info@samdoubleglazingltd.co.uk"   # where quote-form enquiries are delivered
ADDRESS = {"street": "Thornton Road", "town": "Ilford", "postcode": "IG1 2ER", "country": "GB"}
HOURS_TEXT = "Monday to Sunday, 7am – 10pm"
HOURS_SHORT = "Open 7 days, 7am – 10pm"
# Christmas and New Year: normal hours (confirmed 24 Dec 2026). The holiday line hides itself from this date.
HOLIDAY_UNTIL = "2027-01-04"

# Quote form: FormSubmit emails every enquiry (and photos as attachments) to FORM_EMAIL.
# The first test submission sends an activation email to FORM_EMAIL — click the link in it once.
FORM_ACTION = "https://formsubmit.co/" + FORM_EMAIL

# Google Analytics 4 measurement ID, e.g. "G-ABC123XYZ". Empty = no analytics, no cookie banner.
GA_ID = "G-VZ3L6B2RSS"
# Google Search Console HTML-tag verification code (content="..." value). Empty = not added.
GSC_VERIFY = ""

# Social profiles — paste full URLs. Empty ones are hidden.
SOCIAL = {
    "facebook": "https://www.facebook.com/profile.php?id=61596326174085",
    "instagram": "https://www.instagram.com/samdoubleglazingltd/",
    "tiktok": "https://www.tiktok.com/@samdoubleglazingltd",
    "youtube": "https://www.youtube.com/@SamDoubleGlazingLtd",
}

# Review platforms.
#  url     : public profile link ("Read all reviews" button). A card only shows once it has a url or widget.
#  score   : headline score as text, e.g. "4.9" (Google / MyJobQuote) or "100%" (MyBuilder shows % positive)
#  stars   : number of stars to draw (e.g. 5), or None
#  count   : number of reviews / feedback, or None
#  widget  : official badge / widget HTML copied from the platform (e.g. MyJobQuote > Badges > Copy Badge Code)
REVIEW_PLATFORMS = [
    {"key": "google", "name": "Google", "color": "#4285F4", "letter": "G",
     "url": "https://maps.app.goo.gl/EnbvHhUTT2bTyLPp9?g_st=ic",
     "score": "", "stars": None, "count": None, "unit": "reviews", "widget": ""},
    {"key": "mybuilder", "name": "MyBuilder", "color": "#5b2a86", "letter": "M",
     "url": "https://www.mybuilder.com/profile/sam-double-glazing-ltd", "score": "", "stars": None, "count": None, "unit": "feedback", "widget": ""},
    {"key": "myjobquote", "name": "MyJobQuote", "color": "#0a7cc1", "letter": "Q",
     "url": "", "score": "", "stars": None, "count": None, "unit": "reviews", "widget": ""},
]

# A few real customer reviews to show on the site (copy them from your profiles).
# Example: {"text": "Replaced our misted units quickly and left everything tidy.",
#           "name": "Sarah, Croydon", "platform": "Google", "stars": 5}
FEATURED_REVIEWS = []

# Old site URLs -> new pages, so Google rankings carry over.
# Example: "services.html": "services/", "contact-us.html": "contact/"
REDIRECTS = {
    "blog/adding-a-roof-window-to-your-loft/": "services/roof-lanterns/",  # post removed 20 Dec 2026: pitched roof windows are not a service
}

TAGLINE = "Windows • Doors • Double Glazing"

# ---------------------------------------------------------------- forms, tracking, admin
# "netlify": enquiries are saved in the Netlify dashboard (Forms) and emailed from there.
# "formsubmit": emails only (use when the site is NOT hosted on Netlify, e.g. a GitHub Pages test link).
FORM_BACKEND = "formsubmit"

# Tracking IDs — paste them in, then rebuild. Nothing loads until the visitor accepts cookies.
GTM_ID = ""          # Google Tag Manager, e.g. "GTM-ABC1234"
META_PIXEL_ID = ""   # Meta (Facebook/Instagram) Pixel, e.g. "123456789012345"
# GA_ID (above) = GA4 measurement ID, e.g. "G-ABC123XYZ". Use GA_ID or GTM_ID — not both for the same GA4 property.

# Admin panel (/admin): the GitHub repository that holds this project, "owner/repo-name".
GITHUB_REPO = "samshopfitter1-tech/samdoubleglazinggggg"

# Homepage cover video (silent, looping). Leave "" to show the still photo only.
# Put the approved clip in src/video/ and set e.g. HERO_VIDEO = "video/hero.mp4"
HERO_VIDEO = ""

# Service areas: the 20 Google Business Profile areas (updated 9 Dec 2026) first, then nearby places (used in the Google schema)
GBP_AREAS = ["Ilford", "Redbridge", "Barking", "Dagenham", "Romford", "Havering", "Hornchurch", "Woodford", "Wanstead", "Chigwell",
             "Walthamstow", "Waltham Forest", "Stratford", "Newham", "Enfield", "Lewisham", "Bexleyheath", "Dartford", "Chelmsford",
             "Gants Hill", "Barkingside", "Seven Kings", "Goodmayes", "Newbury Park", "Woodford Green", "Leyton", "Leytonstone",
             "Forest Gate", "Manor Park", "East Ham", "Beckton", "Chingford", "Upminster", "Rainham", "Harold Wood", "Gidea Park",
             "Collier Row", "Chadwell Heath", "Loughton", "Buckhurst Hill", "Epping", "Brentwood", "Grays", "Thurrock", "Basildon",
             "Billericay", "Erith", "Sidcup", "Welling", "Thamesmead", "Abbey Wood"]
# Outside London, shown on the Areas page
SURROUNDING = ["Chigwell", "Loughton", "Buckhurst Hill", "Epping", "Brentwood", "Shenfield", "Billericay", "Basildon", "Chelmsford",
               "Grays", "Thurrock", "Tilbury", "Dartford", "Gravesend", "Chatham"]

# Google rating shown on the misted glass (Google Ads) landing page. Update when the review count changes.
GOOGLE_RATING = "5.0"
GOOGLE_REVIEW_COUNT = 24
# Real Google reviews about glass work, shown on the misted glass page (first name + initial only).
GOOGLE_GLASS_REVIEWS = [
    {"name": "Uğur C.", "text": "We changed 10 glasses. Sam was quite fast. It looks so good now thanks to him. Price was also good."},
    {"name": "Nicholas S.", "text": "Turned up quickly, did the job at the price quoted (very reasonable) and solved the issue. Great service"},
    {"name": "Ali A.", "text": "Sam done broken glass replacement at our property really great job and reasonable price. Will highly recommend."},
    {"name": "Tashan D.", "text": "I contacted Sam Double Glazing Ltd this morning regarding a broken window glass at my property in East Ham. Sam responded quickly and completed the glass replacement within just two hours of my initial call."},
]
