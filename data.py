"""Single source of truth for the Crown Masters Adventures site.
Edit this file, then run build.py. Items ending in '?' are names the client must confirm.
Fields set to None are data still to be collected from the client."""

DOMAIN = "https://crownmastersadventures.co.ke"
UPDATED = "2026-11-12"
UPDATED_TEXT = "12 November 2026"

BUSINESS = {
    "name": "Crown Masters Adventures",
    "phone": "+254706494806",
    "phone_display": "+254 706 494 806",
    "email": "teambuilding@crownmastersadventures.co.ke",
    "street": "Park Place, 2nd Avenue, Parklands",
    "city": "Nairobi",
    "country": "KE",
    "hours_display": "Monday to Saturday (hours to confirm)",
    "opening_hours": None,     # e.g. ["Mo-Fr 08:00-17:00", "Sa 09:00-13:00"] once confirmed
    "geo": None,               # e.g. {"lat": -1.26, "lng": 36.81} from the Google Business Profile pin
    "founded": None,           # year the company started
    # Google Analytics 4 Measurement ID, e.g. "G-AB12CD34EF". Leave as None until the client's GA4 property exists.
    # When set, production builds add the consent bar and load analytics only after a visitor accepts.
    "ga4_id": None,
    "events_delivered": "100+", # supplied by the agency on 13 November 2026; the client should confirm the figure before launch
    "whatsapp": "https://wa.me/254706494806",
    # Google Business Profile figures, supplied by the agency on the date below. Re-check before launch.
    "google": {"rating": "4.9", "reviews": 18, "as_of": "November 2026",
               "url": "https://www.google.com/maps/search/?api=1&query=Crown+Masters+Adventures+Park+Place+Parklands+Nairobi"},
    # Real Google reviews only, copied word for word. Each entry: {"name": "...", "text": "...", "date": "March 2026"}.
    # Supplied by the agency on 13 November 2026 from the Google Business Profile. "date" is the year, worked out from
    # Google's "a year ago", "4 years ago" and "7 years ago" on that day.
    "reviews": [
        {"name": "Brian Ochieng", "date": "2025",
         "text": "Crown Masters Adventures offers more than an experience. Outside the top notch professionalism offered by the team, every member has a distinct uniqueness and a particular type of benevolence, that makes you feel like you are part of their family upon interacting with them. Their activities are incredibly fun, their zeal and passion is unmatched and their presentation is a thing to marvel at. If nostalgia is entrenched in your soul and you cherish memories, be sure that any event or activity that is graced by crown Masters Adventures will linger in your memory for a while."},
        {"name": "Carolyne Mathew", "date": "2022",
         "text": "Hey crown masters it was pleasure booking our staycation vacation with you..we happy and our expectations were meet..to more adventurous trips and staycations with you..we appreciate everything,,thank you🥰..Sun n sand was the best place to be ..will be revisiting again..thanks Crown masters …"},
        {"name": "Beatrice Wanjangi", "date": "2019",
         "text": "Crown masters adventures is surely the best team building company ever they facilitated our company's event and it turned out to be the best ever team building we have ever held,from planning,transport,execution and their services are superbly awesome I highly recommend @crownmastersadventures."},
    ],
    "social": {
        "Facebook": "https://www.facebook.com/crownmastersadventures",
        "Instagram": "https://www.instagram.com/crownmastersadventures",
        "TikTok": "https://www.tiktok.com/@crownmastersadventures",
        "YouTube": "https://www.youtube.com/channel/UCgyrOiog8ajMs-VsUuD5zsg",
        "LinkedIn": "https://www.linkedin.com/company/crown-masters-adventures/",
    },
}

