# Content for the Thursday 3 December 2026 world-news front page.
# Every item below was verified against a dated primary source or wire
# report before it was allowed onto the page (see the research ledgers).
# Day flags: THU = the event happened or was first reported on
# Thursday 3 December 2026 in some time zone. Items whose event fell on
# another day carry that day inside their text, or sit in DATE CHECK.
#
# v5f layout note: ONE dominant Kyiv hero; climate, Rajya Sabha and
# Nepal as three big support cards; 8 grid cards spread across eight
# regions (the duplicate London cards — UK EV sales and Arsenal — moved
# to ALSO; Tashkent boxing and Port Vila fisheries promoted from ALSO
# so the grid is not UK-heavy). No verified number changed.

DAY_NAME = "THURSDAY"
DAY_DATE = "3 DECEMBER 2026"

DECK = ("Kyiv Mall Strike Kills Four \u00b7 November Crosses 2\u00b0C "
        "Heat Mark \u00b7 Nepal Declares 3,915 Missing Dead")

# --- Lead + grid cards -------------------------------------------------
# Each card: number (map pin), kicker, field, region, headline, banner,
# body, why (leads only), source line, tag, illustration key,
# map position (percent across the schematic map panel).
CARDS = [
    dict(n=1, kicker="KYIV", field="War", region="Europe",
         headline="Missile Hits Kyiv Mall Roof \u2014 4 Killed, 26 Injured",
         banner="4 KILLED",
         body="A Thursday-morning strike hit the Oasis shopping centre "
              "in the Obolon district; the mall roof took the hit.",
         why="Shoppers, not soldiers, took the hit.",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="mall",
         pin=(50, 20)),
    dict(n=2, kicker="GLOBAL", field="Climate", region="Global",
         headline="November Crosses 2\u00b0C Heat Mark, A First",
         banner="+2.05\u00b0C",
         body="November averaged 2.05\u00b0C above pre-industrial levels "
              "\u2014 the first month above 2\u00b0C in the Copernicus "
              "record (preliminary).",
         why="The 2\u00b0C ceiling is now in sight.",
         source="Copernicus via AP \u00b7 REPORTED", tag="REPORTED",
         art="climate", pin=None),
    dict(n=3, kicker="NEW DELHI", field="Constitution", region="South Asia",
         headline="Rajya Sabha Passes Delimitation 177\u201365",
         banner="177\u201365",
         body="132nd Amendment passed 15:28 IST; Delimitation Bill "
              "16:04 IST. 242 present, no abstentions; Lok Sabha cap "
              "543 to 850.",
         why="Parliament redrawn after 50 years.",
         source="Informist \u00b7 OFFICIAL", tag="OFFICIAL", art="parliament",
         pin=(63, 40)),
    dict(n=4, kicker="KATHMANDU", field="Disaster", region="South Asia",
         headline="Nepal Declares 3,915 Flood Missing Dead",
         banner="3,915 DECLARED DEAD",
         body="Thursday's ruling on the August glacier floods: 3,292 "
              "Nepalis + 623 foreigners from 19 countries = 3,915 in "
              "all.",
         source="Reuters \u00b7 AP \u00b7 CONFIRMED", tag="CONFIRMED",
         art="flood", pin=(68, 44)),
    dict(n=5, kicker="WASHINGTON", field="Jobs", region="North America",
         headline="US Jobless Claims Fall To 181,000",
         banner="181,000",
         body="Lowest since May 1969; continuing claims 1.730m.",
         source="US Labor Dept \u00b7 OFFICIAL", tag="OFFICIAL",
         art="bars", pin=(19, 40)),
    dict(n=6, kicker="GAZA", field="Humanitarian", region="Middle East",
         headline="Winter Storm Floods 67 Gaza Tent Camps",
         banner="4,902 FAMILIES",
         body="4,902 families hit (4,575 in shelters + 327 outside); "
              "a child drowned Wed.",
         source="Emergency Committee \u00b7 REPORTED", tag="REPORTED",
         art="tents", pin=(54, 40)),
    dict(n=7, kicker="TIANJIN", field="Diplomacy", region="East Asia",
         headline="Kim Jong Un Wraps Three-Day China Visit",
         banner="VISIT ENDS",
         body="Trains home Wed night; first NK state visit in 44 years.",
         source="Reuters \u00b7 REPORTED", tag="REPORTED",
         art="train", pin=(80, 36)),
    dict(n=8, kicker="SPACE", field="Space", region="Space",
         headline="NASA Europa Clipper Completes Earth Flyby",
         banner="20:14 UTC",
         body="Flew by Earth at 20:14 UTC, 3,228 km up, bound for Jupiter.",
         source="NASA \u00b7 OFFICIAL", tag="OFFICIAL",
         art="space", pin=None),
    dict(n=9, kicker="MUMBAI", field="Markets", region="South Asia",
         headline="Sensex Slips A Third Day To 83,367",
         banner="83,367.37",
         body="Sensex \u2212263.32 (\u22120.31%); Nifty 25,648.50 "
              "(\u22120.08%).",
         source="Hindu BusinessLine \u00b7 REPORTED", tag="REPORTED",
         art="chartline", pin=(62, 50)),
    dict(n=10, kicker="LONDON", field="Health", region="Europe",
         headline="NICE Backs Wegovy For Liver Disease",
         banner="62.9%",
         body="62.9% saw inflammation resolve vs 34.3% on placebo "
              "(ESSENCE).",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="pill",
         pin=(47, 33)),
    dict(n=11, kicker="TASHKENT", field="Boxing", region="Central Asia",
         headline="India Take 12 Boxing Medals In Tashkent",
         banner="12 MEDALS",
         body="India's boxers won 12 medals at the Tashkent finals; "
              "none of them gold.",
         source="BFI via IANS \u00b7 REPORTED", tag="REPORTED",
         art="boxing", pin=(66, 34)),
    dict(n=12, kicker="PORT VILA", field="Fisheries", region="Oceania",
         headline="Pacific Albacore Limit Set At 56,096 Tonnes",
         banner="56,096 T",
         body="The Pacific fisheries commission fixes the albacore "
              "catch limit at 56,096 tonnes.",
         source="PINA \u00b7 REPORTED", tag="REPORTED", art="fish",
         pin=(88, 76)),
]

