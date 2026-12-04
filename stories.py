"""What the page says: the news of Thursday 3 December 2026, checked story by story.

Every story here happened, or was first reported, on 3 December 2026 (any time zone). Each
carries its outlets and how sure the reporting is:
  OFFICIAL   an authority's own word, count or data
  CONFIRMED  two or more outlets
  REPORTED   one outlet, or a count still moving
  CLAIM      one side's word, unverified
Stories that other pages filed under 3 December but that belong to another day are named in
DATE_CHECK instead of being shown as the day's news. The header's counts (stories, regions,
fields) are computed from the lists below, so they can never disagree with the page.
"""

DECK = ("Russia strikes a Kyiv mall · Houthi missile debris hits Riyadh · India votes for an 850-seat house · "
        "Ethiopia turns presidential · bitcoin sinks 14%")

# (figure, what it counts, story number it comes from)
NUMBERS = [
    ("4+", "killed in a Kyiv mall strike", "1"),
    ("850", "seats for India's lower house", "3"),
    ("3,915", "Nepal flood missing declared dead", "6"),
    ("−14%", "bitcoin at its worst, $50,800", "8"),
    ("181K", "US jobless claims, a 1969 low", "12"),
    ("3,228", "km: Europa Clipper over Earth", "13"),
]

# (time UTC, what happened) -- each one is a story on the page
TIMELINE = [
    ("02:21", "Mackay quake"),
    ("~03:00", "Seoul ruling"),
    ("06:50", "Kyiv mall hit"),
    ("09:00", "India vote · El Niño"),
    ("13:30", "US jobless data"),
    ("15:00", "Huang at Senate"),
    ("20:14", "Clipper flyby"),
]

REGIONS = {  # name on the tally bar -> colour
    "Europe": "#2f5d9e", "Ukraine/Russia": "#1f4e8c", "Middle East": "#a3191b", "E. Africa": "#b9770e",
    "S. Africa": "#946010", "South Asia": "#c2571a", "East Asia": "#6d3fa0", "SE Asia": "#1f8a70",
    "Oceania": "#0e7c99", "N. America": "#38475e", "Latin America": "#3f7d20", "Caribbean": "#7d5a1e",
    "Global": "#4a4a4a", "Space": "#13213a",
}

