import json
import os

PROFILES = {
    "sami": {
        "displayName": "Sámi Peoples (Sápmi)",
        "region": "Northern Fennoscandia (Norway, Sweden, Finland, Kola Peninsula)",
        "aliases": ["sámi", "saami", "lapps"],
        "overview": "The Sámi are an indigenous Finno-Ugric people inhabiting Sápmi, a vast region spanning northern parts of Norway, Sweden, Finland, and Russia's Kola Peninsula. With ancient roots stretching back thousands of years, they adapted brilliantly to the subarctic tundra and taiga.",
        "cultureAndSociety": "Renowned for their traditional joik vocal art, ornate duodji handicraft, and spiritual connection to nature, Sámi society traditionally revolved around kinship ties and the siida cooperative community structure. Shamanic drumming and animist worldviews deeply informed their relationship with the land.",
        "economyAndGovernance": "Sámi communities sustained themselves through fishing, coastal hunting, trapping, and semi-nomadic reindeer herding, engaging in vibrant fur and fish trade with neighboring Norse, Karelian, and Finnic populations.",
        "wikiTitle": "Sámi_people"
    },
    "heruli": {
        "displayName": "Heruli",
        "region": "Central Europe / Black Sea region",
        "aliases": ["heruls"],
        "overview": "The Heruli were an early Germanic tribe who played a turbulent role in Central and Eastern European politics during the Migration Period. Known for their fierce warrior culture, they migrated extensively across the Danube and Roman frontier lands.",
        "cultureAndSociety": "Society was heavily militarized, centered around warrior elites and martial prowess, often serving as elite mercenaries in both Western and Eastern Roman armies.",
        "economyAndGovernance": "Their economy relied heavily on pastoralism, raiding, and mercenary subsidies paid by dominant empires before their eventual assimilation into Lombard and Gothic kingdoms.",
        "wikiTitle": "Heruli"
    },
    "bantu peoples": {
        "displayName": "Bantu Peoples",
        "region": "Central, Eastern, and Southern Africa",
        "aliases": ["bantu"],
        "overview": "The Bantu peoples represent a major ethnolinguistic ethno-group speaking hundreds of Bantu languages, originating in West-Central Africa and undertaking a massive millennia-long expansion across the continent.",
        "cultureAndSociety": "Bantu cultures are celebrated for sophisticated ironworking, complex polyrhythmic music and dance, ancestral veneration, and stratified clan-based societies that laid the foundation for numerous African kingdoms.",
        "economyAndGovernance": "They pioneered advanced agriculture, cultivating yams, grains, and later livestock, establishing robust trade networks across tropical rainforests, savannas, and southeastern coastal ports.",
        "wikiTitle": "Bantu_peoples"
    },
    "west african cereal farmers": {
        "displayName": "West African Cereal Farmers",
        "region": "West African Sahel & Savannah",
        "aliases": ["sahelian farmers"],
        "overview": "Indigenous agricultural communities cultivating pearl millet, sorghum, and African rice along the southern fringes of the Sahara Desert. Their mastery of semi-arid farming enabled the rise of great Sahelian civilizations.",
        "cultureAndSociety": "Culture is deeply tied to seasonal rains, agrarian festivals, griot oral history preservation, and extended lineage networks governing land stewardship and communal labor.",
        "economyAndGovernance": "Sustained by intensive dryland cereal farming and livestock integration, they generated vital agricultural surpluses that fueled trans-Saharan trade networks.",
        "wikiTitle": "Agriculture_in_ancient_Nubia"
    },
    "khoisan": {
        "displayName": "Khoisan Peoples",
        "region": "Southern Africa (Kalahari Basin & Cape)",
        "aliases": ["khoisan", "khoikhoi", "san"],
        "overview": "The Khoisan are the indigenous hunter-gatherer (San) and pastoralist (Khoikhoi) peoples of southern Africa, possessing some of the most ancient genetic lineages among modern humans.",
        "cultureAndSociety": "Noted for click-based languages, egalitarian foraging bands, profound intimate knowledge of arid flora and fauna, and rich rock art traditions depicting spiritual trances and animal spirits.",
        "economyAndGovernance": "Practiced sustainable foraging and later pastoralism (cattle and sheep herding), maintaining flexible nomadic camps adapted to seasonal resource availability in arid and semi-arid environments.",
        "wikiTitle": "Khoisan"
    },
    "australian aboriginal hunter-gatherers": {
        "displayName": "Australian Aboriginal Peoples",
        "region": "Australian Continent",
        "aliases": ["aboriginal australians", "indigenous australians"],
        "overview": "The First Nations peoples of Australia represent one of the oldest continuous living cultures on Earth, having inhabited the continent for over 65,000 years across diverse ecological zones.",
        "cultureAndSociety": "Rooted in the spiritual philosophy of the Dreaming (or Dreamtime), Aboriginal societies maintain complex kinship obligations, sacred oral traditions, intricate totemic art, and custodial care of country.",
        "economyAndGovernance": "Utilized sophisticated fire-stick farming, seasonal foraging, aquaculture systems (such as eel traps in Victoria), and extensive inter-tribal trade and ceremonial exchange networks.",
        "wikiTitle": "Indigenous_Australians"
    },
    "tasmanian hunter-gatherers": {
        "displayName": "Tasmanian Aboriginal Peoples (Palawa)",
        "region": "Tasmania (lutruwita)",
        "aliases": ["tasmanian aborigines", "palawa"],
        "overview": "Isolated for over 10,000 years following the end of the last Ice Age, the Palawa developed a distinct maritime hunter-gatherer adaptation across Tasmania's rugged temperate wilderness.",
        "cultureAndSociety": "Their culture featured unique marine resource harvesting, complex shell-stringing traditions, distinct language groups, and deep spiritual stewardship of lutruwita's forests and coastlines.",
        "economyAndGovernance": "Sustained themselves through seasonal migration between coastal seal/shellfish grounds and interior marsupial hunting grounds, managing forests with controlled burning.",
        "wikiTitle": "Aboriginal_Tasmanians"
    },
    "ainu": {
        "displayName": "Ainu People",
        "region": "Hokkaido, Sakhalin, and Kuril Islands",
        "aliases": ["ainu"],
        "overview": "The Ainu are the indigenous people of northern Japan (Hokkaido) and surrounding Russian islands, with a distinct language isolate and animist heritage independent of mainland Japanese culture.",
        "cultureAndSociety": "Central to Ainu spirituality is the 'Kamuy' belief system, viewing animals, plants, and natural forces as visiting gods, famously expressed in the Iomante (spirit sending) bear ritual and intricate woodcarving.",
        "economyAndGovernance": "Lived in riverside kotan settlements, combining salmon fishing, riverine hunting, foraging, and active trade with the Japanese Wajin and continental populations.",
        "wikiTitle": "Ainu_people"
    },
    "guanches": {
        "displayName": "Guanches",
        "region": "Canary Islands",
        "aliases": ["guanche"],
        "overview": "The Guanches were the indigenous Berber-descended inhabitants of the Canary Islands, arriving from North Africa in antiquity before European conquest in the 15th century.",
        "cultureAndSociety": "Characterized by unique mummification practices, complex tribal chieftainships, whistling communication languages (like Silbo Gomero), and mountain cave dwellings.",
        "economyAndGovernance": "Practiced pastoralism (goats, sheep, pigs) alongside barley agriculture and coastal gathering, adapting to the volcanic insular environment.",
        "wikiTitle": "Guanches"
    },
    "polynesians": {
        "displayName": "Polynesian Peoples",
        "region": "Polynesian Triangle (Pacific Ocean)",
        "aliases": ["polynesians"],
        "overview": "Master navigators who settled the vast expanse of the central and eastern Pacific Ocean, voyaging across thousands of miles of open ocean in double-hulled voyaging canoes.",
        "cultureAndSociety": "Polynesian societies featured elaborate hierarchical chiefdoms, rich oral genealogies, tattooing arts (tatau), and sacred tapu (taboo) laws governing social order and religion.",
        "economyAndGovernance": "Sustained by arboriculture, root crop horticulture (taro, yam, sweet potato), aquaculture, and extensive inter-island voyaging and trade networks.",
        "wikiTitle": "Polynesians"
    },
    "tu'i tonga empire": {
        "displayName": "Tuʻi Tonga Empire",
        "region": "Tonga and Western Polynesia",
        "aliases": ["tuʻi tonga empire", "tongan empire"],
        "overview": "A powerful maritime empire centered in Tonga that exercised extensive political and economic hegemony across much of western and central Polynesia from the 10th to 19th centuries.",
        "cultureAndSociety": "Marked by monumental stone architecture (such as the Haʻamonga ʻa Maui trilithon), sacred kingship, and a tribute system binding distant island groups to the royal court.",
        "economyAndGovernance": "Controlled vast maritime trade networks exchanging fine mats, whale teeth, red feathers, and agricultural produce across Fiji, Samoa, and Wallis and Futuna.",
        "wikiTitle": "Tuʻi_Tonga_Empire"
    },
    "amazon hunter-gatherers": {
        "displayName": "Amazonian Indigenous Peoples",
        "region": "Amazon Basin",
        "aliases": ["amazon hunter-gatherers", "amazonian tribes"],
        "overview": "Diverse indigenous linguistic groups inhabiting the tropical rainforests of the Amazon Basin, with ancient roots in sophisticated agroforestry and riverine resource management.",
        "cultureAndSociety": "Rich mythological traditions centered on forest spirits, shamanic plant medicine (such as ayahuasca), communal roundhouse living (malokas), and intricate body painting.",
        "economyAndGovernance": "Combined swidden horticulture (manioc cultivation), riverine fishing, hunting, and the creation of fertile terra preta (dark earth) soils to support dense pre-Columbian populations.",
        "wikiTitle": "Indigenous_peoples_of_the_Amazon_rainforest"
    },
    "andean hunter-gatherers": {
        "displayName": "Andean Highlands Foragers",
        "region": "High Andes Mountains",
        "aliases": ["andean hunter-gatherers"],
        "overview": "High-altitude nomadic and semi-nomadic groups roaming the puna grasslands and alpine valleys of the Andes before and alongside major highland civilizations.",
        "cultureAndSociety": "Adapted to extreme cold, high UV radiation, and thin air, specializing in camelid hunting and seasonal transhumance between mountain peaks and valley floors.",
        "economyAndGovernance": "Traded wild game, skins, and high-altitude medicinal herbs with coastal and lowland agricultural societies.",
        "wikiTitle": "Indigenous_peoples_of_the_Andes"
    },
    "pampas cultures": {
        "displayName": "Pampas and Patagonian Peoples",
        "region": "Southern South American Grasslands",
        "aliases": ["pampas cultures", "puelche", "querandí"],
        "overview": "Nomadic hunter-gatherer cultures inhabiting the vast flat grasslands of Argentina and Uruguay, renowned for their swift adaptation to European horses in the post-conquest era.",
        "cultureAndSociety": "Egalitarian mobile bands utilizing skin tents (toldos), bola weapons for hunting rheas and guanacos, and fierce equestrian warrior traditions.",
        "economyAndGovernance": "Relied on mobile game hunting and gathering, later evolving into formidable cattle-hunting and trading societies across the South American pampas.",
        "wikiTitle": "Indigenous_peoples_in_Argentina"
    },
    "patagonian shellfish and marine mammal hunters": {
        "displayName": "Patagonian & Fuegian Maritime Foragers",
        "region": "Southern Patagonia and Tierra del Fuego",
        "aliases": ["yamana", "kawesqar", "selknam"],
        "overview": "Marine nomad peoples including the Yámana and Kawesqar who navigated the freezing, gale-swept fjords and channels of southern South America in small canoes with perpetual fires.",
        "cultureAndSociety": "Extraordinary physiological and cultural adaptation to cold maritime environments, surviving naked or minimally clothed by utilizing animal fat insulation and burning campfires in wooden canoes.",
        "economyAndGovernance": "Subsisted entirely on marine mammals, fish, and abundant shellfish gathered from kelp forests and rocky coastlines.",
        "wikiTitle": "Indigenous_peoples_of_Tierra_del_Fuego"
    },
    "subarctic forest hunter-gatherers": {
        "displayName": "Subarctic Boreal Forest Peoples",
        "region": "North American Boreal Forest (Taiga)",
        "aliases": ["cree", "dené", "ojibwe"],
        "overview": "Algonquian and Athabaskan-speaking hunter-gatherer nations inhabiting the vast taiga and lake systems of northern North America.",
        "cultureAndSociety": "Mastery of snowshoe making, birchbark canoe construction, and winter survival, with spiritual traditions honoring animal masters and respectful hunting taboos.",
        "economyAndGovernance": "Relied on seasonal dispersion in winter for moose and caribou hunting, and summer concentration at fisheries, forming the backbone of the historic fur trade.",
        "wikiTitle": "Indigenous_peoples_of_the_Subarctic"
    },
    "caribbean hunter-gatherers": {
        "displayName": "Antillean Foragers & Early Islanders",
        "region": "Caribbean Islands",
        "aliases": ["guanajatabey", "ciboney", "caribbean forgers"],
        "overview": "Early archaic-age hunter-gatherer and fisher populations who first populated the islands of the Greater and Lesser Antilles before the expansion of Arawak and Carib agriculturalists.",
        "cultureAndSociety": "Lived in coastal rock shelters and open-air shell-midden camps, utilizing stone, shell, and coral tools for fishing and canoe-building.",
        "economyAndGovernance": "Subsisted on reef fishing, shellfish gathering, turtle hunting, and wild fruit foraging across tropical island ecosystems.",
        "wikiTitle": "Indigenous_peoples_of_the_Caribbean"
    },
    "plain bison hunters": {
        "displayName": "Plains Bison Hunters",
        "region": "Great Plains of North America",
        "aliases": ["plains bison hunters", "plains indians", "sioux", "comanche"],
        "overview": "Indigenous nations of the North American interior grasslands who developed a legendary culture centered on the vast migratory herds of American bison.",
        "cultureAndSociety": "Celebrated for tipis, Sun Dance ceremonies, complex warrior societies, and later breathtaking equestrian horsemanship following the introduction of Spanish horses.",
        "economyAndGovernance": "Bison provided virtually all essentials of life—meat, hides for shelter and clothing, bone tools, and fuel—supplemented by inter-tribal trade at major river rendezvous.",
        "wikiTitle": "Indigenous_peoples_of_the_Great_Plains"
    },
    "north american pacific foraging, hunting and fishing peoples": {
        "displayName": "Pacific Northwest Coast Peoples",
        "region": "Pacific Northwest Coast (Alaska to Northern California)",
        "aliases": ["haida", "tlingit", "kwakwaka'wakw", "salish"],
        "overview": "Wealthy, complex sedentary hunter-gatherer societies flourishing along the temperate rainforest coast of western North America, fueled by immense runs of Pacific salmon.",
        "cultureAndSociety": "Renowned for monumental totem poles, elaborate potlatch gift-giving ceremonies, plank-house villages, and sophisticated maritime art styles.",
        "economyAndGovernance": "Possessed stratified societies with nobility, commoners, and enslaved people, sustained by intensive salmon preservation, whaling, and maritime trade.",
        "wikiTitle": "Indigenous_peoples_of_the_Pacific_Northwest_Coast"
    },
    "plateau fichers and hunter gatherers": {
        "displayName": "Plateau Fishing & Foraging Peoples",
        "region": "Columbia and Fraser River Plateaus",
        "aliases": ["plateau fishers and hunter gatherers", "nez perce", "yakama"],
        "overview": "Indigenous nations inhabiting the interior plateau between the Cascade and Rocky Mountains, centered on the great salmon fisheries of the Columbia and Fraser river basins.",
        "cultureAndSociety": "Annual gathering cycles along major river rapids for salmon harvesting, root digging (camas), and inter-tribal commerce and horse breeding.",
        "economyAndGovernance": "Strong egalitarian trade economies connecting coastal maritime wealth with Great Plains bison hunters.",
        "wikiTitle": "Indigenous_peoples_of_the_Northwest_Plateau"
    },
    "savanna hunter-gatherers": {
        "displayName": "African Savanna Foragers",
        "region": "East and Central African Savannas",
        "aliases": ["hadza", "sandawe"],
        "overview": "Indigenous hunter-gatherer groups such as the Hadza of Tanzania living in the East African Rift Valley, maintaining ancient foraging lifeways amidst changing agricultural landscapes.",
        "cultureAndSociety": "Egalitarian camp organization, click-language communication, deep ecological knowledge of savanna game and tubers, and absence of formal political hierarchy.",
        "economyAndGovernance": "Daily foraging and bow hunting for wild game and honey, trading meat and gathered goods with neighboring pastoralist and farming communities.",
        "wikiTitle": "Hadza_people"
    },
    "desert hunter-gatherers": {
        "displayName": "Desert Hunter-Gatherers (Australian & Kalahari)",
        "region": "Great Australian Desert & Kalahari Desert",
        "aliases": ["desert hunter-gatherers"],
        "overview": "Resilient desert-dwelling indigenous groups who mastered hyper-arid environments through profound hydrological and botanical expertise.",
        "cultureAndSociety": "Complex dreaming tracks, songlines mapping water sources across thousands of square miles, and highly efficient micro-band social organization.",
        "economyAndGovernance": "Nomadic foraging tracking reptiles, insects, seeds, and subterranean water roots, maintaining vast reciprocal kinship trade networks.",
        "wikiTitle": "Desert_dwellers"
    },
    "roman empire": {
        "displayName": "Roman Empire",
        "region": "Mediterranean Basin, Europe, North Africa, Near East",
        "aliases": ["rome", "roman republic"],
        "overview": "One of the greatest empires in world history, transforming from a Mediterranean city-state into a vast superpower spanning three continents under centralized imperial rule.",
        "cultureAndSociety": "Renowned for monumental architecture (concrete, aqueducts, arches), Roman law, Latin literature, engineering, and the integration of diverse Greco-Roman cultural traditions.",
        "economyAndGovernance": "Powered by extensive slave-based agrarian economies, standardized coinage (denarius), Mediterranean maritime trade routes, and professional legions enforcing the Pax Romana.",
        "wikiTitle": "Roman_Empire"
    },
    "western roman empire": {
        "displayName": "Western Roman Empire",
        "region": "Western Europe and Northwest Africa",
        "aliases": ["western rome"],
        "overview": "The western half of the Roman Empire following its administrative division in 395 CE, facing severe economic decline and Germanic migrations before collapsing in 476 CE.",
        "cultureAndSociety": "Preserved late Roman Christian culture amidst escalating fragmentation, laying the cultural groundwork for medieval Latin Christendom.",
        "economyAndGovernance": "Plagued by tax burdens, inflation, and shrinking trade networks as Germanic federates established successor kingdoms within Roman borders.",
        "wikiTitle": "Western_Roman_Empire"
    },
    "eastern roman empire": {
        "displayName": "Eastern Roman Empire (Byzantine)",
        "region": "Balkans, Anatolia, Levant, Egypt",
        "aliases": ["eastern rome", "byzantine empire"],
        "overview": "The continuation of the Roman Empire in the East, surviving for over a millennium after the fall of Rome with its capital at Constantinople (New Rome).",
        "cultureAndSociety": "Blended Roman legal administration, Greek language and culture, and Orthodox Christianity, producing breathtaking mosaics, theological philosophy, and illuminated manuscripts.",
        "economyAndGovernance": "Commanded the strategic crossroads of Eurasian trade (Silk Road), anchored by a sophisticated monetary system (solidus/hyperpyron) and centralized imperial taxation.",
        "wikiTitle": "Byzantine_Empire"
    },
    "byzantine empire": {
        "displayName": "Byzantine Empire",
        "region": "Eastern Mediterranean, Anatolia, Balkans",
        "aliases": ["byzantium"],
        "overview": "Medieval Greek-speaking Christian empire that shielded Western Europe from eastern invasions and preserved classical Greek and Roman literature.",
        "cultureAndSociety": "Famed for majestic domed architecture (Hagia Sophia), intricate court diplomacy, icon painting, and Hellenistic-Christian synthesis.",
        "economyAndGovernance": "Maintained advanced urban markets, state monopolies on silk and purple dye, and a resilient agrarian tax base across Anatolia and the Balkans.",
        "wikiTitle": "Byzantine_Empire"
    },
    "parthian empire": {
        "displayName": "Parthian Empire (Arsacid)",
        "region": "Iranian Plateau, Mesopotamia",
        "aliases": ["parthia", "arsacid empire"],
        "overview": "Major Iranian empire that dominated the Near East from the 3rd century BCE to the 3rd century CE, serving as Rome's primary geopolitical rival in the East.",
        "cultureAndSociety": "Blended Persian, Hellenistic, and nomadic Iranian traditions, famous for the deadly 'Parthian shot' cavalry tactic and patronage of Silk Road trade.",
        "economyAndGovernance": "Decentralized feudal monarchy relying on powerful noble families and commanding key caravan routes connecting Han China with the Roman Mediterranean.",
        "wikiTitle": "Parthian_Empire"
    },
    "sassanid empire": {
        "displayName": "Sassanid Empire (Neo-Persian)",
        "region": "Iran, Mesopotamia, Caucasus, Central Asia",
        "aliases": ["sasanian empire", "neo-persian empire"],
        "overview": "The last pre-Islamic Persian empire, recognized as one of antiquity's premier world powers alongside Rome and Byzantium, marked by a magnificent cultural renaissance.",
        "cultureAndSociety": "Established Zoroastrianism as the official state religion, producing exquisite rock reliefs, silversmithing, urban planning, and epic literature precursors.",
        "economyAndGovernance": "Centralized bureaucratic monarchy with sophisticated irrigation canals in Mesopotamia, robust urban centers, and lucrative trade monopolies controlling Persian Gulf maritime routes.",
        "wikiTitle": "Sasanian_Empire"
    },
    "han empire": {
        "displayName": "Han Dynasty (China)",
        "region": "East Asia (China, Korea, Vietnam)",
        "aliases": ["han dynasty", "han empire"],
        "overview": "China's second imperial dynasty, ruling for over four centuries and establishing the political, cultural, and demographic bedrock of the Han Chinese majority.",
        "cultureAndSociety": "Confucianism became the state orthodoxy, accompanied by groundbreaking inventions like papermaking, the seismograph, ship rudders, and extensive historiography by Sima Qian.",
        "economyAndGovernance": "Bureaucratic meritocracy selected through scholarly examinations, supported by state monopolies on salt and iron, and secure northern borders projecting power across Central Asia.",
        "wikiTitle": "Han_dynasty"
    },
    "kushan empire": {
        "displayName": "Kushan Empire",
        "region": "Northern India, Pakistan, Afghanistan, Central Asia",
        "aliases": ["kushan", "yuezhi"],
        "overview": "A syncretic empire forged by Yuezhi nomads in the 1st century CE, sitting at the cultural crossroads of India, Persia, China, and the Greco-Roman world.",
        "cultureAndSociety": "Championed Greco-Buddhist art (Gandharan sculpture), patronized Mahayana Buddhism, and minted exquisite gold coinage featuring Greek, Iranian, and Indian deities.",
        "economyAndGovernance": "Prospered immensely from controlling vital arteries of the early Silk Road and maritime trade connecting the Roman Empire to Han China.",
        "wikiTitle": "Kushan_Empire"
    },
    "gupta empire": {
        "displayName": "Gupta Empire",
        "region": "Indian Subcontinent",
        "aliases": ["gupta dynasty"],
        "overview": "An ancient Indian empire that presided over India's 'Golden Age', characterized by sweeping advances in science, mathematics, art, and classical Sanskrit literature.",
        "cultureAndSociety": "Birthplace of the decimal system, zero, advanced astronomical treatises by Aryabhata, sublime temple architecture, and classical Hindu art.",
        "economyAndGovernance": "Decentralized imperial administration with prosperous agrarian guilds, flourishing domestic commerce, and overseas trade reaching Southeast Asia.",
        "wikiTitle": "Gupta_Empire"
    },
    "meroe": {
        "displayName": "Kingdom of Meroë (Kush)",
        "region": "Nile Valley (Sudan)",
        "aliases": ["kingdom of kush", "meroitic kingdom"],
        "overview": "The southern phase of the ancient Kingdom of Kush, centered on the city of Meroë between the Nile's fifth and sixth cataracts.",
        "cultureAndSociety": "Famous for distinctive Meroitic pyramids, indigenous alphabetic script, iron smelting industry, and powerful ruling queens (Kandakes).",
        "economyAndGovernance": "Thrived on iron production, cattle pastoralism, Nile agriculture, and lucrative trade linking sub-Saharan Africa with Egypt and the Red Sea.",
        "wikiTitle": "Kingdom_of_Kush"
    },
    "aksum": {
        "displayName": "Kingdom of Aksum",
        "region": "Horn of Africa (Ethiopia, Eritrea)",
        "aliases": ["kingdom of aksum", "axum"],
        "overview": "A major trading empire in the Horn of Africa that grew wealthy from maritime commerce across the Red Sea, famously adopting Christianity in the 4th century CE.",
        "cultureAndSociety": "Renowned for colossal monolithic stelae (obelisks), Ge'ez script, sophisticated terrace agriculture, and early Christian monasteries.",
        "economyAndGovernance": "Minted its own gold and silver coinage, dominating Red Sea trade routes between the Roman Empire, South Arabia, and the interior of Africa.",
        "wikiTitle": "Kingdom_of_Aksum"
    },
    "ethiopia": {
        "displayName": "Ethiopian Empire (Abyssinia)",
        "region": "Ethiopian Highlands",
        "aliases": ["ethiopian empire", "abyssinia"],
        "overview": "An ancient African empire that successfully preserved its Christian identity and sovereignty against neighboring Islamic sultanates and European colonial expansion.",
        "cultureAndSociety": "Famed for rock-hewn monolithic churches of Lalibela, illuminated manuscripts, Solomonic dynastic traditions, and unique Geez liturgical music.",
        "economyAndGovernance": "Feudal highland agricultural economy producing coffee, grains, and spices, controlling strategic caravan routes to Red Sea ports.",
        "wikiTitle": "Ethiopian_Empire"
    },
    "umayyad caliphate": {
        "displayName": "Umayyad Caliphate",
        "region": "Middle East, North Africa, Iberian Peninsula",
        "aliases": ["umayyads"],
        "overview": "The second of the four major Islamic caliphates established after the death of Muhammad, creating one of the largest contiguous empires in history.",
        "cultureAndSociety": "Blended Arab administrative structures with Byzantine and Persian artistic influences, constructing magnificent monuments like the Dome of the Rock in Jerusalem.",
        "economyAndGovernance": "Centralized Arab-Muslim administrative elite levying taxes (jizya and kharaj) across an expansive economy linked by Arabic as the universal bureaucratic language.",
        "wikiTitle": "Umayyad_Caliphate"
    },
    "abbasid caliphate": {
        "displayName": "Abbasid Caliphate",
        "region": "Middle East, Persia, North Africa",
        "aliases": ["abbasids"],
        "overview": "The third Islamic caliphate, shifting the capital to Baghdad and presiding over the Islamic Golden Age of science, philosophy, and commerce.",
        "cultureAndSociety": "Center of global scholarship through the House of Wisdom, translating Greek, Persian, and Indian scientific texts while advancing mathematics, astronomy, and medicine.",
        "economyAndGovernance": "Cosmopolitan mercantile economy spanning the Silk Road and Indian Ocean, supported by sophisticated banking, paper mills, and agricultural innovation.",
        "wikiTitle": "Abbasid_Caliphate"
    },
    "tang dynasty": {
        "displayName": "Tang Dynasty (China)",
        "region": "East Asia",
        "aliases": ["tang dynasty"],
        "overview": "China's golden age of cosmopolitan culture, territorial expansion, and vibrant poetry, ruled from the magnificent capital of Chang'an.",
        "cultureAndSociety": "Celebrated for exquisite celadon ceramics, Buddhist cave art at Dunhuang, poetry by Li Bai and Du Fu, and widespread adoption of woodblock printing.",
        "economyAndGovernance": "Sophisticated bureaucratic state utilizing the imperial examination system, equal-field land distribution, and thriving maritime and overland Silk Road commerce.",
        "wikiTitle": "Tang_dynasty"
    },
    "song dynasty": {
        "displayName": "Song Dynasty (China)",
        "region": "China",
        "aliases": ["song dynasty"],
        "overview": "An era of extraordinary technological innovation, economic revolution, and neo-Confucian cultural flourishing in imperial China.",
        "cultureAndSociety": "Pioneered gunpowder weapons, the magnetic compass, movable-type printing, and exquisite landscape painting reflecting Daoist and Confucian harmony.",
        "economyAndGovernance": "The world's first paper currency (Jiaozi), booming urban commerce, iron production rivalling 18th-century Europe, and vibrant maritime trade.",
        "wikiTitle": "Song_dynasty"
    },
    "yuan dynasty": {
        "displayName": "Yuan Dynasty (Mongol China)",
        "region": "China, Mongolia, East Asia",
        "aliases": ["yuan dynasty", "mongol china"],
        "overview": "Imperial dynasty of China established by Kublai Khan after conquering the Song dynasty, integrating China into the vast Pax Mongolica.",
        "cultureAndSociety": "Cosmopolitan court hosting foreign travelers like Marco Polo, flourishing vernacular drama (zaju), and religious pluralism (Buddhism, Islam, Nestorian Christianity).",
        "economyAndGovernance": "Paper currency standardization, Grand Canal expansion connecting southern rice baskets to northern capitals, and integration of Eurasian trade networks.",
        "wikiTitle": "Yuan_dynasty"
    },
    "ming dynasty": {
        "displayName": "Ming Dynasty (China)",
        "region": "China",
        "aliases": ["ming dynasty"],
        "overview": "The ruling dynasty of China following the collapse of the Mongol-led Yuan dynasty, known for economic revival, great wall construction, and maritime voyages.",
        "cultureAndSociety": "Famous for blue-and-white porcelain, Forbidden City construction, classical novels, and Zheng He's monumental treasure fleet expeditions.",
        "economyAndGovernance": "Restored agrarian stability, silver monetization driven by global trade with Spanish galleons, and rigorous civil service examination bureaucracy.",
        "wikiTitle": "Ming_dynasty"
    },
    "qing dynasty": {
        "displayName": "Qing Dynasty (Manchu China)",
        "region": "China, Manchuria, Mongolia, Tibet, Xinjiang",
        "aliases": ["qing dynasty", "manchu empire"],
        "overview": "The last imperial dynasty of China, founded by the Manchu clan, doubling the territory of the preceding Ming dynasty and creating a multi-ethnic empire.",
        "cultureAndSociety": "Blended Manchu martial traditions with Han scholarly culture, producing masterworks in porcelain, jade carving, and novels like *Dream of the Red Chamber*.",
        "economyAndGovernance": "Prosperous agricultural base followed by severe 19th-century pressures from Western imperialism, population surges, and domestic rebellions.",
        "wikiTitle": "Qing_dynasty"
    },
    "mongol empire": {
        "displayName": "Mongol Empire",
        "region": "Eurasia (from Eastern Europe to Sea of Japan)",
        "aliases": ["mongol empire"],
        "overview": "The largest contiguous land empire in human history, founded by Genghis Khan in 1206, uniting nomadic tribes of the Eurasian steppe through brilliant cavalry warfare.",
        "cultureAndSociety": "Guaranteed religious freedom, postal relay communication (Yam), and unprecedented cultural exchange across Eurasia under the Pax Mongolica.",
        "economyAndGovernance": "Mobilized swift mobile armies, levied taxes across conquered sedentary populations, and protected overland trade routes linking Europe and Asia.",
        "wikiTitle": "Mongol_Empire"
    },
    "golden horde": {
        "displayName": "Golden Horde (Kipchak Khanate)",
        "region": "Eastern Europe, Russian Principalities, Western Siberia",
        "aliases": ["kipchak khanate", "golden horde"],
        "overview": "A Mongol and later Turkicized khanate established in the western sector of the Mongol Empire, dominating Russian principalities for over two centuries.",
        "cultureAndSociety": "Blended nomadic Mongol military elite with Turkic Kipchak populations and Islamic culture, capitalising at Sarai on the Volga River.",
        "economyAndGovernance": "Collected heavy tribute from Russian princes, taxed Eurasian river and steppe trade routes, and maintained diplomatic ties with Mamluk Egypt.",
        "wikiTitle": "Golden_Horde"
    },
    "il-khanate": {
        "displayName": "Ilkhanate",
        "region": "Persia, Iraq, Transcaucasia",
        "aliases": ["ilkhanate", "il-khanate"],
        "overview": "A Mongol khanate established in southwestern Asia, centered on the Iranian plateau, founded by Hulagu Khan after sacking Baghdad in 1258.",
        "cultureAndSociety": "Initially Buddhist/shamanic, the Ilkhans later converted to Islam, fostering a breathtaking cultural renaissance in Persian architecture, miniature painting, and historiography (Rashid al-Din).",
        "economyAndGovernance": "Reorganized Persian tax collection, promoted agricultural recovery after Mongol invasions, and engaged in active diplomacy with European monarchies.",
        "wikiTitle": "Ilkhanate"
    },
    "chagatai khanate": {
        "displayName": "Chagatai Khanate",
        "region": "Central Asia (Transoxiana, Semirechye)",
        "aliases": ["chagatai khanate"],
        "overview": "A Mongol khanate comprising Central Asia, ruled by the descendants of Chagatai Khan, bridging the eastern and western halves of the Mongol world.",
        "cultureAndSociety": "Retained nomadic traditions longer than other khanates, gradually adopting Turkic languages and Islamic culture, laying the bedrock for the Timurid Renaissance.",
        "economyAndGovernance": "Centered on oasis cities of the Silk Road like Samarkand and Bukhara, balancing pastoral nomadic grazing lands with sedentary agriculture.",
        "wikiTitle": "Chagatai_Khanate"
    },
    "timurid empire": {
        "displayName": "Timurid Empire",
        "region": "Persia, Central Asia, Northern India",
        "aliases": ["timurids"],
        "overview": "Turco-Mongol empire founded by Timur (Tamerlane) in the late 14th century, famous for igniting a brilliant cultural renaissance across the Iranian world.",
        "cultureAndSociety": "Masterpieces of Islamic architecture with turquoise domes (Registan in Samarkand), exquisite Persian miniatures (Behzad), and astronomical observatories (Ulugh Beg).",
        "economyAndGovernance": "Patronized arts and sciences while extracting wealth from key trade entrepôts of the Silk Road between China and the Ottoman-Middle Eastern worlds.",
        "wikiTitle": "Timurid_Empire"
    },
    "ottoman empire": {
        "displayName": "Ottoman Empire",
        "region": "Southeastern Europe, Western Asia, North Africa",
        "aliases": ["ottoman empire", "the porte"],
        "overview": "A multi-ethnic, multi-religious superpower founded by Turkic tribes in Anatolia, enduring for over six centuries as a bridge between East and West.",
        "cultureAndSociety": "Renowned for monumental imperial mosques (Sinan), intricate Iznik ceramics, classical poetry, and the millet system granting autonomy to religious communities.",
        "economyAndGovernance": "Centralized bureaucratic governance, janissary military corps, and control of strategic Mediterranean and Black Sea trade choke points.",
        "wikiTitle": "Ottoman_Empire"
    },
    "mamluke sultanate": {
        "displayName": "Mamluk Sultanate",
        "region": "Egypt, Levant, Hejaz",
        "aliases": ["mamluk sultanate", "mamluke sultanate"],
        "overview": "A medieval realm ruled by military caste of manumitted slaves (Mamluks) that famously defeated both the Crusaders and the Mongols (at Ain Jalut).",
        "cultureAndSociety": "Patrons of stunning Mamluk architecture in Cairo, intricate brasswork, glass enameling, and scholarly encyclopedias.",
        "economyAndGovernance": "Profited massively from controlling the lucrative spice trade route between the Indian Ocean and the Mediterranean Sea.",
        "wikiTitle": "Mamluk_Sultanate"
    },
    "safavid empire": {
        "displayName": "Safavid Empire",
        "region": "Iran, Caucasus, parts of Iraq and Central Asia",
        "aliases": ["safavids", "safavid iran"],
        "overview": "One of the most significant ruling dynasties of Iran, establishing Twelver Shia Islam as the official state religion and creating a distinct modern Iranian national identity.",
        "cultureAndSociety": "Famed for Isfahan's architectural splendor ('Half the World'), intricate Persian carpets, philosophy (Mulla Sadra), and miniature painting.",
        "economyAndGovernance": "Centralized royal authority, silk monopolies, and strategic diplomacy linking European mercantile powers with Mughal India.",
        "wikiTitle": "Safavid_Empire"
    },
    "mughal empire": {
        "displayName": "Mughal Empire",
        "region": "Indian Subcontinent",
        "aliases": ["mughals"],
        "overview": "An early modern Islamic empire founded by Babur, ruling most of the Indian subcontinent from the 16th to the 18th century with unmatched cultural splendor.",
        "cultureAndSociety": "Syncretic Indo-Persian culture, producing architectural wonders like the Taj Mahal, miniature paintings, Urdu poetry, and Akbar's religious tolerance (Din-i Ilahi).",
        "economyAndGovernance": "Highly centralized administrative taxation system (mansabdari), producing textiles, spices, and luxury goods that made it the world's leading economic power.",
        "wikiTitle": "Mughal_Empire"
    },
    "delhi sultanate": {
        "displayName": "Delhi Sultanate",
        "region": "Northern Indian Subcontinent",
        "aliases": ["delhi sultanate"],
        "overview": "Five short-lived dynasties based in Delhi that ruled over large parts of India from 1206 to 1526, introducing Indo-Islamic culture to the subcontinent.",
        "cultureAndSociety": "Construction of Qutb Minar, fusion of Persian and Indian musical traditions, and the birth of Urdu language roots.",
        "economyAndGovernance": "Military-feudal administration, agrarian land revenue systems, and integration into wider Indian Ocean trade networks.",
        "wikiTitle": "Delhi_Sultanate"
    },
    "vijayanagara empire": {
        "displayName": "Vijayanagara Empire",
        "region": "Southern India",
        "aliases": ["vijayanagar empire"],
        "overview": "A powerful Hindu empire based in the Deccan plateau of southern India, acting as a bulwark against northern sultanate invasions.",
        "cultureAndSociety": "Magnificent rock architecture at Hampi, classical Carnatic music patronage, Telugu and Kannada literature, and vibrant temple festivals.",
        "economyAndGovernance": "Thriving overseas commerce through southern ports exporting cotton, spices, and precious stones to Portuguese and Persian merchants.",
        "wikiTitle": "Vijayanagara_Empire"
    },
    "khmer empire": {
        "displayName": "Khmer Empire (Angkor)",
        "region": "Southeast Asia (Cambodia, Thailand, Laos)",
        "aliases": ["angkor empire", "khmer empire"],
        "overview": "A Hindu-Buddhist empire in Southeast Asia that constructed the monumental temple complex of Angkor Wat, representing the pinnacle of Khmer civilization.",
        "cultureAndSociety": "Advanced hydraulic engineering with massive reservoirs (barays) and canals, intricate bas-relief carvings, and divine devaraja kingship ideology.",
        "economyAndGovernance": "Intensive multi-crop rice agriculture supporting a vast urban population and regional trade networks spanning from India to China.",
        "wikiTitle": "Khmer_Empire"
    },
    "srivijaya": {
        "displayName": "Srivijaya Empire",
        "region": "Sumatra, Malay Peninsula, Maritime Southeast Asia",
        "aliases": ["srivijaya"],
        "overview": "A dominant historic thalassocratic empire based on the island of Sumatra, acting as a major center for the expansion of Mahayana Buddhism in Southeast Asia.",
        "cultureAndSociety": "Cosmopolitan Buddhist scholarship attracting scholars from China and India (such as Yijing), exquisite bronze casting, and maritime seafaring traditions.",
        "economyAndGovernance": "Controlled the vital Malacca and Sunda straits, levying tolls on all maritime trade passing between China and the Indian Ocean.",
        "wikiTitle": "Srivijaya"
    },
    "majapahit": {
        "displayName": "Majapahit Empire",
        "region": "Java, Maritime Southeast Asia",
        "aliases": ["majapahit"],
        "overview": "A vast Javanese Hindu-Buddhist thalassocracy based in eastern Java, representing the golden age of classical Indonesian statecraft and culture.",
        "cultureAndSociety": "Flourishing literature (Nagarakretagama), wayang shadow puppetry, terracotta art, and codified maritime law (Kutaragama).",
        "economyAndGovernance": "Controlled an extensive network of tributary ports across the Indonesian archipelago, exporting spices, rice, and forest products.",
        "wikiTitle": "Majapahit"
    },
    "dai viet": {
        "displayName": "Dai Viet (Vietnam)",
        "region": "Northern and Central Vietnam",
        "aliases": ["đại việt", "vietnam"],
        "overview": "Historic Vietnamese state that successfully maintained independence from northern Chinese empires while expanding southward along the Indochinese coast.",
        "cultureAndSociety": "Blended Mahayana Buddhism, Confucian governance, and indigenous animist traditions, producing distinctive ceramic arts and Nom script literature.",
        "economyAndGovernance": "Wet-rice agricultural economy centered on the Red River Delta, complemented by coastal fishing and regional maritime commerce.",
        "wikiTitle": "Đại_Việt"
    },
    "tibet": {
        "displayName": "Tibetan Empire",
        "region": "Tibetan Plateau",
        "aliases": ["tibetan empire", "tibet"],
        "overview": "A powerful military empire that dominated the Tibetan Plateau and extended its reach into Central Asia and China during the 7th to 9th centuries.",
        "cultureAndSociety": "Adoption and flourishing of Tibetan Buddhism, creation of the Tibetan script by Thonmi Sambhota, and formidable mountain fortress architecture (Dzongs).",
        "economyAndGovernance": "High-altitude pastoralism (yak herding), barley agriculture, and strategic control of Himalayan trade passes.",
        "wikiTitle": "Tibetan_Empire"
    },
    "korea": {
        "displayName": "Korean Dynasties (Goryeo & Joseon)",
        "region": "Korean Peninsula",
        "aliases": ["joseon", "goryeo", "korea"],
        "overview": "Successive brilliant Korean dynasties characterized by remarkable advancements in arts, statecraft, printing, and Confucian scholarship.",
        "cultureAndSociety": "Invented the Hangul alphabet under King Sejong, produced world-renowned Goryeo celadon ceramics, and established Neo-Confucian academies.",
        "economyAndGovernance": "Centralized bureaucratic monarchy supported by intensive rice agriculture, civil service examinations, and tributary relations with China.",
        "wikiTitle": "History_of_Korea"
    },
    "japan": {
        "displayName": "Japanese Samurai Era (Tokugawa Shogunate)",
        "region": "Japanese Archipelago",
        "aliases": ["tokugawa shogunate", "japan"],
        "overview": "Feudal military government of Japan established by Tokugawa Ieyasu, bringing over two centuries of internal peace, urban culture, and national seclusion (Sakoku).",
        "cultureAndSociety": "Golden age of ukiyo-e woodblock prints, kabuki theater, haiku poetry, tea ceremony, and Bushido samurai ethics.",
        "economyAndGovernance": "Strict four-class feudal hierarchy administered by regional daimyo lords, supported by advanced rural rice productivity and burgeoning merchant cities (Edo/Tokyo).",
        "wikiTitle": "Tokugawa_shogunate"
    },
    "holy roman empire": {
        "displayName": "Holy Roman Empire",
        "region": "Central Europe (Germany, Northern Italy, Low Countries)",
        "aliases": ["holy roman empire", "hre"],
        "overview": "A complex multi-ethnic confederation of territories in Central Europe that developed during the Early Middle Ages and lasted until its dissolution in 1806.",
        "cultureAndSociety": "Gothic and Baroque architecture, rich musical traditions (Bach, Beethoven), imperial universities, and distinct urban Hanseatic trading culture.",
        "economyAndGovernance": "Decentralized elective monarchy composed of hundreds of duchies, prince-bishoprics, and free imperial cities linked by the Imperial Diet (Reichstag).",
        "wikiTitle": "Holy_Roman_Empire"
    },
    "carolingian empire": {
        "displayName": "Carolingian Empire",
        "region": "Western and Central Europe",
        "aliases": ["carolingian empire"],
        "overview": "Frankish empire founded by Charlemagne in 800 CE, uniting much of Western Europe and sparking the Carolingian Renaissance in learning and arts.",
        "cultureAndSociety": "Standardized Carolingian minuscule handwriting, monastic manuscript illumination, stone basilica architecture, and revival of classical Latin literacy.",
        "economyAndGovernance": "Manorial agricultural system, comital administrative divisions, and silver denier currency regulation across western Christendom.",
        "wikiTitle": "Carolingian_Empire"
    },
    "frankish empire": {
        "displayName": "Frankish Kingdom",
        "region": "Gaul and Central Europe",
        "aliases": ["frankish empire", "francia"],
        "overview": "The largest post-Roman Germanic kingdom, established by Clovis I, laying the political and cultural foundations for modern France and Germany.",
        "cultureAndSociety": "Fusion of Germanic tribal customary law with Roman Catholic Christianity and Latin administrative structures.",
        "economyAndGovernance": "Agrarian manorialism, feudal military obligations, and monastic land cultivation transforming European landscapes.",
        "wikiTitle": "Francia"
    },
    "kingdom of france": {
        "displayName": "Kingdom of France",
        "region": "Western Europe (France)",
        "aliases": ["france", "kingdom of france"],
        "overview": "A prominent European monarchy that evolved from West Francia, playing a central role in medieval chivalry, the Crusades, the Enlightenment, and modern statecraft.",
        "cultureAndSociety": "Pioneered Gothic cathedral architecture, Cartesian philosophy, Enlightenment political thought, and exquisite courtly fashion and cuisine.",
        "economyAndGovernance": "Centralized absolute monarchy supported by fertile agricultural plains, royal taxation, and burgeoning Atlantic and overseas colonial commerce.",
        "wikiTitle": "Kingdom_of_France"
    },
    "spain": {
        "displayName": "Spanish Empire",
        "region": "Iberian Peninsula, Americas, Global Empire",
        "aliases": ["spanish empire", "spain"],
        "overview": "Global empire that forged the first truly worldwide maritime trade network, uniting European territories with vast colonial dominions in the Americas and Asia.",
        "cultureAndSociety": "Golden Age literature (Cervantes), Velázquez painting, Catholic Counter-Reformation architecture, and architectural syncretism in the Americas.",
        "economyAndGovernance": "Powered by American silver (Potosí), transatlantic fleets (Manila Galleons), and royal mercantilist trade monopolies.",
        "wikiTitle": "Spanish_Empire"
    },
    "portugal": {
        "displayName": "Portuguese Empire",
        "region": "Portugal, Brazil, African and Asian Coastal Enclaves",
        "aliases": ["portuguese empire", "portugal"],
        "overview": "Pioneer of the European Age of Discovery, establishing the world's first global maritime trading post empire spanning the Atlantic, Indian, and Pacific oceans.",
        "cultureAndSociety": "Manueline maritime architecture, Fado music, epic poetry by Camões, and nautical cartography innovations.",
        "economyAndGovernance": "Thalassocratic trading network controlling spice routes, sugar plantations in Brazil, and African slave trade networks.",
        "wikiTitle": "Portuguese_Empire"
    },
    "united kingdom": {
        "displayName": "British Empire & United Kingdom",
        "region": "British Isles & Global Empire",
        "aliases": ["british empire", "england", "kingdom of england", "united kingdom"],
        "overview": "Global maritime superpower that spearheaded the Industrial Revolution and established the largest empire in human history.",
        "cultureAndSociety": "Parliamentary democracy, Shakespearean literature, scientific revolution (Newton, Darwin), and widespread global spread of the English language and common law.",
        "economyAndGovernance": "Capitalist industrial economy, global steamship and telegraph communications, and dominant free-trade financial imperialism.",
        "wikiTitle": "British_Empire"
    },
    "sweden": {
        "displayName": "Swedish Empire (Stormaktstiden)",
        "region": "Scandinavia and Baltic Region",
        "aliases": ["swedish empire", "sweden"],
        "overview": "A European great power during the 17th century that dominated the Baltic region under brilliant military monarchs like Gustavus Adolphus.",
        "cultureAndSociety": "Lutheran state church, copper and iron mining innovations, university foundations, and disciplined military conscription systems.",
        "economyAndGovernance": "Export-driven iron and timber economy, Baltic customs duties, and centralized tax administration supporting continental military campaigns.",
        "wikiTitle": "Swedish_Empire"
    },
    "denmark": {
        "displayName": "Kingdom of Denmark-Norway",
        "region": "Scandinavia and North Atlantic",
        "aliases": ["denmark", "denmark-norway"],
        "overview": "A formidable Scandinavian realm controlling strategic sound tolls at the entrance to the Baltic Sea and North Atlantic territories like Iceland, Greenland, and the Faroe Islands.",
        "cultureAndSociety": "Maritime seafaring culture, Lutheran theology, Tycho Brahe's astronomical breakthroughs, and Hans Christian Andersen's literary folklore.",
        "economyAndGovernance": "Sound toll duties on foreign shipping, Baltic grain and timber trade, and North Atlantic fisheries and colonial trade.",
        "wikiTitle": "Denmark–Norway"
    },
    "poland-lithuania": {
        "displayName": "Polish-Lithuanian Commonwealth",
        "region": "Central and Eastern Europe",
        "aliases": ["polish-lithuanian commonwealth", "poland"],
        "overview": "A vast, multi-ethnic European dual republic characterized by a unique 'Golden Liberty' political system and religious tolerance.",
        "cultureAndSociety": "Sarmatian noble culture, Copernicus' heliocentric model, exquisite winged hussar cavalry traditions, and tolerance toward diverse religious minorities.",
        "economyAndGovernance": "The 'breadbasket of Europe', exporting vast quantities of grain down the Vistula River to Gdańsk for European markets.",
        "wikiTitle": "Polish–Lithuanian_Commonwealth"
    },
    "russia": {
        "displayName": "Russian Empire (Muscovy)",
        "region": "Eastern Europe, Northern Asia, Siberia",
        "aliases": ["russian empire", "muscovy", "russia"],
        "overview": "Vast Eurasian empire stretching from the Baltic Sea to the Pacific Ocean, forged through the expansion of Muscovy into a major European and Asian power.",
        "cultureAndSociety": "Orthodox Christian heritage, monumental onion-dome architecture, world-class literature (Tolstoy, Dostoevsky), and classical ballet.",
        "economyAndGovernance": "Agrarian serfdom economy transitioning into rapid 19th-century industrialization, Siberian fur trapping, and mineral wealth exploitation.",
        "wikiTitle": "Russian_Empire"
    },
    "papal states": {
        "displayName": "Papal States",
        "region": "Central Italy",
        "aliases": ["papal states", "vatican"],
        "overview": "Territories in the Italian Peninsula under the sovereign direct rule of the Pope from the 8th century until 1870, serving as the temporal heart of the Catholic Church.",
        "cultureAndSociety": "Immense patronage of Renaissance and Baroque art and architecture (Michelangelo, Raphael, St. Peter's Basilica) and Vatican archives.",
        "economyAndGovernance": "Ecclesiastical taxation, agricultural land management across central Italy, and international pilgrimage and tithe revenues.",
        "wikiTitle": "Papal_States"
    },
    "republic of venice": {
        "displayName": "Republic of Venice (La Serenissima)",
        "region": "Northern Italy and Adriatic Coast",
        "aliases": ["venice", "republic of venice"],
        "overview": "A legendary maritime republic built on lagoon islands in the Adriatic, dominating Mediterranean trade and naval warfare for over a millennium.",
        "cultureAndSociety": "Byzantine-influenced Gothic architecture, glassmaking on Murano, carnival traditions, and exquisite painting masters (Titian, Tintoretto).",
        "economyAndGovernance": "Sophisticated maritime commerce, state galley fleets, early banking systems, and monopolization of Eastern spice and silk imports.",
        "wikiTitle": "Republic_of_Venice"
    },
    "mali": {
        "displayName": "Mali Empire",
        "region": "West African Sahel",
        "aliases": ["mali empire", "mali"],
        "overview": "A legendary medieval West African empire founded by Sundiata Keita, renowned for unimaginable wealth in gold and the scholarly splendor of Timbuktu.",
        "cultureAndSociety": "Griot oral historians preserving genealogy, Islamic scholarship centers like Sankore University, and mud-architecture mosques (Djinguereber).",
        "economyAndGovernance": "Controlled lucrative trans-Saharan gold and salt trade routes, agricultural floodplains of the Niger River, and copper mines.",
        "wikiTitle": "Mali_Empire"
    },
    "songhai empire": {
        "displayName": "Songhai Empire",
        "region": "Western Sahel / Niger River Basin",
        "aliases": ["songhai empire"],
        "overview": "One of the largest Islamic empires in African history, centered on the middle reaches of the Niger River during the 15th and 16th centuries.",
        "cultureAndSociety": "Flourishing Islamic jurisprudence, astronomy, and mathematics in Gao and Timbuktu, alongside traditional animist royal ceremonies.",
        "economyAndGovernance": "Centralized provincial administration, riverine naval fleets on the Niger, and robust taxation of trans-Saharan caravan trade.",
        "wikiTitle": "Songhai_Empire"
    },
    "kanem-bornu": {
        "displayName": "Kanem-Bornu Empire",
        "region": "Lake Chad Basin",
        "aliases": ["kanem-bornu empire", "kanem-bornu"],
        "overview": "A long-lasting African empire centered around Lake Chad, surviving for over a millennium through strategic cavalry warfare and Islamic scholarship.",
        "cultureAndSociety": "Adoption of Islam by the Sefuwa dynasty, horse armor cavalry traditions, and diplomatic correspondence with North African sultanates.",
        "economyAndGovernance": "Controlled trans-Saharan trade routes linking Lake Chad to Tripoli and Egypt, alongside cattle pastoralism and millet farming.",
        "wikiTitle": "Kanem_Empire"
    },
    "benin": {
        "displayName": "Kingdom of Benin",
        "region": "Southern Nigeria",
        "aliases": ["kingdom of benin", "benin"],
        "overview": "A pre-colonial African state in modern Nigeria renowned for its magnificent artistic heritage, sophisticated urban planning, and powerful Oba monarchs.",
        "cultureAndSociety": "World-famous Benin Bronzes and brass plaques cast using lost-wax techniques, coral regalia, and elaborate ancestral guild systems.",
        "economyAndGovernance": "Controlled extensive rainforest trade networks, exporting palm oil, ivory, and pepper to European and African merchants.",
        "wikiTitle": "Kingdom_of_Benin"
    },
    "congo": {
        "displayName": "Kingdom of Kongo",
        "region": "Central Africa (Angola, DRC, Congo)",
        "aliases": ["kingdom of kongo", "congo"],
        "overview": "A centralized African kingdom south of the Congo River that flourished from the 14th to the 19th centuries, famously adopting Christianity in 1491.",
        "cultureAndSociety": "Complex matrilineal-patrilineal noble clans, exquisite raffia cloth weaving, intricate metalwork, and unique syncretic Christian-Kongolese art.",
        "economyAndGovernance": "Centralized taxation system administered by the Manikongo, utilizing nzimbu shells as currency and trading copper, ivory, and raffia cloth.",
        "wikiTitle": "Kingdom_of_Kongo"
    },
    "merina kingdom": {
        "displayName": "Merina Kingdom",
        "region": "Madagascar (Highlands)",
        "aliases": ["merina kingdom", "madagascar"],
        "overview": "The dominant highland kingdom of Madagascar that eventually unified nearly the entire island under the authority of Queen Ranavalona I and her successors.",
        "cultureAndSociety": "Intensive terrace rice cultivation, distinct Southeast Asian and East African cultural synthesis, wooden royal palaces (Rova of Antananarivo), and silkworm weaving.",
        "economyAndGovernance": "Organized communal labor (fanompoana) for public works and irrigation, alongside Indian Ocean maritime trade.",
        "wikiTitle": "Merina_Kingdom"
    },
    "madagascar": {
        "displayName": "Malagasy Kingdoms & Peoples",
        "region": "Madagascar Island",
        "aliases": ["madagascar"],
        "overview": "Island nation at the crossroads of African and Austronesian migrations, featuring diverse kingdoms and distinct cultural lineages.",
        "cultureAndSociety": "Ancestor veneration (Famadihana bone-turning ceremonies), unique megalithic funerary art, and Austronesian-derived Malagasy language.",
        "economyAndGovernance": "Zebu cattle pastoralism, vanilla, clove, and rice agriculture, and vibrant Indian Ocean dhow trade.",
        "wikiTitle": "Madagascar"
    },
    "morocco": {
        "displayName": "Moroccan Dynasties (Almoravid, Almohad, Saadi, Alaouite)",
        "region": "Northwest Africa (Maghreb)",
        "aliases": ["morocco"],
        "overview": "Successive Berber and Arab Islamic dynasties based in Morocco that frequently projected power across North Africa and into Islamic Spain (Al-Andalus).",
        "cultureAndSociety": "Stunning Hispano-Moorish architecture (Alhambra style), intricate tilework (zellij), leather tanning crafts, and Sufi brotherhoods.",
        "economyAndGovernance": "Trans-Saharan gold trade terminus, Atlantic and Mediterranean ports, and fertile coastal agricultural plains.",
        "wikiTitle": "History_of_Morocco"
    },
    "oman": {
        "displayName": "Omani Empire",
        "region": "Southeastern Arabian Peninsula, East African Coast",
        "aliases": ["oman"],
        "overview": "A formidable maritime empire that expelled the Portuguese from the western Indian Ocean and established a commercial empire spanning Muscat and Zanzibar.",
        "cultureAndSociety": "Ibadhi Islamic jurisprudence, traditional dhow shipbuilding, falaj irrigation systems, and frankincense production heritage.",
        "economyAndGovernance": "Dominated Indian Ocean spice, clove, and slave trade routes, connecting Arabian ports with East Africa and India.",
        "wikiTitle": "Omani_Empire"
    },
    "yemen": {
        "displayName": "Ancient & Islamic Yemen",
        "region": "Southern Arabian Peninsula",
        "aliases": ["yemen", "saba", "himyar"],
        "overview": "Home to ancient South Arabian kingdoms (Saba, Himyar) that grew fabulously wealthy controlling the incense trade route and monumental irrigation marvels like the Marib Dam.",
        "cultureAndSociety": "Skyscraper-like mudbrick tower houses in Shibam, ancient South Arabian alphabets, and aromatic frankincense and myrrh culture.",
        "economyAndGovernance": "Monopolized frankincense trade and terrace agriculture fertilized by seasonal monsoon rains.",
        "wikiTitle": "History_of_Yemen"
    },
    "armenia": {
        "displayName": "Kingdom of Armenia",
        "region": "Armenian Highlands, Caucasus",
        "aliases": ["armenia", "armenian kingdom"],
        "overview": "An ancient highland civilization situated at the strategic crossroads of Asia Minor, the Caucasus, and Mesopotamia, becoming the first nation to adopt Christianity in 301 CE.",
        "cultureAndSociety": "Unique Armenian alphabet created by Mesrop Mashtots, exquisite stone-carved cross-stones (khachkars), and majestic medieval monastic architecture (Geghard, Tatev).",
        "economyAndGovernance": "Highland agriculture, viticulture, metallurgy, and merchant caravans linking Black Sea ports to the Iranian plateau.",
        "wikiTitle": "History_of_Armenia"
    },
    "inca empire": {
        "displayName": "Inca Empire (Tawantinsuyu)",
        "region": "Andean South America",
        "aliases": ["inca empire", "tawantinsuyu"],
        "overview": "The largest empire in pre-Columbian America, stretching along the spine of the Andes mountains from Ecuador to Chile.",
        "cultureAndSociety": "Breathtaking dry-stone masonry (Machu Picchu), quipu knotted-cord record keeping, elaborate road systems, and worship of the sun god Inti.",
        "economyAndGovernance": "State-administered redistribution economy utilizing the mit'a labor tax system, terrace farming, and high-altitude camelid pastoralism.",
        "wikiTitle": "Inca_Empire"
    },
    "aztec empire": {
        "displayName": "Aztec Empire (Mexica)",
        "region": "Valley of Mexico / Mesoamerica",
        "aliases": ["aztec empire", "mexica", "aztec"],
        "overview": "A formidable Mesoamerican empire founded by the Mexica people on islands in Lake Texcoco, building the magnificent floating-garden capital of Tenochtitlan.",
        "cultureAndSociety": "Complex polytheistic religion requiring ritual sacrifice, intricate calendar systems, codices, featherwork mosaics, and Nahuatl poetry.",
        "economyAndGovernance": "Tribute empire exacting goods from subject city-states, supported by intensive chinampa agriculture and bustling central markets.",
        "wikiTitle": "Aztec_Empire"
    },
    "maya": {
        "displayName": "Maya Civilization",
        "region": "Mesoamerica (Yucatan, Guatemala, Honduras)",
        "aliases": ["maya civilization", "maya"],
        "overview": "A brilliant Mesoamerican civilization renowned for its fully developed hieroglyphic script, art, architecture, mathematics, and astronomical calendar systems.",
        "cultureAndSociety": "Monumental step-pyramids at Tikal, Palenque, and Chichen Itza, sophisticated ballgame culture, and intricate stucco and jade artistry.",
        "economyAndGovernance": "Network of independent city-states linked by trade, intensive maize and cacao agriculture, and rainforest resource management.",
        "wikiTitle": "Maya_civilization"
    },
    "united states": {
        "displayName": "United States of America",
        "region": "North America",
        "aliases": ["united states", "usa"],
        "overview": "A federal constitutional republic founded on Enlightenment principles, expanding across the North American continent to become a global economic and technological superpower.",
        "cultureAndSociety": "Democratic institutions, cultural melting pot diversity, Hollywood cinema, jazz and rock music, and pioneering scientific and industrial innovations.",
        "economyAndGovernance": "Advanced capitalist market economy driven by industrial manufacturing, technological innovation, global financial markets, and continental infrastructure.",
        "wikiTitle": "United_States"
    },
    "mexico": {
        "displayName": "Mexico",
        "region": "North America / Mesoamerica",
        "aliases": ["mexico", "united mexican states"],
        "overview": "A vibrant transcontinental nation born from the fusion of ancient Mesoamerican civilizations (Aztec, Maya) and Spanish colonial heritage.",
        "cultureAndSociety": "Rich syncretic traditions like Day of the Dead (Día de los Muertos), muralist art movement, mariachi music, and globally influential cuisine.",
        "economyAndGovernance": "Diversified industrial and agricultural economy anchored by trade integration with North America and rich natural resource reserves.",
        "wikiTitle": "Mexico"
    },
    "brazil": {
        "displayName": "Brazil",
        "region": "South America",
        "aliases": ["brazil", "federative republic of brazil"],
        "overview": "The largest nation in South America, possessing a unique cultural mosaic shaped by indigenous peoples, Portuguese colonization, and African heritage.",
        "cultureAndSociety": "Breathtaking biodiversity of the Amazon, samba and bossa nova music, capoeira martial arts, and world-renowned football culture.",
        "economyAndGovernance": "Major agricultural exporter (coffee, soy, beef), industrial powerhouse, and renewable energy leader in hydroelectricity and biofuels.",
        "wikiTitle": "Brazil"
    },
    "china": {
        "displayName": "China",
        "region": "East Asia",
        "aliases": ["china", "people's republic of china"],
        "overview": "An ancient civilization spanning over four millennia, maintaining remarkable cultural and political continuity through dynastic cycles into the modern era.",
        "cultureAndSociety": "Philosophical foundations in Confucianism, Daoism, and Buddhism, classical calligraphy, tea culture, and monumental engineering feats.",
        "economyAndGovernance": "World manufacturing titan, high-speed rail infrastructure, and historic cradle of inventions that shaped global civilization.",
        "wikiTitle": "China"
    },
    "india": {
        "displayName": "India",
        "region": "South Asian Subcontinent",
        "aliases": ["india", "republic of india"],
        "overview": "Cradle of major world religions (Hinduism, Buddhism, Jainism, Sikhism), possessing a rich heritage of philosophy, science, and cultural diversity.",
        "cultureAndSociety": "Classical dance forms, Bollywood cinema, spiritual yoga traditions, vibrant textile arts, and epic literature like the Mahabharata and Ramayana.",
        "economyAndGovernance": "Vibrant democratic republic with a rapidly growing technological sector, diverse agricultural base, and ancient mercantile roots.",
        "wikiTitle": "India"
    }
}

print(f"Total profiles defined: {len(PROFILES)}")
assert len(PROFILES) >= 85, f"Expected at least 85 profiles, got {len(PROFILES)}"

# Validate fields
for key, data in PROFILES.items():
    assert "displayName" in data and data["displayName"], f"Missing displayName for {key}"
    assert "region" in data and data["region"], f"Missing region for {key}"
    assert "aliases" in data and isinstance(data["aliases"], list), f"Missing aliases for {key}"
    assert "overview" in data and data["overview"], f"Missing overview for {key}"
    assert "cultureAndSociety" in data and data["cultureAndSociety"], f"Missing cultureAndSociety for {key}"
    assert "economyAndGovernance" in data and data["economyAndGovernance"], f"Missing economyAndGovernance for {key}"
    assert "wikiTitle" in data and data["wikiTitle"], f"Missing wikiTitle for {key}"

out_path = "/home/antigravity/chronocodex/public/data/polity_profiles.json"
os.makedirs(os.path.dirname(out_path), exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(PROFILES, f, indent=2, ensure_ascii=False)

print(f"Successfully generated polity profiles at {out_path} with {len(PROFILES)} entries.")