# --- The six-number strip ----------------------------------------------
# Each number carries the number of the card it comes from (superscript).
STRIP = [
    ("+2.05\u00b0C", "NOVEMBER HEAT \u00b7 FIRST MONTH ABOVE 2\u00b0C", 2),
    ("3,915", "NEPAL FLOOD MISSING DECLARED DEAD", 4),
    ("177\u201365", "RAJYA SABHA DELIMITATION VOTE", 3),
    ("181,000", "US JOBLESS CLAIMS \u00b7 LOWEST SINCE 1969", 5),
    ("4,902", "GAZA FAMILIES HIT BY FLOODS", 6),
    ("62.9%", "WEGOVY TRIAL RESPONSE RATE", 10),
]

# --- The day in UTC ------------------------------------------------------
# Every slot is the verified UTC time of an event that also appears as a
# card or an ALSO line on this page. Ascending order.
UTC_SLOTS = [
    ("00:02", "Wegovy NICE draft"),
    ("01:45", "China PMI 51.4"),
    ("09:58", "Rajya Sabha vote"),
    ("13:30", "US jobless claims"),
    ("20:14", "Clipper Earth flyby"),
    ("21:00", "Wall St closes mixed"),
]

# --- ALSO TODAY -----------------------------------------------------------
# (region, field, city tag, one-line brief, source). Numbers in a line
# must add up inside that same line.
ALSO = [
    ("East Asia", "Courts", "SEOUL",
     "Kim Keon Hee's 5-year term finalized; 9 yrs total", "Xinhua"),
    ("East Asia", "Transport", "SEOUL",
     "94,584 vehicles recalled across 18 models", "Yonhap"),
    ("East Asia", "Economy", "BEIJING",
     "RatingDog services PMI 51.4; jobs fall", "Reuters"),
    ("East Asia", "Economy", "TOKYO",
     "Services PMI final 50.9, down from 51.7", "S&P Global"),
    ("East Asia", "Economy", "SEOUL",
     "FX reserves $449.26bn, highest since Apr 2022", "Yonhap"),
    ("East Asia", "Finance", "SEOUL",
     "Crypto firms must report cross-border transfers", "Yonhap"),
    ("South Asia", "Economy", "MUMBAI",
     "India services PMI final 56.0, a 5-month high", "S&P Global"),
    ("Europe", "Economy", "FRANKFURT",
     "Eurozone services PMI 51.4; DE 55.1, IT 49.1", "Reuters"),
    ("Latin America", "Diplomacy", "MONTEVIDEO",
     "Mercosur ministers meet Thu; heads Fri", "Prensa Mercosur"),
    ("Europe", "Culture", "FLORENCE",
     "Uffizi reunites 100+ Medici works", "Uffizi"),
    ("Europe", "Transport", "LONDON",
     "55,104 battery-electric cars registered, +42.2%", "New AutoMotive"),
    ("Europe", "Football", "LONDON",
     "Arsenal held 1\u20131 Wed night; lead cut to four", "Reuters"),
    ("North America", "Markets", "NEW YORK",
     "Wall St mixed: Dow \u22120.20%, S&P +0.06%", "AP"),
    ("North America", "FX", "NEW YORK",
     "Dollar index at a 21-month high, 104.9", "Reuters"),
    ("North America", "Energy", "NEW YORK",
     "Brent settles $92.94 (\u22122.5%); stocks build", "Reuters"),
    ("North America", "Crypto", "NEW YORK",
     "Bitcoin \u221213.66%, worst day since FTX", "CryptoBriefing"),
    ("North America", "NFL", "HOUSTON",
     "Texans' Anderson to play Sunday, vision restored", "Reuters"),
    ("North America", "Cybersecurity", "NEW YORK",
     "AI-assisted hacks hit 100+ company sites", "Reuters"),
    ("Oceania", "Fiscal", "WELLINGTON",
     "Deficit NZ$3.6bn, NZ$1.1bn better than forecast", "Treasury"),
    ("Oceania", "Politics", "BUKA",
     "Toroama vows independence push goes on", "PINA"),
    ("Oceania", "Technology", "SYDNEY",
     "UNSW signs Plug and Play letter for AI centre", "UNSW"),
    ("Oceania", "Science", "SYDNEY",
     "BluebottleWatch: 3-day jellyfish forecasts", "UNSW"),
    ("Southeast Asia", "Trade", "VIETNAM",
     "VSIP 2.0 launched; 30-yr FDI over $32bn (cumul.)", "MFA/VGP"),
    ("Europe", "Chess", "GENEVA",
     "Chess Game 8 drawn; Sindarov leads 5\u20133", "Chess.com"),
    ("North America", "AI", "SAN FRANCISCO",
     "OpenAI models join Grok Build under Wed deal", "Reuters"),
    ("North America", "Chips", "DETROIT",
     "Tesla scraps AI4.5 chip over memory limits", "Reuters"),
    ("Europe", "Weather", "LONDON",
     "43 flood messages active in England", "Environment Agency"),
    ("Africa", "Football", "LAGOS",
     "Hakimi named African Player of the Year, Wed", "Reuters"),
    ("North America", "Law", "WASHINGTON",
     "Trump pardons Joe Louis, announced Wed", "Reuters"),
]