# The thirteen drawn stories. pin = map key text; lonlat = where its pin goes (None: not on the map).
DRAWN = [
    dict(scene="kyiv_mall", region="Ukraine/Russia", field="War", kicker="Europe · War", place="Kyiv",
         badge="AT LEAST 4 KILLED",
         head="Russian strike hits a Kyiv mall in daylight",
         fact="Hit with no air-raid alert on: **at least 4 killed, 26 hurt** in Obolon. Germany summons Russia's "
              "envoy over its damaged embassy.",
         src="AP · Kyiv Independent · Reuters", tier="CONFIRMED", pin="Kyiv", lonlat=(30.5, 50.45)),
    dict(scene="riyadh_missile", region="Middle East", field="War", kicker="Middle East · War", place="Riyadh",
         badge="4 HURT IN OLAYA",
         head="Houthi missile debris tears into a Riyadh tower",
         fact="Saudi forces shot the cruise missile down; **debris hit an office tower, 4 hurt**. The Houthis claim "
              "four attacks on the kingdom.",
         src="AFP · Al Jazeera", tier="CONFIRMED", pin="Riyadh", lonlat=(46.7, 24.7)),
    dict(scene="india_seats", region="South Asia", field="Parliament", kicker="South Asia · Politics", place="New Delhi",
         badge="550 → 850 SEATS",
         head="India votes to grow its lower house to 850 seats",
         fact="The upper house passed the amendment **177–65**, two days after the lower house. Half the states must "
              "now ratify it.",
         src="AP · Reuters · The Hindu", tier="CONFIRMED", pin="New Delhi", lonlat=(77.2, 28.6)),
    dict(scene="ethiopia_vote", region="E. Africa", field="Constitution", kicker="Africa", place="Addis Ababa",
         badge="NEW SYSTEM",
         head="Ethiopia's MPs vote for a presidential system",
         fact="**Abiy Ahmed** is to be sworn in as president in April 2027.",
         src="Reuters · BBC", tier="CONFIRMED", pin="Addis Ababa", lonlat=(38.7, 9.0)),
    dict(scene="denmark_france", region="Europe", field="Defence", kicker="Europe", place="Paris",
         badge="NUCLEAR PACT",
         head="Denmark joins France's nuclear deterrent",
         fact="Frederiksen and Macron sign; **no warheads on Danish soil**.",
         src="Reuters", tier="REPORTED", pin="Paris / Copenhagen", lonlat=(5.0, 52.0)),
    dict(scene="nepal_dead", region="South Asia", field="Disaster", kicker="South Asia", place="Kathmandu",
         badge="3,915 DEAD",
         head="Nepal declares its August flood missing dead",
         fact="**3,292 Nepalis, 623 foreigners**; families can now claim aid.",
         src="Govt of Nepal · AFP", tier="OFFICIAL", pin="Kathmandu", lonlat=(85.3, 27.7)),
    dict(scene="korea_court", region="East Asia", field="Courts", kicker="East Asia", place="Seoul",
         badge="5 YEARS, FINAL",
         head="Kim Keon Hee's jail term made final",
         fact="Bribery verdict final for the wife of ousted president **Yoon**.",
         src="AP · Reuters", tier="CONFIRMED", pin="Seoul", lonlat=(127.0, 37.5)),
    dict(scene="bitcoin_crash", region="Global", field="Markets", kicker="Markets", place="Global",
         badge="−14% AT WORST",
         head="Bitcoin plunges to a two-year low",
         fact="Fell as much as **14%**, to about $50,800, on AI code-breaking fears.",
         src="Bloomberg · CNBC", tier="CONFIRMED", pin="Global", lonlat=None),
    dict(scene="el_nino", region="Global", field="Climate", kicker="Climate", place="Geneva",
         badge="STRONGEST ON RECORD",
         head="WMO: this El Niño is the strongest since 1950",
         fact="Pacific heat peaks **Dec–Jan** and should last into early 2027.",
         src="WMO", tier="OFFICIAL", pin="Pacific (El Niño)", lonlat=(-140.0, 0.0)),
    dict(scene="venezuela_return", region="Latin America", field="Politics", kicker="Latin America", place="Caracas",
         badge="HOME FROM EXILE",
         head="Edmundo González flies home to Venezuela",
         fact="The 2024 opposition candidate left Madrid; **landed 21:15 local**.",
         src="AP · EFE", tier="CONFIRMED", pin="Caracas", lonlat=(-66.9, 10.5)),
    dict(scene="gaza_storm", region="Middle East", field="Humanitarian", kicker="Middle East", place="Gaza",
         badge="20,000+ TENTS HIT",
         head="Storm floods Gaza's tent camps; a boy, 5, drowns",
         fact="**4,902 families** hit. Up to 500 foreign troops to enter in 60 days.",
         src="Al Jazeera · Reuters", tier="CONFIRMED", pin="Gaza", lonlat=(34.4, 31.4)),
    dict(scene="jobless_chart", region="N. America", field="Economy", kicker="N. America", place="Washington",
         badge="LOWEST SINCE 1969",
         head="US jobless claims fall to 181,000",
         fact="Down **10,000** on the week; forecasts were 195,000.",
         src="US Labor Dept", tier="OFFICIAL", pin="Washington", lonlat=(-77.0, 38.9)),
    dict(scene="europa_clipper", region="Space", field="Space", kicker="Space", place="Over Earth",
         badge="20:14 UTC",
         head="NASA's Europa Clipper swings past Earth",
         fact="Passed **3,228 km** up, bound for Jupiter's moon Europa.",
         src="NASA", tier="OFFICIAL", pin="Flyby, not pinned", lonlat=None),
]