# trip: day | overnight | both ; hours = approximate typical travel from Nairobi (for the chart)
REGIONS = [
    dict(slug="nairobi-kiambu-machakos-kajiado", name="Nairobi, Kiambu, Machakos & Kajiado", short="Around Nairobi",
         setting="Gardens and city hotels", trip="day", hours=1, travel="30 minutes to 2 hours by road",
         towns=["Nairobi", "Karen", "Runda", "Utawala", "Kiambu", "Limuru", "Athi River", "Kitengela", "Machakos"],
         intro="The closest venues to the city, and the usual choice for one-day events with no overnight stay. Gardens and ranches here have open lawns for outdoor games; the hotels add conference halls for indoor sessions if it rains.",
         best="One-day events, large groups on a tight schedule, and teams that need to be back the same evening.",
         venues=["Botanical Gardens", "Lukenya Getaway", "Stirling Bird Resort", "Stedmark Gardens", "Zen Gardens",
                 "Asyana Gardens", "BTL Gardens", "Lerruat Log Resort", "Phoenicial Resort, Kiambu?", "Safari Park Hotel",
                 "Windsor Hotel", "Utalii Hotel", "Maanzoni Lodge", "Kyaka Hotel", "Kasarani Sports View Hotel",
                 "Cool Breeze Gardens", "Stoni Athi", "The Last Village", "Elysian Resort, Runda", "Fahari Gardens, Utawala",
                 "Fred's Ranch, Kitengela", "Galaxy Resort, Kitengela", "Dari Restaurant, Karen", "Mamba Village",
                 "La Mada Hotel", "Thayu Gardens", "Brackenhurst Hotel", "Oak Place Gardens"]),
    dict(slug="naivasha-nakuru-elementaita", name="Naivasha, Nakuru & Elementaita", short="Rift Valley lakes",
         setting="Lakeside resorts", trip="both", hours=2.5, travel="about 1.5 to 3 hours by road",
         towns=["Naivasha", "Nakuru", "Elementaita"],
         intro="Lakeside resorts in the Rift Valley, the most popular region for two- and three-day retreats. Large lawns suit outdoor challenges, and Hell's Gate and Crescent Island add cycling, walking and boat trips.",
         best="Overnight retreats, year-end trips and groups that want activities mixed with downtime.",
         venues=["Lake Naivasha Resort", "Enashipai Resort", "Eseriani Resort", "Simba Lodge Resort", "Sopa Lodge Naivasha",
                 "Sopa Lodge Nakuru", "Lake Elementaita Country Lodge", "Sirville Lodge Elementaita",
                 "Elementaita Mountain Lodge", "Sentrim Elementaita", "Pebbles Elementaita", "Fisherman's Camp, Naivasha",
                 "Fish Eagle Inn, Naivasha", "Kongoni Lodge", "Crescent Island, Naivasha", "Crayfish Camp, Naivasha",
                 "Mat Farm Hotel, Nakuru?", "Wileli House, Naivasha", "Sweet Lake Hotel", "Masada Hotel",
                 "Hell's Gate National Park", "West Beach Camp, Naivasha", "Great Rift Valley Lodge?"]),
    dict(slug="muranga-sagana-nyeri-nyahururu", name="Murang'a, Sagana, Nyeri & Nyahururu", short="Central and Sagana",
         setting="River and adventure camps", trip="both", hours=2.25, travel="about 1.5 to 3 hours by road",
         towns=["Murang'a", "Sagana", "Nyeri", "Nyahururu"],
         intro="River country north of Nairobi, known for white-water rafting, camping and outdoor challenges at Sagana. Further north, Nyeri and Nyahururu offer quieter highland hotels.",
         best="Adventure-focused teams, younger groups and anyone who wants rafting or camping on the programme.",
         venues=["Nokras Murang'a", "Nokras Riverine", "Nokras Enkare", "Golden Palm", "Mima Gardens", "Sagana Getaway",
                 "Rapids Camp", "Savage Wilderness", "Havilla Resort", "Napoleon's Camp", "Tafaria Castle",
                 "Giraffe Ark Hotel", "Lala Nasi Hotel?", "Panari Resort, Nyahururu"]),
    dict(slug="nanyuki-isiolo", name="Nanyuki & Isiolo", short="Mount Kenya",
         setting="Highland lodges", trip="overnight", hours=3.5, travel="about 3 to 4 hours by road",
         towns=["Nanyuki", "Isiolo"],
         intro="Cool highland air below Mount Kenya, with lodges and country clubs suited to leadership off-sites and executive retreats. Ngare Ndare Forest adds guided walks.",
         best="Leadership and executive retreats, strategy sessions and smaller groups wanting a quieter setting.",
         venues=["Sportsman's Arms Hotel", "Royal Acacia Resort, Isiolo", "Aberdares Cottages", "Misty Mountain Resort",
                 "Fairmont Mount Kenya Safari Club", "Maiyan, Nanyuki", "Ibis Hotel, Nanyuki", "Ngare Ndare Forest",
                 "Aberdare Country Club?"]),
    dict(slug="mombasa-north-coast", name="Mombasa & North Coast", short="North Coast",
         setting="Beach hotels", trip="overnight", hours=5, travel="about 1 hour by air or 5 hours by SGR train",
         towns=["Mombasa", "Nyali", "Bamburi", "Shanzu"],
         intro="Beach hotels along the north coast, for conferences with a holiday feel and reward trips. Most hotels combine meeting rooms with beach space for activities.",
         best="Incentive and reward trips, conferences combined with team activities, and multi-day getaways.",
         venues=["Baobab Beach Resort", "North Coast Beach Hotel", "The Reef Hotel", "Voyager Beach Resort",
                 "Bamburi Beach Resort", "Nyali Beach Hotel", "Travellers Beach Hotel", "Serena Beach Resort",
                 "Sarova Whitesands", "PrideInn Paradise, Shanzu", "Sun N Sand Beach Resort"]),
    dict(slug="diani-south-coast", name="Diani & South Coast", short="South Coast",
         setting="Beach hotels", trip="overnight", hours=5.5, travel="about 1 hour by air to Ukunda, or SGR plus road transfer",
         towns=["Diani", "Ukunda", "Tiwi"],
         intro="Quieter, wide beaches south of Mombasa for longer team getaways. Resorts here are spread out, so groups usually stay and run activities in one place.",
         best="Longer getaways and reward trips where rest is part of the purpose.",
         venues=["Diani Reef Beach Resort", "Leopard Beach Resort", "Leisure Lodge Resort", "Diani Sea Resort",
                 "Swahili Beach", "Neptune Village Beach Resort", "Neptune Paradise Beach Resort", "Amani Tiwi Beach Resort"]),
    dict(slug="kisumu-eldoret-western", name="Kisumu, Eldoret & Western", short="Western Kenya",
         setting="Lake and city hotels", trip="both", hours=6, travel="about 1 hour by air from Nairobi",
         towns=["Kisumu", "Eldoret", "Busia"],
         intro="Lake Victoria and North Rift hotels, the natural choice for teams based in western Kenya or for regional staff meet-ups.",
         best="Teams based in the west, regional offices and lakeside events.",
         venues=["Ciala Resort", "Acacia Premier Hotel", "Kiboko Bay Resort", "Royal City Hotel", "Impala Eco Lodge",
                 "Sunset Hotel", "Sirikwa Hotel", "The Pearl Hotel", "Noble Hotel"]),
    dict(slug="baringo-bogoria", name="Baringo & Bogoria", short="Baringo",
         setting="Remote lake camps", trip="overnight", hours=5, travel="about 5 hours by road",
         towns=["Lake Baringo", "Lake Bogoria"],
         intro="Remote lake camps in the northern Rift Valley for small groups that want something different from the usual resort.",
         best="Small teams, adventurous groups and repeat clients looking for a new destination.",
         venues=["Island Camp, Lake Baringo", "Lake Bogoria Spa Resort"]),
    dict(slug="tanzania-zanzibar", name="Tanzania & Zanzibar", short="Tanzania",
         setting="Cross-border resorts", trip="overnight", hours=7, travel="by air, or by road to Arusha",
         towns=["Arusha", "Dar es Salaam", "Zanzibar"],
         intro="Cross-border retreats in Arusha, Dar es Salaam and Zanzibar, for regional teams and international incentive trips.",
         best="Regional East African teams and international reward trips.",
         venues=["Mount Meru Hotel, Arusha", "Natron Palace Hotel, Arusha", "Rainbow Hotel, Arusha", "Mcellys Hotel, Arusha?",
                 "Jangwani Sea Breeze, Dar es Salaam", "Hotel South Beach, Dar es Salaam", "Zanzibar Palace Hotel",
                 "Maru Maru Hotel, Zanzibar", "Serena Hotel, Zanzibar", "Asmini Palace Hotel, Zanzibar?",
                 "Zanzibar Beach Resort", "DoubleTree by Hilton, Zanzibar"]),
    dict(slug="uganda", name="Uganda", short="Uganda",
         setting="Cross-border resorts", trip="overnight", hours=7.5, travel="by air to Entebbe",
         towns=["Kampala", "Entebbe", "Jinja", "Mbale"],
         intro="Kampala, Entebbe and Jinja venues, including lakeside resorts and the source of the Nile at Jinja.",
         best="Regional teams with Ugandan offices and international retreats.",
         venues=["Kampala Serena Kigo", "Speke Resort Munyonyo", "Sheraton Kampala Hotel", "Hilton Garden Inn Kampala",
                 "Garuga Beach Resort", "Source of the Nile Resort, Jinja?", "Mbale Resort Hotel"]),
]

