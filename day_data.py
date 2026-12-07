"""The day's stories: Sunday 6 December 2026 (final set).

Final set: 32 stories - 13 scene cards, then 19 briefs.  Every
figure below was cross-checked against the reporting named in
SRC at build time on the evening of 7 December (JST), as the
news day closed across time zones.  Ranges are stated as ranges:
a multi-day toll is never dressed as one day's.  Badges follow
the fixed legend printed in the image footer:

  CONFIRMED  two or more independent outlets (wire reprints = 1)
  OFFICIAL   an official body's statement
  CLAIM      one side's claim, not independently confirmed
  REPORTED   a single outlet's report
  DATA       official statistics or a data release
  TODAY      an event scheduled for that day

Order inside STORIES is the display order: region by region,
hardest news first inside each region.
"""

DATE_LINE = "SUNDAY 6 DECEMBER 2026"
SUBTITLE = "32 STORIES - 6 REGIONS - EVERY ITEM SOURCED AND BADGED"

# (number, region, headline, detail, source, pin lon/lat, place)
STORIES = [
    (1, "AP", "Barrick halts Reko Diq mine after eight workers killed in hostage attack",
     "Gunmen stormed the Balochistan camp on the night of 4-5 December and killed eight workers, three of them foreign nationals; a soldier also died. Commandos evacuated more than 1,000 employees and killed all seven attackers, and Barrick confirmed the toll on Sunday and suspended all work at the copper-gold project.",
     "Govt of Pakistan / Barrick / AP", (66.6, 29.0), "Reko Diq, Pakistan"),
    (2, "EU", "Russia's week of strikes on Ukraine: UN counts 85 civilians killed since Monday",
     "Saturday's barrage of 25 cruise missiles and 123 drones killed at least 12 people across Ukraine and targeted the Kaniv dam on the Dnipro; Kyiv lost 2 people, with 17 injured. The UN human rights chief called the week's toll shameful: 85 civilians killed and 346 injured since Monday.",
     "UN / Reuters / Ukrainian officials", (30.5, 50.4), "Kyiv, Ukraine"),
    (3, "ME", "Iran says five oil tankers caught fire in the Strait of Hormuz",
     "Iran's Revolutionary Guards said five tankers caught fire after explosions as they tried to pass the strait, the chokepoint for about a fifth of the world's oil. No shipping authority or second source had confirmed any fire by Sunday night, so the claim is badged as a claim.",
     "AFP-Jiji, citing the IRGC", (56.3, 26.6), "Strait of Hormuz"),
    (4, "ME", "US says another American aircraft likely downed the F-16 near Hormuz",
     "The US military said a preliminary assessment points to another US aircraft having brought down the Air Force F-16 near the strait on Friday. The pilot ejected safely and was picked up by an uncrewed surface vessel, in what commanders called a first for a combat rescue.",
     "Reuters / US military", (57.0, 25.5), "Gulf of Oman"),
    (5, "AP", "Fujian orders safety crackdown as tunnel-fire injured stabilise",
     "Doctors said on Sunday that the three most seriously injured passengers are stabilising and the other seven are improving. The fire, in the Jikeng tunnel late on Friday, killed 26 people on a trapped bus; Fujian's party chief has ordered stricter safety measures and police have detained five people, including both drivers.",
     "Xinhua / China Daily", (118.0, 25.4), "Fujian, China"),
    (6, "AM", "US funding expires Friday as Democrats demand Iran-war limits",
     "Government funding runs out on Friday 11 December, and Democrats are demanding that limits on the war against Iran be written into the deal that would keep the government open. Without an agreement in Congress this week, the United States faces a shutdown.",
     "Korea Herald / wires", (-77.0, 38.9), "Washington DC, USA"),
    (7, "EU", "Zaporizhzhia plant reconnected under the ninth IAEA ceasefire",
     "Engineers restored the Zaporizhzhia plant's last external power line under the ninth local ceasefire the IAEA has brokered around the site. The line had been down since 25 November, and the agency called the repair vital for nuclear safety at Europe's largest plant.",
     "IAEA / Kyiv Independent", (34.6, 47.5), "Zaporizhzhia, Ukraine"),
    (8, "ME", "Israel says it killed Hamas's military chief in Gaza",
     "Israel said a strike on the night of Saturday to Sunday killed Nafez Sabih, chief of Hamas's military wing in Gaza; Hamas had not confirmed his death. A separate strike on a Gaza City home killed four Palestinians and injured nine, a hospital source said.",
     "Israeli PM office / hospital source", (34.5, 31.5), "Gaza City"),
    (9, "AF", "Barrow wins a third term in The Gambia's marble count",
     "The electoral commission declared President Adama Barrow the winner on Sunday with 39% of the vote, ahead of Ousainou Darboe on 34.5%. Gambians voted on Saturday by dropping glass marbles into drums, and turnout was 69% of the 1.1 million registered voters.",
     "IEC / Al Jazeera / AP", (-16.6, 13.5), "Banjul, The Gambia"),
    (10, "AP", "Australia swelters past 40C as heat records and fire bans spread",
     "A heat dome over the south-east pushed Sydney's west past 40C during the day, with total fire bans in force and ambulance chiefs warning that heat kills more Australians than any other natural hazard. Ouyen in Victoria was forecast to reach 43C.",
     "ABC / Bureau of Meteorology", (142.3, -35.1), "Ouyen, Australia"),
    (11, "EU", "MI6 chief accuses Russia of sabotage, assassinations and cyber attacks",
     "In her first speech, the new head of MI6 accused Russia of running sabotage, assassinations and cyber attacks across Europe, and warned that conflicts involving Russia, Iran and others are merging into one another and becoming harder to end.",
     "BBC / UK government", (-0.1, 51.5), "London, UK"),
    (12, "AP", "Search for missing flight MH370 resumes in the southern Indian Ocean",
     "A survey vessel has begun a new deep-sea search for Malaysia Airlines flight MH370, which vanished in 2014 with 239 people aboard. Families of the passengers said the hunt for the lost jet is on again in the southern Indian Ocean, twelve years after it disappeared.",
     "Reuters", (95.0, -32.0), "Indian Ocean"),
    (13, "EU", "Trump beats Wu Yize 10-6 to take a third UK snooker title in York",
     "Judd Trump held off a fightback from world champion Wu Yize to win the UK Championship final 10-6 at the York Barbican, collecting the GBP 312,500 first prize. Wu lost the final but will still wake up on Monday as the new world number one.",
     "BBC / WST", (-1.1, 54.0), "York, UK"),
]

