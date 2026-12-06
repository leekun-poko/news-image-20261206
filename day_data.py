"""The day's stories: Sunday 6 December 2026 (v1 set).

Every entry was reported on 6 December 2026, or first surfaced in
that day's news cycle in at least one time zone.  Stories 1-13 carry
a scene, an article paragraph and a verification badge; stories
14-36 run as sourced briefs.  `src` names the outlet(s) the item
was checked against during research on 6 December (JST).  The set
is refreshed once the day has ended everywhere.
"""

# (number, region, headline, detail, source)
STORIES = [
    (1, "ASIA-PACIFIC", "Militants storm Pakistan's Reko Diq mine; 8 workers killed",
     "Baloch militants stormed the camp of the Reko Diq copper-gold project in Pakistan's Balochistan province, killing eight workers - three of them foreign nationals - and seizing hostages before security forces retook the site and freed more than 950 people. All seven attackers were killed, officials said, in one of the deadliest attacks yet on Pakistan's flagship mining project.",
     "BBC / Reuters / AP"),
    (2, "EUROPE", "Russian daytime strikes on Kyiv kill 15 in two days",
     "Russian daytime strikes on Kyiv have killed at least fifteen people in two days, damaging the German embassy building and the British ambassador's residence, Ukrainian officials said. The EU said the pattern of attacks on the capital and its civilian districts could amount to war crimes, as a fourth straight day of strikes hit homes and a shopping centre.",
     "Kyiv Independent / EU statement"),
    (3, "MIDDLE EAST", "Iran says five tankers caught fire in the Strait of Hormuz",
     "Iran's Revolutionary Guards said five oil tankers exploded and caught fire east of the Strait of Hormuz while transferring crude between vessels, a claim carried by state media and AFP. The report, which Washington has not confirmed, lands in the world's most sensitive oil chokepoint and was still unverified as markets watched for independent confirmation.",
     "AFP-Jiji / IRGC statement"),
    (4, "MIDDLE EAST", "US F-16 goes down near Hormuz; pilot saved by drone boat",
     "A US Air Force F-16 went down near the Strait of Hormuz off Oman, and its pilot was rescued by an uncrewed drone boat, US officials said. Japanese and wire reporting raised the possibility of friendly fire as investigators worked to establish what brought the jet down in one of the most watched waterways on earth.",
     "Jist / Kyodo"),
    (5, "ASIA-PACIFIC", "Truck fire in China highway tunnel kills 26",
     "A truck tyre caught fire shortly before midnight in the Jikeng tunnel in China's Fujian province, trapping a bus and other vehicles in smoke and killing twenty-six people. The blaze turned a routine night crossing into one of China's deadliest road disasters of the year, and investigators are examining the tunnel's ventilation and escape routes.",
     "Jist / AFP via press"),
    (6, "AMERICAS", "US military executes Fort Hood gunman by firing squad",
     "The US Army executed Nidal Hasan, the former major who killed thirteen people at Fort Hood in 2009, by firing squad - the first US military execution since 1961. The Supreme Court declined to pause the sentence, and the case has reopened argument in the United States over military capital punishment, unused for sixty-five years.",
     "BBC / AP / Kyodo"),
    (7, "EUROPE", "Zaporizhzhia plant reconnected under 9th IAEA ceasefire",
     "A ninth local ceasefire brokered by the IAEA let repair crews restore off-site power to Ukraine's Zaporizhzhia nuclear plant, which had run on emergency diesel generators since its last external line was cut on 25 November. Director General Grossi called the reconnection an important step, while warning his concern over the plant's power situation is mounting.",
     "IAEA / Kyiv Independent"),
    (8, "ASIA-PACIFIC", "Search for missing MH370 resumes, families say",
     "The search for Malaysia Airlines flight MH370, missing for more than twelve years, was resuming on Sunday, families of the victims said, renewing hope for answers in aviation's greatest mystery. The Boeing 777 vanished in March 2014 with 239 people aboard; previous searches of the southern Indian Ocean found debris but never the wreckage.",
     "Reuters"),
    (9, "AFRICA", "Gambians vote with marbles as Barrow seeks a third term",
     "Gambians chose their president the country's own way - dropping a glass marble into a candidate's drum instead of marking a ballot paper. President Adama Barrow is seeking a third term against veteran rival Ousainou Darboe, with more than 1.1 million registered voters and results due on Sunday in a single-round vote.",
     "AP / Reuters via roundup"),
    (10, "ASIA-PACIFIC", "Australia swelters past 40°C; fire bans as heat dome builds",
     "A major heatwave pushed temperatures above 40 degrees across mainland Australia, with Ouyen in Victoria forecast to reach 43°C and total fire bans declared ahead of the peak. Ambulance chiefs urged people to limit time outdoors, warning the first big heat event of the bushfire season will strain crews from Sydney to the Mallee.",
     "ABC / Reuters / AAP"),
    (11, "EUROPE", "MI6 chief accuses Russia of sabotage and assassinations",
     "Britain's intelligence chief accused Russia of sabotage, assassinations and cyber attacks, in a speech warning that interconnected conflicts and fast-moving AI are reshaping the threat picture. The remarks, carried by the BBC, set out why London sees Moscow's covert campaign - not just the war in Ukraine - as a standing danger to Europe.",
     "BBC"),
    (12, "WORLD", "OpenAI and Anthropic findings prompt US encryption warning",
     "OpenAI and Anthropic disclosed security weaknesses that prompted a US warning on encryption, and both labs said they are accelerating defences against AI models being used to attack the systems that protect internet data. The episode has turned an abstract research risk into an official advisory for the networks everyone relies on.",
     "BBC / Vietnam News"),
    (13, "EUROPE", "Trump meets world champion Wu in UK snooker final",
     "Two-time champion Judd Trump faces reigning world champion Wu Yize in the UK Championship final at York Barbican, played over the best of nineteen frames in two Sunday sessions. Both men won gripping 6-4 semi-finals on Saturday; the winner takes GBP 312,500 from the season's first Triple Crown event, now in its fiftieth staging.",
     "BBC / WST"),
    (14, "ASIA-PACIFIC", "Shark kills surfer off Narooma; Australia's fifth shark death of 2026",
     "A surfer in his twenties vanished at Handkerchief Beach, Narooma; searchers found human remains and part of his board, and beaches were closed.", "AFP / NSW Police"),
    (15, "AMERICAS", "US payrolls fell 6,000 in November, far below the 90,000 forecast",
     "The weak November jobs report sharpened argument over the US economy a year into the administration's tariff programme.", "CNN via roundup"),
    (16, "AMERICAS", "Machado's convoy pelted with stones and bottles in western Venezuela",
     "A witness said opposition leader Maria Corina Machado's convoy was attacked on Saturday as she campaigned in the west of the country.", "Reuters via roundup"),
    (17, "MIDDLE EAST", "Hezbollah launches political campaign as Beirut protests enter day five",
     "Hezbollah said it is launching a political movement to defend its existence, while supporters blocked Beirut roads for a fifth day.", "BBC / Arab News"),
    (18, "MIDDLE EAST", "Israel's Eisenkot faces deadline to form a government",
     "Former military chief Gadi Eisenkot reached his deadline to assemble an emergency minority government or send Israel back to elections.", "Arab News / Kyodo"),
    (19, "MIDDLE EAST", "Syria's al-Sharaa: security deal waits on a new Israeli government",
     "President Ahmed al-Sharaa said Syria still seeks Israel's withdrawal from areas entered in December 2024 and honours the 1974 disengagement deal.", "Arab News"),
    (20, "MIDDLE EAST", "Saudi, Egyptian, Pakistani and Turkish ministers meet in Doha",
     "Foreign ministers of four regional powers met in Doha to discuss easing tensions and backing Pakistan-Qatar mediation efforts.", "Arab News"),
    (21, "MIDDLE EAST", "Saudi defences down two Houthi drones aimed at Riyadh",
     "Saudi air defences intercepted two drones; a coalition strike then destroyed a missile platform in Sanaa, Arab News reported.", "Arab News"),
    (22, "ASIA-PACIFIC", "Hegseth urges Japan to spend more on defence ahead of talks",
     "The US defence secretary told a California forum Japan should shoulder a burden matching its interests - meaning higher defence spending.", "Kyodo / Jiji / Asahi"),
    (23, "ASIA-PACIFIC", "Chinese coast guard ships enter Senkaku waters, 21st day this year",
     "Two China Coast Guard vessels entered Japanese territorial waters around the Senkaku Islands on Saturday evening, the coast guard said.", "Kyodo via Chunichi"),
    (24, "ASIA-PACIFIC", "Spurious liquor kills 37 in India; 308 arrested in crackdown",
     "Methanol-laced liquor killed at least thirty-seven people; police arrested 308 and hospitals stocked the antidote fomepizole.", "Kyodo / Odisha press"),
    (25, "EUROPE", "Greece takes tax website offline after cyber attack",
     "Greece's tax portal was temporarily taken offline following a cyber attack, officials said, as services were restored in stages.", "BBC"),
    (26, "EUROPE", "France plans to cut tourist visas for Russians, reports say",
     "France is preparing to reduce tourist visas issued to Russian nationals, according to a roundup of European reporting.", "Roundup / AFP"),
    (27, "MIDDLE EAST", "Qatar's gas expansion slips as shipping problems bite, reports say",
     "Delays to Qatar's giant LNG expansion were reported as shipping constraints slowed equipment deliveries to the project.", "Roundup"),
    (28, "EUROPE", "UK weighs banning smart glasses in Parliament over security fears",
     "A proposed ban on smart glasses inside Parliament is being considered after security concerns about covert recording.", "BBC via roundup"),
    (29, "AMERICAS", "Mangione's lawyers ask for a 25-year maximum sentence",
     "Defence lawyers for Luigi Mangione, accused in the UnitedHealthcare CEO killing, asked the court to cap any sentence at twenty-five years.", "BBC"),
    (30, "AMERICAS", "Former national security adviser Bolton sentenced to prison",
     "John Bolton, the former national security adviser, received a prison sentence, closing a case watched closely in Washington.", "CNN via Japanese press"),
    (31, "AMERICAS", "Trump renames a California forest after film star John Wayne",
     "The San Bernardino National Forest takes the actor's name, after it was stripped from a nearby airport, the BBC reported.", "BBC"),
    (32, "AMERICAS", "Trump defends his foreign policy in Reagan Library speech",
     "President Trump used a speech at the Reagan Library to defend his foreign policy after recent electoral setbacks, the AP reported.", "AP / Manila Times"),
    (33, "AMERICAS", "US immigration agent critically injures man in Texas shooting",
     "An immigration agent shot and critically injured a man in Texas, in an incident now under investigation, the AP reported.", "AP / Manila Times"),
    (34, "AMERICAS", "Winter storm brings flash flooding to southern California",
     "A winter storm dropped heavy rain on southern California, triggering flash flooding and road closures, forecasters said.", "BBC via roundup"),
    (35, "AMERICAS", "March in New York demands safety after subway attack on Asian man",
     "Demonstrators in New York demanded safety for Asian residents after a Chinese man died following a group assault in the subway.", "Kyodo / Chuo Nippo"),
    (36, "ASIA-PACIFIC", "Sydney Sixers win WBBL final by one wicket, one ball to spare",
     "Ashleigh Gardner's Sydney Sixers beat the Perth Scorchers in a last-ball thriller to take the women's Big Bash title.", "Cricket roundup"),
]