# corrections made to the legacy venue list (shown in the blueprint)
CORRECTIONS = [
    ("Cool Breeze Dardens", "Cool Breeze Gardens", "Typo"),
    ("Mout Kenya Safari Club / Mount Kenya Safari Club / Fairmount KENYA Hotel", "Fairmont Mount Kenya Safari Club", "Three entries for one venue"),
    ("Misty Mountain / Misty Mountains", "Misty Mountain Resort", "Duplicate"),
    ("Sport Man Arms", "Sportsman's Arms Hotel", "Spelling"),
    ("Neptune beach resort / Neptune beach hotel", "Neptune Village and Neptune Paradise (South Coast)", "Duplicate, wrong region"),
    ("Diani reef hotel, Leisure lodge (listed under North Coast and South Coast)", "Diani & South Coast only", "Listed twice"),
    ("Cresent Island", "Crescent Island", "Spelling"),
    ("Cray Fish Naivasha", "Crayfish Camp, Naivasha", "Spelling"),
    ("Fish Eagles Inn", "Fish Eagle Inn", "Spelling"),
    ("Hells Gate", "Hell's Gate National Park", "Spelling; it is a national park, not a hotel"),
    ("Acasia hotel", "Acacia Premier Hotel", "Spelling; name to confirm"),
    ("Serena chigo", "Kampala Serena Kigo", "Spelling"),
    ("Source of river nile resort", "Source of the Nile Resort, Jinja", "Name to confirm"),
    ("Daresalam", "Dar es Salaam", "Spelling"),
    ("Team building venues in Baringo and Busia", "Baringo & Bogoria", "Busia is in Western Kenya"),
    ("Coast Mombasa, Lamu and Malindi", "Mombasa & North Coast", "No Lamu or Malindi venues listed"),
    ("Mamba Village.", "Mamba Village", "Stray full stop"),
    ("Freds Ranch", "Fred's Ranch, Kitengela", "Apostrophe"),
    ("Napoleons Camp", "Napoleon's Camp", "Apostrophe"),
    ("Pride inn shanzu", "PrideInn Paradise, Shanzu", "Brand spelling; confirm which PrideInn"),
]