# Shorter text for the ten smaller scene cards (4-13): complete
# sentences only, sized to fit without truncation.
SHORT = {
    4: "A US assessment says another American aircraft likely downed the jet; a drone boat rescued the pilot.",
    5: "The ten injured are stabilising, doctors said; five people are detained over the fire that killed 26.",
    6: "Funding expires Friday 11 December; Democrats want Iran-war limits written into the deal.",
    7: "The ninth IAEA ceasefire let crews repair the plant's last power line, down since 25 November.",
    8: "Israel says its strike killed Hamas's military chief; a city strike killed four, a hospital says.",
    9: "Sunday's declared count: Barrow 39%, Darboe 34.5%, in the vote cast with glass marbles and drums.",
    10: "Sydney's west passed 40C as fire bans spread under a heat dome; Ouyen was forecast for 43C.",
    11: "In her first speech, the MI6 chief named Russian sabotage and assassinations across Europe.",
    12: "A survey vessel opened a new deep-sea search for the jet lost in 2014 with 239 people aboard.",
    13: "Trump held off Wu's fightback to win 10-6 and the GBP 312,500 prize; Wu still becomes world No.1.",
}

BADGES = {
    1: "REPORTED", 2: "REPORTED", 3: "CLAIM", 4: "REPORTED",
    5: "CONFIRMED", 6: "REPORTED", 7: "OFFICIAL", 8: "CLAIM",
    9: "OFFICIAL", 10: "REPORTED", 11: "OFFICIAL", 12: "REPORTED",
    13: "REPORTED",
}

WHY = {
    1: "WHY IT MATTERS: the attack strikes at Pakistan's flagship foreign mining project and at investor confidence in Balochistan.",
    2: "WHY IT MATTERS: a week of daylight strikes on cities and dams is wearing down the grid Ukraine needs to survive the winter.",
    3: "WHY IT MATTERS: even an unconfirmed claim of burning tankers can move oil prices and raise the risk of a wider Gulf clash.",
}

BIG_NUMBERS = [
    ("26", "killed in the Fujian tunnel fire"),
    ("85", "civilians killed in Ukraine since Monday (UN)"),
    ("1,000+", "employees evacuated at Reko Diq"),
    ("5", "tankers Iran says caught fire (unconfirmed)"),
    ("39%", "Barrow's share in The Gambia's count"),
    ("43C", "forecast for Ouyen in the heatwave"),
]

REGIONS = [
    ("EUROPE", 7, (196, 154, 44)),
    ("MIDDLE EAST", 7, (178, 84, 60)),
    ("AMERICAS", 7, (84, 120, 178)),
    ("ASIA-PACIFIC", 9, (64, 148, 108)),
    ("AFRICA", 1, (196, 130, 40)),
    ("WORLD", 1, (120, 110, 160)),
]

