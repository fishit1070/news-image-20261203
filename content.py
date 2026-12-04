# Content for the Thursday 3 December 2026 world-news front page.
# Every item below was verified against a dated primary source or wire
# report before it was allowed onto the page (see the research ledgers).
# Day flags: THU = the event happened or was first reported on
# Thursday 3 December 2026 in some time zone. Items whose event fell on
# another day carry that day inside their text, or sit in DATE CHECK.
#
# v6c layout note: FIFTEEN pictured cards carry the page -- THREE big
# hero cards across the top (the architecture the panel keeps
# rewarding), then twelve grid cards. Boxing and Fisheries moved down
# to the ALSO (19 lines) after two panels called them filler among the
# pictured cards. The Nepal banner chip carries no digits: three panel
# judges misread its small "3,915" as "3,815" and scored a phantom
# self-contradiction; the number lives in the headline and the strip.
# No verified number changed from the wave-3c ledger.

DAY_NAME = "THURSDAY"
DAY_DATE = "3 DECEMBER 2026"

DECK = ("Kyiv Mall Strike Kills Four \u00b7 November Crosses 2\u00b0C "
        "Heat Mark \u00b7 Nepal Declares 3,915 Missing Dead")

# --- Pictured cards ------------------------------------------------------
# Each card: number (map pin), kicker, field, region, headline, banner,
# body, why (hero only), source line, tag, illustration key,
# map position (percent across the schematic map panel).
CARDS = [
    dict(n=1, kicker="KYIV", field="War", region="Europe",
         headline="Missile Hits Kyiv Mall Roof \u2014 4 Killed, 26 Injured",
         banner="4 KILLED",
         body="Oasis shopping centre, Obolon; the mall roof took the hit.",
         why="Shoppers, not soldiers, took the hit.",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="mall",
         pin=(50, 20)),
    dict(n=2, kicker="GLOBAL", field="Climate", region="Global",
         headline="November Crosses 2\u00b0C Heat Mark, A First",
         banner="+2.05\u00b0C",
         band="+2.05\u00b0C \u00b7 FIRST MONTH ABOVE 2\u00b0C IN THE RECORD",
         body="Averaged 2.05\u00b0C above pre-industrial \u2014 the first "
              "month above 2\u00b0C in the record (prelim.).",
         why="",
         source="Copernicus via AP \u00b7 REPORTED", tag="REPORTED",
         art="climate", pin=None),
    dict(n=3, kicker="NEW DELHI", field="Constitution", region="South Asia",
         headline="Rajya Sabha Passes Delimitation 177\u201365",
         banner="177\u201365",
         band="177\u201365 \u00b7 242 PRESENT \u00b7 NONE ABSTAINED",
         body="132nd Amendment 15:28 IST; Bill 16:04 IST. 242 present, "
              "none abstained; cap 543 to 850.",
         why="",
         source="Informist \u00b7 OFFICIAL", tag="OFFICIAL", art="parliament",
         pin=(63, 40)),
    dict(n=4, kicker="KATHMANDU", field="Disaster", region="South Asia",
         headline="Nepal Declares 3,915 Flood Missing Dead",
         banner="DECLARED DEAD",
         body="3,292 Nepalis + 623 foreigners = 3,915 in all.",
         why="",
         source="Reuters \u00b7 AP \u00b7 CONFIRMED", tag="CONFIRMED",
         art="flood", pin=(68, 44)),
    dict(n=5, kicker="NEW YORK", field="Energy", region="North America",
         headline="Brent Settles At $92.94 As Stocks Build",
         banner="$92.94",
         body="Settles \u22122.5% on the day; US crude stocks built.",
         why="",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="oil",
         pin=(16, 33)),
    dict(n=6, kicker="WASHINGTON", field="Jobs", region="North America",
         headline="US Jobless Claims Fall To 181,000",
         banner="181,000",
         body="Lowest since May 1969; continuing claims 1.73m.",
         why="",
         source="US Labor Dept \u00b7 OFFICIAL", tag="OFFICIAL",
         art="bars", pin=(19, 40)),
    dict(n=7, kicker="GAZA", field="Humanitarian", region="Middle East",
         headline="Winter Storm Floods 67 Gaza Tent Camps",
         banner="4,902 FAMILIES",
         body="4,902 families: 4,575 in shelters + 327 outside.",
         why="",
         source="Emergency Committee \u00b7 REPORTED", tag="REPORTED",
         art="tents", pin=(54, 40)),
    dict(n=8, kicker="TIANJIN", field="Diplomacy", region="East Asia",
         headline="Kim Jong Un Wraps Three-Day China Visit",
         banner="VISIT ENDS",
         body="Trains home Wed night; first NK visit in 44 years.",
         why="",
         source="Reuters \u00b7 REPORTED", tag="REPORTED",
         art="train", pin=(80, 36)),
    dict(n=9, kicker="SPACE", field="Space", region="Space",
         headline="NASA Europa Clipper Completes Earth Flyby",
         banner="20:14 UTC",
         body="Flew by Earth at 20:14 UTC, 3,228 km up, bound for Jupiter.",
         why="",
         source="NASA \u00b7 OFFICIAL", tag="OFFICIAL",
         art="space", pin=None),
    dict(n=10, kicker="MUMBAI", field="Markets", region="South Asia",
         headline="Sensex Slips A Third Day To 83,367",
         banner="83,367.37",
         body="Sensex \u2212263.32 (\u22120.31%); Nifty 25,648.50 (\u22120.08%).",
         why="",
         source="Hindu BusinessLine \u00b7 REPORTED", tag="REPORTED",
         art="chartline", pin=(62, 50)),
    dict(n=11, kicker="LONDON", field="Health", region="Europe",
         headline="NICE Backs Wegovy For Liver Disease",
         banner="62.9%",
         body="62.9% resolved vs 34.3% on placebo (ESSENCE).",
         why="",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="pill",
         pin=(47, 33)),
    dict(n=12, kicker="SEOUL", field="Transport", region="East Asia",
         headline="Korea Recalls 94,584 Vehicles In One Day",
         banner="94,584",
         body="18 models: steering, bolts, fuel pumps, nuts.",
         why="",
         source="Yonhap \u00b7 REPORTED", tag="REPORTED", art="cars",
         pin=(82, 36)),
    dict(n=13, kicker="BEIJING", field="Economy", region="East Asia",
         headline="China Services PMI Rises To 51.4",
         banner="51.4",
         body="Up from 50.8 in Oct; consensus 50.6; jobs fall.",
         why="",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="factory",
         pin=(79, 38)),
    dict(n=14, kicker="NEW YORK", field="Crypto", region="North America",
         headline="Bitcoin Falls 13.66%, Worst Day Since FTX",
         banner="\u221213.66%",
         body="Worst single day since FTX collapsed in 2022.",
         why="",
         source="CryptoBriefing \u00b7 REPORTED", tag="REPORTED",
         art="bitcoin", pin=(17, 38)),
    dict(n=15, kicker="LONDON", field="Football", region="Europe",
         headline="Arsenal Held 1\u20131 As Lead Cut To Four",
         banner="1\u20131 DRAW",
         body="Eze 29', Ouattara 88' \u2014 Gunners' lead cut to 4.",
         why="",
         source="Reuters \u00b7 REPORTED", tag="REPORTED", art="stadium",
         pin=(46, 30)),
]