# Verification badge for the scene stories (1-13), stated honestly:
# CONFIRMED = two or more independent outlets; OFFICIAL = the
# authority's own statement or document; REPORTED = single-source or
# agency reporting, or a claim not yet independently verified;
# DATA = published figures / official data.
BADGES = {
    1: "CONFIRMED", 2: "CONFIRMED", 3: "REPORTED", 4: "CONFIRMED",
    5: "CONFIRMED", 6: "CONFIRMED", 7: "OFFICIAL", 8: "REPORTED",
    9: "CONFIRMED", 10: "DATA", 11: "OFFICIAL", 12: "CONFIRMED",
    13: "OFFICIAL",
}

# Short two-line detail for the mid cards (4-13), cut from the full
# paragraphs above so the cards read as articles, not headlines.
SHORT = {
    4: "The jet went down off Oman; an uncrewed drone boat pulled the pilot out. Friendly fire is one line of inquiry.",
    5: "A truck tyre fire near midnight trapped a bus in smoke in Fujian's Jikeng tunnel; 26 people died.",
    6: "Nidal Hasan, who killed 13 at Fort Hood in 2009, is the first US military execution since 1961.",
    7: "The 9th IAEA-brokered ceasefire let crews repair the Ferosplavna-1 line; the plant ran on diesel since 25 Nov.",
    8: "Families say the hunt for the jet lost in 2014 with 239 aboard is on again in the southern Indian Ocean.",
    9: "Marbles, not ballot papers: 1.1 million registered voters, Barrow v Darboe, results due Sunday.",
    10: "Ouyen forecast 43°C, fire bans declared, and ambulance chiefs warn the heat will strain crews all week.",
    11: "London's spy chief names sabotage, assassinations and cyber attacks - and warns AI is shifting the threat.",
    12: "Two AI labs' disclosures turned an abstract encryption risk into an official US advisory.",
    13: "Best of 19 frames at York Barbican, sessions at 1pm and 7pm; the winner takes GBP 312,500.",
}