# (number, region tag, one complete sentence, source)
BRIEFS = [
    (14, "AP", "A surfer in his twenties was killed by a shark near Narooma, Australia's fifth fatal shark attack of 2026.", "AFP / NSW Police"),
    (15, "ME", "A drone struck Riyadh's Faisaliah Tower and the Houthis claimed the attack; Saudi civil defence reported limited damage and no injuries.", "Reuters"),
    (16, "ME", "Hezbollah supporters blocked Beirut's airport road for a sixth day of protests, and more than 80 security personnel have been hurt.", "AFP"),
    (17, "ME", "Gadi Eisenkot faced a midnight deadline to form a government in Israel, with a parliament vote due within seven days if he succeeded.", "Arab News / Kyodo"),
    (18, "ME", "Syria's president al-Sharaa said a security deal with Israel could be signed within days, while ruling out normalisation for now.", "Arab News"),
    (19, "AP", "A US admiral said China's first test of a weapon fired from an orbiting satellite has lifted the veil on space warfare.", "AFP via Korea Herald"),
    (20, "AP", "Chinese coast guard ships entered the waters off the Senkaku Islands for the 21st day this year, Japan's coast guard said.", "Kyodo via Chunichi"),
    (21, "AP", "Spurious liquor has killed 37 people in India, and police have arrested 308 people in the crackdown that followed.", "Kyodo / Odisha press"),
    (22, "AP", "The reported death toll from violence and flooding in Indonesia's Papua rose to 62, local officials said.", "Horizon roundup"),
    (23, "EU", "Three migrants died in the English Channel over two days as small-boat crossings continued in winter weather.", "Horizon roundup"),
    (24, "EU", "Greece took its national tax website offline after a cyber attack, the digital governance ministry said.", "BBC"),
    (25, "EU", "France is halving the tourist visas it grants to Russian citizens, officials in Paris said.", "Roundup / AFP"),
    (26, "AM", "The Patriots beat the Bills 26-24 in Foxborough on Sunday, ending Buffalo's seven-game winning streak.", "Reuters / Field Level Media"),
    (27, "AM", "Senate Democrat Chuck Schumer will retire in 2028, ending a run in Congress of nearly fifty years.", "New York Times"),
    (28, "AM", "Attackers pelted Maria Corina Machado's convoy with stones and bottles in western Venezuela, and nobody was reported hurt.", "Reuters via roundup"),
    (29, "AM", "Former US security adviser John Bolton was sentenced to prison, closing a case that ran through the autumn.", "CNN via Japanese press"),
    (30, "AM", "El Nino rains have flooded parts of Ecuador 119 times since August, and two emergency shelters have opened in Esmeraldas.", "El Universo via roundup"),
    (31, "WD", "Findings by OpenAI and Anthropic on AI-assisted attacks have prompted an official US warning on encryption.", "BBC / Vietnam News"),
    (32, "AM", "Flood warnings were lifted across Southern California on Sunday, but mudslide warnings stayed by the burn scars.", "weather.com / NWS"),
]

PINS = {s[0]: (s[5][0], s[5][1], s[6]) for s in STORIES}
PINS.update({
    14: (150.1, -36.2, "Narooma, Australia"),
    15: (46.7, 24.7, "Riyadh, Saudi Arabia"),
    16: (35.5, 33.9, "Beirut, Lebanon"),
    17: (34.9, 32.1, "Jerusalem"),
    18: (36.3, 33.5, "Damascus, Syria"),
    19: (116.4, 39.9, "Beijing, China"),
    20: (123.5, 25.9, "Senkaku Islands"),
    21: (85.1, 19.8, "Odisha, India"),
    22: (138.0, -4.0, "Papua, Indonesia"),
    23: (1.5, 50.9, "English Channel"),
    24: (23.7, 38.0, "Athens, Greece"),
    25: (2.35, 48.9, "Paris, France"),
    26: (-71.3, 42.1, "Foxborough, USA"),
    27: (-73.9, 42.7, "New York state, USA"),
    28: (-71.7, 10.6, "Maracaibo, Venezuela"),
    29: (-77.1, 39.0, "Maryland, USA"),
    30: (-79.7, 1.0, "Esmeraldas, Ecuador"),
    31: (-122.4, 37.8, "San Francisco, USA"),
    32: (-118.2, 34.1, "Los Angeles, USA"),
})

# Timeline: only two entries carry a Z time, because only those
# two have a sourced clock time (see production-log.md).  The
# other six are shown in order only, with no time label: their
# earlier labels were invented, and the Fujian fire's 03Z was
# flatly wrong (the fire began 15:50Z on 4 December).
TIMELINE = [
    ("", "plant power line restored"),
    ("", "Fujian tunnel fire"),
    ("", "Ukraine counts Saturday's toll"),
    ("", "Iran's Hormuz claim"),
    ("", "funding fight in Congress"),
    ("", "drone hits Riyadh tower"),
    ("18Z", "Gambia result declared"),
    ("22Z", "Trump takes the UK title"),
]

EXCLUDED = [
    "Gambia's polling day itself (held 5 December; only Sunday's declared result is in)",
    "The Reko Diq attack itself, begun on the night of 4-5 December (Sunday's toll and halt are in)",
    "UK Championship semi-finals, played on 5 December",
    "The Nobel Prize ceremonies, which take place on 10 December",
]

LEGEND = ("BADGES: CONFIRMED = 2+ independent outlets  |  OFFICIAL = an official body's statement  |  "
          "CLAIM = one side's claim, unconfirmed  |  REPORTED = a single outlet  |  "
          "DATA = official statistics  |  TODAY = scheduled for the day")

FOOTER = ("Checked against wire, official and broadcaster reporting published for Sunday 6 December 2026. "
          "Claims are badged as claims; multi-day tolls are labelled with their range.")