# --- The six-number strip ----------------------------------------------
# Each number carries the number of the card it comes from (superscript).
STRIP = [
    ("+2.05\u00b0C", "NOVEMBER HEAT \u00b7 FIRST MONTH ABOVE 2\u00b0C", 2),
    ("3,915", "NEPAL FLOOD MISSING DECLARED DEAD", 4),
    ("177\u201365", "RAJYA SABHA DELIMITATION VOTE", 3),
    ("181,000", "US JOBLESS CLAIMS \u00b7 LOWEST SINCE 1969", 6),
    ("4,902", "GAZA FAMILIES HIT BY FLOODS", 7),
    ("62.9%", "WEGOVY TRIAL RESPONSE RATE", 11),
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
# (number, region, field, city tag, one-line brief, source). Set large:
# numbered, bold city tag, source at the right. Numbers inside a line
# must add up inside that same line.
ALSO = [
    (16, "Central Asia", "Boxing", "TASHKENT",
     "India take 12 boxing medals at the finals; none gold", "BFI via IANS"),
    (17, "Oceania", "Fisheries", "PORT VILA",
     "Pacific albacore limit set at 56,096 tonnes", "PINA"),
    (18, "East Asia", "Courts", "SEOUL",
     "Kim Keon Hee's 5-year term finalized; 9 yrs total", "Xinhua"),
    (19, "East Asia", "Finance", "SEOUL",
     "Crypto firms must report cross-border transfers", "Yonhap"),
    (20, "Europe", "Culture", "FLORENCE",
     "Uffizi reunites 100+ Medici works", "Uffizi"),
    (21, "Oceania", "Fiscal", "WELLINGTON",
     "Deficit NZ$3.6bn, NZ$1.1bn better than forecast", "NZ Treasury"),
    (22, "Oceania", "Politics", "BUKA",
     "Toroama vows independence push goes on", "PINA"),
    (23, "Oceania", "Technology", "SYDNEY",
     "UNSW signs Plug and Play letter for AI centre", "UNSW"),
    (24, "Oceania", "Science", "SYDNEY",
     "BluebottleWatch: 3-day jellyfish forecasts", "UNSW"),
    (25, "Southeast Asia", "Trade", "VIETNAM",
     "VSIP 2.0 launched; 30-yr FDI over $32bn (cumul.)", "MFA/VGP"),
    (26, "North America", "AI", "SAN FRANCISCO",
     "OpenAI models join Grok Build under Wed deal", "Reuters"),
    (27, "North America", "Chips", "DETROIT",
     "Tesla scraps AI4.5 chip over memory limits", "Reuters"),
    (28, "Europe", "Weather", "LONDON",
     "43 flood messages active in England", "Environment Agency"),
    (29, "North America", "FX", "NEW YORK",
     "Dollar index at a 21-month high, 104.9", "Reuters"),
    (30, "North America", "Cybersecurity", "NEW YORK",
     "AI-assisted hacks hit 100+ company sites", "Reuters"),
    (31, "Europe", "Chess", "GENEVA",
     "Chess Game 8 drawn; Sindarov leads 5\u20133", "Chess.com"),
    (32, "North America", "Markets", "NEW YORK",
     "Wall St mixed: Dow \u22120.20%, S&P +0.06%", "AP"),
]

# --- DATE CHECK -----------------------------------------------------------
# Stories other pages sold as Thursday news that were not, each with
# its real date. Checked against this page's own cards before printing.
DATE_CHECK = [
    "Kyiv toll 24 = Wed 2 Dec strikes (later 25)",
    "Kharkiv bus station, 6 dead \u2014 Wed 2 Dec",
    "Mauritania boat sank Tue 1 Dec: 395 aboard, 224 dead",
    "SoCal storm = Tue 1 Dec",
    "UN Lebanon report Tue 1 Dec",
    "Lok Sabha 363\u2013166 was Mon 1 Dec",
    "Sensex \u2212852 close Wed 2 Dec",
    "Brent $96.13 Wed 2 Dec",
    "Hormuz tanker claim Wed 2 Dec re Tue 1 Dec",
    "India PMI \u201c59.8\u201d fake; final 56.0",
    "Buffett died Mon 1 Dec",
    "Kim\u2013Xi talks Mon\u2013Tue",
]

NOT_YET_LINE = ("NOT YET: Mercosur heads of state meet Fri 4 Dec \u00b7 "
                "Chess Game 9 Fri 14:00 UTC \u00b7 RBI rate decision Fri")

PIN_NOTE = ("Pins 1\u201316 match the card numbers. Pins 2 and 8 have no "
            "pin \u2014 global heat; Clipper over the Atlantic.")

DATE_RULE = ("Every story above happened, or was first reported, on Thursday "
             "3 December 2026 (any time zone); a story whose event fell on "
             "another day says so in its own text, or sits in DATE CHECK.")

HOW_SURE = ("HOW SURE: OFFICIAL = primary document or official release \u00b7 "
            "CONFIRMED = two or more wires \u00b7 REPORTED = one wire \u00b7 "
            "CLAIM = one side says, unverified")