# One-line significance note for the three lead stories.
WHY = {
    1: "The flagship mine meant to transform Pakistan's economy is now its most contested ground.",
    2: "Daytime strikes on embassies and homes mark a new phase of the winter assault on Kyiv.",
    3: "Five burning tankers in the chokepoint that carries a fifth of the world's oil - if confirmed.",
}

# The day in six numbers: (value, caption)
BIG_NUMBERS = [
    ("26", "killed in Fujian tunnel fire"),
    ("15", "killed in Kyiv in two days"),
    ("5", "tankers ablaze at Hormuz (claimed)"),
    ("8", "workers killed at Reko Diq"),
    ("1.1M", "registered voters in Gambia"),
    ("43°C", "forecast at Ouyen, Australia"),
]

REGIONS = [
    ("EUROPE", (198, 40, 40)),
    ("MIDDLE EAST", (217, 119, 6)),
    ("AMERICAS", (30, 110, 180)),
    ("ASIA-PACIFIC", (22, 138, 90)),
    ("AFRICA", (160, 90, 160)),
    ("WORLD", (90, 90, 90)),
]

# Map pins: story number -> (longitude, latitude, short place name)
PINS = {
    1: (61.6, 29.2, "Reko Diq"), 2: (30.5, 50.4, "Kyiv"),
    3: (56.5, 26.5, "Hormuz"), 4: (57.8, 24.5, "off Oman"),
    5: (118.0, 25.8, "Fujian"), 6: (-97.8, 31.1, "Fort Hood"),
    7: (34.6, 47.5, "Zaporizhzhia"), 8: (88.0, -32.0, "Indian Ocean"),
    9: (-16.6, 13.5, "Banjul"), 10: (142.3, -35.1, "Ouyen"),
    11: (-0.1, 51.5, "London"), 12: (-122.0, 37.4, "San Francisco"),
    13: (-1.1, 54.0, "York"), 14: (150.1, -36.2, "Narooma"),
    15: (-98.0, 39.0, "United States"), 16: (-71.7, 10.6, "W. Venezuela"),
    17: (35.5, 33.9, "Beirut"), 18: (34.9, 32.1, "Tel Aviv"),
    19: (36.3, 33.5, "Damascus"), 20: (51.5, 25.3, "Doha"),
    21: (46.7, 24.6, "Riyadh"), 22: (139.7, 35.7, "Tokyo"),
    23: (123.5, 25.9, "Senkaku"), 24: (85.1, 20.3, "Odisha"),
    25: (23.7, 38.0, "Athens"), 26: (2.3, 48.9, "Paris"),
    27: (51.2, 25.9, "Ras Laffan"), 28: (-0.1, 51.5, "London"),
    29: (-74.0, 40.7, "New York"), 30: (-77.0, 38.9, "Washington"),
    31: (-117.2, 34.1, "San Bernardino"), 32: (-118.7, 34.3, "Simi Valley"),
    33: (-99.0, 31.5, "Texas"), 34: (-118.2, 34.0, "Los Angeles"),
    35: (-74.0, 40.7, "New York"), 36: (151.2, -33.9, "Sydney"),
}

# The day in UTC, approximate markers from the day's reporting.
TIMELINE = [
    ("00Z", "Asia wakes: mine toll, tunnel"),
    ("03Z", "Hormuz tanker claims"),
    ("06Z", "MH370 search news"),
    ("09Z", "Kyiv strike toll rises"),
    ("12Z", "Gambia counts marbles"),
    ("15Z", "Fort Hood execution"),
    ("18Z", "Snooker final session"),
    ("21Z", "US storms + Texas reports"),
]

# Checked and left out, with the reason (date discipline).
EXCLUDED = [
    "Ghana & South Africa playoff wins - matches played 5 Dec",
    "UK snooker semi-finals (both 6-4) - played 5 Dec; the final is today's",
    "Kaniv dam strike - part of the 4-5 Dec overnight barrage",
    "Nobel ceremonies - held 10 Dec; no 6 Dec award news",
]