# The rest of the day: (region, field, place, what happened, source, tier)
ALSO = [
    ("N. America", "Tech", "Washington", "Senate grills Nvidia's Huang", "CNBC · NBC", "CONFIRMED"),
    ("N. America", "Energy", "Washington", "Trump signs permitting overhaul", "White House", "OFFICIAL"),
    ("N. America", "Justice", "Washington", "Trump grants 63 clemencies", "White House", "OFFICIAL"),
    ("Europe", "Diplomacy", "Berlin", "Russian envoy summoned over embassy", "Reuters", "OFFICIAL"),
    ("Europe", "Migration", "Brussels", "EU, Norway tighten visas for Russians", "Reuters", "REPORTED"),
    ("Europe", "Tech", "Brussels", "EU: Meta failed to stop scam ads", "EU Comm.", "OFFICIAL"),
    ("Europe", "Religion", "Vatican", "Panel: many nuns, friars abused", "Vatican News", "CONFIRMED"),
    ("Europe", "Politics", "Paris", "MPs vote 134–0 on Haiti's 1825 debt", "Haitian Times", "REPORTED"),
    ("Europe", "Diplomacy", "Lugano", "OSCE ministers meet, split on Ukraine", "Reuters", "CONFIRMED"),
    ("Ukraine/Russia", "Diplomacy", "Moscow", "UK, French envoys summoned over call", "Reuters", "REPORTED"),
    ("Ukraine/Russia", "War", "Tatarstan", "Ukraine: drones hit Taneco refinery", "Kyiv Indep.", "CLAIM"),
    ("Ukraine/Russia", "Crime", "Belgrade", "Two Russians held in crypto-laundering raid", "AP", "REPORTED"),
    ("Ukraine/Russia", "Space", "Plesetsk", "Soyuz lofts Russia's Rassvet satellites", "TASS", "CONFIRMED"),
    ("Middle East", "Military", "Saudi Arabia", "Syrian navy chief among 4 dead", "Reuters", "CONFIRMED"),
    ("Middle East", "Politics", "Jerusalem", "6 Bennett MPs split to court Eisenkot", "Al Jazeera", "REPORTED"),
    ("Middle East", "Transport", "Tel Aviv", "Flydubai flights to Israel resume", "Al Jazeera", "CONFIRMED"),
    ("Middle East", "War", "Yemen", "Govt: Houthi drone kills 4 children in Lahij", "Al Jazeera", "CLAIM"),
    ("E. Africa", "Diplomacy", "Khartoum", "Sudan hails UAE's exit from the Quad", "allAfrica", "CONFIRMED"),
    ("S. Africa", "Crime", "Cape Town", "Police count 122 bodies in funeral fraud", "AP", "CONFIRMED"),
    ("S. Africa", "Politics", "Pretoria", "Ramaphosa: coalition's fate is up to DA", "News24", "REPORTED"),
    ("South Asia", "Politics", "Dhaka", "Hasina says return may slip to 31 Dec", "Al Jazeera", "CONFIRMED"),
    ("South Asia", "Disaster", "Sylhet", "Mall fire kills 1, injures about 15", "Daily Star", "CONFIRMED"),
    ("East Asia", "Diplomacy", "Pyongyang", "Kim Jong Un ends state visit to China", "Reuters", "CONFIRMED"),
    ("East Asia", "Culture", "UNESCO", "N. Korea's taekwondo added to heritage list", "AFP", "CONFIRMED"),
    ("East Asia", "Sport", "Beijing", "Zhang Zhanshuo's 400m world record", "AP · CBC", "CONFIRMED"),
    ("SE Asia", "Unrest", "Papua", "Unrest toll in Jayapura, Paniai at least 38", "Amnesty", "REPORTED"),
    ("SE Asia", "Courts", "Kuala Lumpur", "Muhyiddin acquitted of sedition", "Reuters", "CONFIRMED"),
    ("SE Asia", "Mining", "Jakarta", "Prabowo claims $200bn rare-earth find", "Reuters", "CLAIM"),
    ("Oceania", "Weather", "Sydney", "Record December heat passes 41C", "ABC", "CONFIRMED"),
    ("Oceania", "Disaster", "Mackay", "M5.3 quake off Queensland coast", "Geosci. Aust.", "OFFICIAL"),
    ("Oceania", "Security", "Canberra", "ASIO warns of copycat threat at Hanukkah", "ABC", "OFFICIAL"),
    ("Latin America", "Crime", "Mexico", "Four mayors held in extortion sweep", "Bloomberg", "CONFIRMED"),
    ("Latin America", "Security", "Brasília", "Security put into the constitution", "Senado · EFE", "OFFICIAL"),
    ("Latin America", "Mining", "Argentina", "BHP, Lundin back $8.7bn Vicuña mine", "BHP", "OFFICIAL"),
    ("Caribbean", "Security", "Port-au-Prince", "Forces retake Carrefour power plant", "AP", "CONFIRMED"),
    ("N. America", "Climate", "Ottawa", "Carney: Canada will miss 2030 target", "CBC · AP", "CONFIRMED"),
    ("Global", "Energy", "Oil", "Brent falls 2.5% to $92.94", "Bloomberg", "CONFIRMED"),
    ("Global", "Nature", "IUCN", "Sei whale, Arabian oryx recover on Red List", "IUCN", "OFFICIAL"),
    ("Global", "Sport", "Chess", "Game 8 drawn; Sindarov leads 5–3", "ChessBase", "CONFIRMED"),
    ("Ukraine/Russia", "Security", "Moscow", "Kremlin warns Poland over downing missiles", "Interfax", "REPORTED"),
    ("Ukraine/Russia", "Defence", "Kyiv", "Zelensky: Patriot interceptors still awaited", "Kyiv Indep.", "CONFIRMED"),
    ("N. America", "Markets", "Wall St", "S&P +0.1%, Dow −0.2%; chip stocks +3.9%", "AP", "CONFIRMED"),
    ("N. America", "Elections", "Ohio", "Recount starts after 2,567 ballots missed", "AP", "CONFIRMED"),
    ("Caribbean", "Sport", "Bahamas", "Tiger Woods returns with a 77", "CBS Sports", "CONFIRMED"),
    ("Latin America", "Science", "Lima", "700-year-old Chancay burials unearthed", "AFP", "REPORTED"),
]