CLIENT_TO_CONFIRM = {
    "virtual": "Virtual and hybrid sessions are proposed in the blueprint but not offered on the current site.",
    "overland": "Overland trucks and SGR coordination are proposed in the blueprint.",
    "ergonomics": "Ergonomics talks and wellness days are proposed in the blueprint.",
    "large": "Events for 1,000+ people are proposed in the blueprint.",
}

# Clients, read from the client's "Proud to have served" graphic. To confirm with the client: the names,
# permission to display each brand, and original logo files. A logo file named after the slug in
# photos/logos/ (svg or png) is shown instead of the name. Best-known names first.
CLIENTS = [
    ("Safaricom", "safaricom"), ("KCB", "kcb"), ("Stanbic Bank", "stanbic-bank"), ("Britam", "britam"),
    ("Jubilee Insurance", "jubilee-insurance"), ("I&M Bank", "i-m-bank"), ("Unilever", "unilever"), ("Jumia", "jumia"),
    ("The Aga Khan University Hospital", "aga-khan-university-hospital"), ("USAID", "usaid"),
    ("Communications Authority of Kenya", "communications-authority-of-kenya"), ("Hapag-Lloyd", "hapag-lloyd"),
    ("Knight Frank", "knight-frank"), ("Médecins Sans Frontières", "medecins-sans-frontieres"), ("RTI International", "rti-international"),
    ("AAR", "aar"), ("Resolution Insurance", "resolution-insurance"), ("&Beyond", "andbeyond"), ("Amiran", "amiran"),
    ("Roto Tanks", "roto-tanks"), ("Kenya Methodist University", "kemu"), ("Kijabe Hospital", "kijabe-hospital"),
    ("Nairobi Adventist Hospital", "nairobi-adventist-hospital"), ("The Hub Karen", "the-hub-karen"), ("Melvins Tea", "melvins-tea"),
    ("Platinum Credit", "platinum-credit"), ("Open Capital", "open-capital"), ("Freight In Time", "freight-in-time"),
    ("AHF Kenya", "ahf-kenya"), ("Premier Realty", "premier-realty"), ("Palla Credit", "palla-credit"),
    ("Imara Asset Management", "imara-asset-management"), ("Joworld", "joworld"), ("Galaxy Pharma", "galaxy-pharma"),
    ("Broll", "broll"), ("Mogo", "mogo"), ("Masada Hotel", "masada-hotel"), ("Dunhill Consulting", "dunhill-consulting"),
]