# --- DATE CHECK -----------------------------------------------------------
# Stories other pages sold as Thursday news that were not, each with
# its real date. Checked against this page's own cards before printing.
DATE_CHECK = [
    "Kyiv toll 24 = Wed 2 Dec strikes (later count 25)",
    "Kharkiv bus station, 6 dead \u2014 Wed 2 Dec",
    "Mauritania boat sank Tue 1 Dec: 395 aboard, 224 dead, disputed",
    "SoCal storm = Tue 1 Dec; no Thu alerts",
    "UN Lebanon report Tue 1 Dec (OHCHR)",
    "Lok Sabha 363\u2013166 was Mon 1 Dec (Thu's vote = card 3)",
    "Sensex \u2212852 close Wed 2 Dec (Thu's = card 9)",
    "Brent $96.13 print Wed 2 Dec",
    "Hormuz tanker claim stated Wed 2 Dec re Tue 1 Dec, uncorroborated",
    "India PMI \u201c59.8\u201d = aggregator figure; final 56.0 (ALSO)",
    "Buffett died Mon 1 Dec; SCOTUS + MLB were Wed 2 Dec",
    "Kim\u2013Xi talks Mon\u2013Tue (card 7 = trip home)",
    "\u201cDitwah\u201d Sri Lanka tolls = the 2025 disaster",
    "Eurozone retail sales print Fri 4 Dec 10:00 UTC",
]

NOT_YET_LINE = ("NOT YET: Mercosur heads of state Fri 4 Dec \u00b7 "
                "Chess Game 9 Fri 14:00 UTC \u00b7 RBI rate decision Fri")

PIN_NOTE = ("Pin 10 on London, 11 on Tashkent, 12 on Port Vila; pin 5 "
            "on the US east coast. Pins 2 and 8 have no pin \u2014 global "
            "heat; Clipper over the Atlantic.")

DATE_RULE = ("Every story above happened, or was first reported, on Thursday "
             "3 December 2026 (any time zone); a story whose event fell on "
             "another day says so in its own text, or sits in DATE CHECK.")

HOW_SURE = ("HOW SURE: OFFICIAL = primary document or official release \u00b7 "
            "CONFIRMED = two or more wires \u00b7 REPORTED = one wire \u00b7 "
            "CLAIM = one side says, unverified")

SOURCE_LIST = ("Sources: Reuters \u00b7 AP \u00b7 Copernicus \u00b7 "
               "Informist \u00b7 Hindu "
               "BusinessLine \u00b7 Yonhap \u00b7 Xinhua \u00b7 "
               "IANS \u00b7 S&P Global \u00b7 Uffizi "
               "\u00b7 NZ Treasury \u00b7 PINA "
               "\u00b7 MFA Singapore \u00b7 VGP \u00b7 NASA \u00b7 Chess.com "
               "\u00b7 Environment Agency \u00b7 Prensa Mercosur \u00b7 "
               "CryptoBriefing \u00b7 New AutoMotive \u00b7 US Labor Dept "
               "\u00b7 Gaza Emergency "
               "Committee")