DATE_CHECK = ("Filed elsewhere as Thursday's news, but not 3 December: **1 Dec** Senegal boat off Mauritania · DR Congo "
              "flight to Burundi · UN Lebanon report. **2 Dec** Ukraine's 24 dead · Kyiv embassy hit · NSA crypto notice · "
              "Copernicus November data · Pope on church fires · Epstein vote. Sri Lanka's 355 flood dead are Dec 2025.")

FOOTNOTE = "scenes are drawings, not photos · times UTC"


# When the list has room for fewer lines than ALSO holds, these go first (they are the day's
# least consequential items), so a shorter page keeps the stronger stories.
DROP_FIRST = [
    "Kremlin warns Poland over downing missiles", "Zelensky: Patriot interceptors still awaited",
    "Govt: Houthi drone kills 4 children in Lahij", "Ramaphosa: coalition's fate is up to DA",
    "Soyuz lofts Russia's Rassvet satellites", "Recount starts after 2,567 ballots missed",
    "700-year-old Chancay burials unearthed", "ASIO warns of copycat threat at Hanukkah",
    "Ukraine: drones hit Taneco refinery",
]


def shown_also(n):
    """The first n list items to print, in page order, after dropping the weakest ones to fit."""
    keep = list(ALSO)
    for text in DROP_FIRST:
        if len(keep) <= n:
            break
        keep = [a for a in keep if a[3] != text]
    return keep[:n]


def all_stories(also):
    for s in DRAWN:
        yield s["region"], s["field"]
    for a in also:
        yield a[0], a[1]


def region_tally(also):
    counts = {}
    for region, _ in all_stories(also):
        counts[region] = counts.get(region, 0) + 1
    return [(r, counts[r], c) for r, c in REGIONS.items() if counts.get(r)]


def topline(also):
    regions = {r for r, _ in all_stories(also)}
    fields = {f for _, f in all_stories(also)}
    n = len(DRAWN) + len(also)
    return "%d DATED STORIES · %d REGIONS · %d FIELDS · ALL FROM THURSDAY 3 DEC 2026 · TIMES UTC" % (n, len(regions), len(fields))