# Region page photos: openly licensed landscape photos from Wikimedia Commons (not client events).
# Files live in photos/regions/<slug>.jpg; each is colour-graded to match the site, and the licences
# require the credit line shown under the photo. "author" and "license" are filled from the file page.
REGION_PHOTOS = {
    "nairobi-kiambu-machakos-kajiado": {"caption": "Chania Falls near Thika, Kiambu", "author": "Hansueli Krapf", "license": "CC BY-SA 4.0",
        "source": "https://commons.wikimedia.org/wiki/File:2013-01-22_09-19-22_Kenya_Central_-_Thika.jpg"},
    "naivasha-nakuru-elementaita": {"caption": "Acacias on the shore of Lake Naivasha", "author": "Roma Neus", "license": "CC BY 3.0",
        "source": "https://commons.wikimedia.org/wiki/File:Kenya_2013._At_the_Lake_Naivasha._-_panoramio_%287%29.jpg"},
    "muranga-sagana-nyeri-nyahururu": {"caption": "A waterfall in Aberdare National Park, near Nyeri", "author": "Nina R from Africa", "license": "CC BY 2.0",
        "source": "https://commons.wikimedia.org/wiki/File:Aberdare_National_Park%2C_Kenya_%2831518026186%29.jpg"},
    "nanyuki-isiolo": {"caption": "The peaks of Mount Kenya", "author": "Ronnie Robert", "license": "CC BY-SA 4.0",
        "source": "https://commons.wikimedia.org/wiki/File:Mount_Kenya_early_afternoon_view.jpg"},
    "mombasa-north-coast": {"caption": "Palms over Nyali Beach, Mombasa", "author": "CT Cooper", "license": "CC BY 3.0",
        "source": "https://commons.wikimedia.org/wiki/File:Nyali_Beach_from_the_Reef_Hotel_during_high_tide_in_Mombasa%2C_Kenya_44.jpg"},
    "diani-south-coast": {"caption": "A beachfront garden at Diani", "author": "Roma Neus", "license": "CC BY 3.0",
        "source": "https://commons.wikimedia.org/wiki/File:Diani_Beach_2013_-_panoramio_%284%29.jpg"},
    "kisumu-eldoret-western": {"caption": "The Lake Victoria shore at Kisumu", "author": "Yashvi1919", "license": "CC BY-SA 4.0",
        "source": "https://commons.wikimedia.org/wiki/File:Lake_Victoria_as_visible_from_Kisumu_City.jpg"},
    "baringo-bogoria": {"caption": "A hot spring and flamingos at Lake Bogoria", "author": "Steve Garvie", "license": "CC BY-SA 2.0",
        "source": "https://commons.wikimedia.org/wiki/File:Flickr_-_Rainbirder_-_Born_of_Fire.jpg"},
    "tanzania-zanzibar": {"caption": "Nungwi beach, Zanzibar", "author": "Moongateclimber", "license": "CC BY 3.0",
        "source": "https://commons.wikimedia.org/wiki/File:Nungwi_%282010-011-1318-T%29.jpg"},
    "uganda": {"caption": "Lake Bunyonyi, south-western Uganda", "author": "Branimir Mlaki\u0107", "license": "CC BY 3.0",
        "source": "https://commons.wikimedia.org/wiki/File:Lake_Bunyonyi%2C_Uganda%2C_August_2006_-_panoramio.jpg"},
}
