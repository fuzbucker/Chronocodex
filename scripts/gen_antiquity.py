import json
import os

events = [
    # --- CENTURY 1 (1–100 AD) ---
    {
        "id": "evt-0009-teutoburg-aftermath",
        "title": "Consolidation of the Roman Rhine Limes",
        "year": 9,
        "dateDisplay": "9 AD",
        "lat": 51.9851,
        "lng": 5.8987,
        "locationName": "Lower Germanic Limes, Roman Empire",
        "category": "conflict",
        "significance": 9,
        "summary": "Following the devastating Varus disaster in Germania, Emperor Augustus and Tiberius restructured Roman defense, cementing the Rhine as a permanent imperial frontier.",
        "deepDive": {
            "context": "The annihilation of three Roman legions under Publius Quinctilius Varus by Arminius's Germanic alliance shattered Roman ambitions of annexing Germania up to the Elbe. This profound geopolitical trauma forced Rome to pivot from aggressive expansion to strategic fortification.",
            "whatHappened": "General Tiberius swiftly deployed reinforcements to secure the Rhine frontier, establishing fortified legionary bases such as Vetera and Novaesium. Rome abandoned permanent occupation east of the Rhine, choosing instead to manage Germanic tribes through diplomacy, trade embargoes, and calculated proxy conflicts.",
            "legacy": "This decisive strategic withdrawal established the Rhine-Danube limes that would define European geopolitical borders for over three centuries, deeply influencing the ethnic and cultural divergence between Romanized Gaul and free Germania."
        },
        "wikiTitle": "Battle_of_the_Teutoburg_Forest",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_the_Teutoburg_Forest"
    },
    {
        "id": "evt-0027-tiberius-capri",
        "title": "Tiberius Retires to Capri and Sejanus's Fall",
        "year": 27,
        "dateDisplay": "27 AD",
        "lat": 40.5524,
        "lng": 14.2428,
        "locationName": "Villa Jovis, Capri, Roman Empire",
        "category": "politics",
        "significance": 8,
        "summary": "Emperor Tiberius permanently withdrew to the island retreat of Capri, leaving Rome's administration under the shadow of Praetorian Prefect Sejanus's bloody conspiracy.",
        "deepDive": {
            "context": "Disillusioned by court intrigue and court politics in Rome, the aging Emperor Tiberius orchestrated a dramatic relocation of the imperial court to the cliffside fortress of Villa Jovis on Capri. Power in Rome became heavily concentrated in the ambitious hands of Lucius Aelius Sejanus.",
            "whatHappened": "Sejanus exploited his control over the Praetorian Guard and imperial correspondence to purge rivals through treason trials (maiestas). However, alerted by Antonia Minor, Tiberius orchestrated a secret counter-coup, leading to Sejanus's dramatic downfall, arrest, and execution in the Senate.",
            "legacy": "The episode exposed the perilous vulnerability of the early Julio-Claudian principate to praetorian machinations and established a dark precedent for imperial seclusion and political paranoia."
        },
        "wikiTitle": "Tiberius",
        "wikiUrl": "https://en.wikipedia.org/wiki/Tiberius"
    },
    {
        "id": "evt-0043-claudius-britain",
        "title": "Roman Invasion of Britain",
        "year": 43,
        "dateDisplay": "43 AD",
        "lat": 51.3229,
        "lng": 0.5401,
        "locationName": "Medway Estuary, Roman Britain",
        "category": "exploration",
        "significance": 9,
        "summary": "Emperor Claudius launched a four-legion invasion of Britannia, bringing Celtic kingdoms under direct Roman administration and establishing Camulodunum as the provincial capital.",
        "deepDive": {
            "context": "Eager to secure personal military prestige and stabilize the northern frontier of Gaul, Emperor Claudius authorized a major amphibious expedition across the Oceanus Britannicus led by veteran commander Aulus Plautius.",
            "whatHappened": "Facing fierce resistance from British Celtic tribes led by Caratacus at the pivotal Battle of the Medway, Roman engineering and tactical discipline prevailed. Claudius himself arrived triumphantly with war elephants to witness the submission of British chieftains before returning to Rome for a grand triumph.",
            "legacy": "This campaign initiated nearly four centuries of Roman civilization in Britain, profoundly transforming local infrastructure, commerce, urban planning, and cultural identity."
        },
        "wikiTitle": "Roman_conquest_of_Britain",
        "wikiUrl": "https://en.wikipedia.org/wiki/Roman_conquest_of_Britain"
    },
    {
        "id": "evt-0060-boudica-revolt",
        "title": "Boudica's Rebellion Against Roman Rule",
        "year": 60,
        "dateDisplay": "60–61 AD",
        "lat": 52.6309,
        "lng": 1.2974,
        "locationName": "Camulodunum (Colchester), Britannia",
        "category": "conflict",
        "significance": 9,
        "summary": "Queen Boudica of the Iceni led a massive uprising of allied British tribes, burning Roman Coloniae before being defeated by Suetonius Paulinus at Watling Street.",
        "deepDive": {
            "context": "Abusive Roman financial exactions, land confiscations, and public atrocities against the Iceni royal family following the death of King Prasutidas drove the British tribes to a desperate, coordinated rebellion.",
            "whatHappened": "Boudica's coalition sacked Camulodunum, Londinium, and Verulamium, inflicting catastrophic casualties on Roman colonists and sympathizers. Governor Suetonius Paulinus rapidly consolidated his forces and outmaneuvered the vast British host at the Battle of Watling Street, where disciplined Roman cohorts crushed the rebellion.",
            "legacy": "The brutal suppression pacified Britannia for generations, securing Roman dominance while forever immortalizing Boudica as an iconic symbol of resistance against imperial oppression."
        },
        "wikiTitle": "Boudica",
        "wikiUrl": "https://en.wikipedia.org/wiki/Boudica"
    },
    {
        "id": "evt-0068-year-four-emperors",
        "title": "The Year of the Four Emperors",
        "year": 68,
        "dateDisplay": "68–69 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Roman Empire",
        "category": "politics",
        "significance": 9,
        "summary": "The suicide of Nero triggered a violent civil war across the Mediterranean, pitching Galba, Otho, Vitellius, and Vespasian against one another for supreme imperial power.",
        "deepDive": {
            "context": "The extinction of the Julio-Claudian dynasty with Nero's death exposed the fatal political secret of the empire: emperors could be made outside of Rome by the legions stationed on the frontiers.",
            "whatHappened": "In rapid succession, regional armies elevated their generals to the purple. Galba's parsimony led to his assassination by Otho; Otho fell to the Vitellian legions from Germany; finally, the Eastern and Danubian legions united behind Vespasian, who founded the stable Flavian dynasty.",
            "legacy": "The crisis demonstrated the immense, destabilizing political leverage of provincial military commanders and led to structural reforms in legionary deployment to prevent future civil wars."
        },
        "wikiTitle": "Year_of_the_Four_Emperors",
        "wikiUrl": "https://en.wikipedia.org/wiki/Year_of_the_Four_Emperors"
    },
    {
        "id": "evt-0079-vesuvius",
        "title": "Eruption of Mount Vesuvius & Destruction of Pompeii",
        "year": 79,
        "dateDisplay": "79 AD",
        "lat": 40.7489,
        "lng": 14.4848,
        "locationName": "Pompeii and Herculaneum, Roman Italy",
        "category": "disaster",
        "significance": 10,
        "summary": "A catastrophic Plinian eruption of Mount Vesuvius buried the Roman cities of Pompeii and Herculaneum under volcanic ash, freezing daily ancient life in time.",
        "deepDive": {
            "context": "The wealthy Campanian coastline was densely populated with luxurious villas and thriving commercial towns like Pompeii, completely unaware that the towering green slopes of Vesuvius hid an active supervolcano dormant for centuries.",
            "whatHappened": "On August 24, Vesuvius exploded with terrifying force, spewing a multi-mile column of pumice, ash, and toxic gases into the stratosphere. Pyroclastic surges swept down the mountain flanks, instantly suffocating residents and encasing the urban fabric in meters of preserving pyroclastic debris.",
            "legacy": "The disaster preserved an unprecedented archaeological time capsule of Greco-Roman municipal life, daily customs, art, and architecture, while Pliny the Younger's eyewitness letters gave science its first formal description of a 'Plinian' eruption."
        },
        "wikiTitle": "Eruption_of_Mount_Vesuvius_in_79_AD",
        "wikiUrl": "https://en.wikipedia.org/wiki/Eruption_of_Mount_Vesuvius_in_79_AD"
    },
    {
        "id": "evt-0080-colosseum",
        "title": "Completion and Inaugural Games of the Colosseum",
        "year": 80,
        "dateDisplay": "80 AD",
        "lat": 41.8902,
        "lng": 12.4922,
        "locationName": "Flavian Amphitheatre, Rome",
        "category": "culture",
        "significance": 9,
        "summary": "Emperor Titus inaugurated the Flavian Amphitheatre with 100 days of extravagant games, establishing the architectural pinnacle of Roman public entertainment.",
        "deepDive": {
            "context": "Commissioned by Emperor Vespasian on the reclaimed grounds of Nero's hated Golden House, the massive stone amphitheater was designed to return public land to the citizens of Rome and glorify the Flavian dynasty.",
            "whatHappened": "Titus opened the arena with a legendary festival featuring gladiatorial combats, wild beast hunts, and simulated naval battles (naumachiae) in the flooded arena floor. Poets and chroniclers marveled at the engineering brilliance of the velarium awning and subterranean hypogeum cages.",
            "legacy": "The Colosseum became the enduring global symbol of Roman imperial architectural majesty, engineering prowess, and civic spectacle."
        },
        "wikiTitle": "Colosseum",
        "wikiUrl": "https://en.wikipedia.org/wiki/Colosseum"
    },
    {
        "id": "evt-0097-ban-chao-rome",
        "title": "Ban Chao Dispatches Gan Ying to Da Qin (Rome)",
        "year": 97,
        "dateDisplay": "97 AD",
        "lat": 31.5126,
        "lng": 54.3413,
        "locationName": "Persian Gulf / Parthian Empire",
        "category": "exploration",
        "significance": 8,
        "summary": "Han Dynasty general Ban Chao sent his envoy Gan Ying to explore the western limits of Eurasia, reaching the shores of the Persian Gulf and establishing direct contact horizons with Rome.",
        "deepDive": {
            "context": "During the height of the Pax Romana and Pax Sinica, the Han Dynasty successfully reopened and secured the Silk Road under the brilliant generalship of Ban Chao, fostering intense curiosity about the great empire at the opposite end of the known world known to the Chinese as 'Da Qin'.",
            "whatHappened": "Gan Ying traveled across the Pamir Mountains and through Parthia to the Persian Gulf, intending to sail to Italy. However, Parthian sailors discouraged him with harrowing tales of a perilous multi-year maritime voyage, forcing him to turn back with vital intelligence on Western trade routes.",
            "legacy": "Although direct Han-Roman diplomatic contact was never fully realized, the mission marked a monumental peak in early trans-Eurasian geographical exploration and Silk Road integration."
        },
        "wikiTitle": "Gan_Ying",
        "wikiUrl": "https://en.wikipedia.org/wiki/Gan_Ying"
    },

    # --- CENTURY 2 (101–200 AD) ---
    {
        "id": "evt-0106-trajan-dacia",
        "title": "Trajan Conquers Dacia and Annexes Arabia",
        "year": 106,
        "dateDisplay": "106 AD",
        "lat": 45.9432,
        "lng": 22.9094,
        "locationName": "Sarmizegetusa Regia, Dacia",
        "category": "conflict",
        "significance": 9,
        "summary": "Emperor Trajan's decisive victory over King Decebalus enriched Rome with Dacian gold mines, while concurrent annexation of Nabataea secured control over lucrative spice routes.",
        "deepDive": {
            "context": "Dacia posed a persistent threat to Rome's Danubian frontier and possessed immense gold and silver reserves desperately needed to stabilize the imperial currency and treasury under Trajan.",
            "whatHappened": "Following two brutal military campaigns featuring the engineering marvel of Trajan's Bridge across the Danube, Roman legions breached Sarmizegetusa. Decebalus died by suicide, and Dacia was transformed into a prosperous Roman province, commemorated by Trajan's Column in Rome.",
            "legacy": "The conquest infused vast wealth into the Roman economy, birthed the Latin-rooted language and culture of modern Romania, and marked the territorial zenith of the Roman Empire."
        },
        "wikiTitle": "Trajan's_Dacian_Wars",
        "wikiUrl": "https://en.wikipedia.org/wiki/Trajan%27s_Dacian_Wars"
    },
    {
        "id": "evt-0117-hadrian-wall",
        "title": "Accession of Hadrian and Construction of Hadrian's Wall",
        "year": 117,
        "dateDisplay": "122 AD",
        "lat": 55.0235,
        "lng": -2.3158,
        "locationName": "Northern Britannia",
        "category": "politics",
        "significance": 9,
        "summary": "Emperor Hadrian abandoned Trajan's overextended conquests in the East and ordered the construction of a massive stone wall across northern Britain to demarcate the imperial frontier.",
        "deepDive": {
            "context": "Realizing that endless territorial expansion was economically and militarily unsustainable, Hadrian instituted a pragmatic doctrine of defensive consolidation, traveling extensively across every province to inspect frontier defenses.",
            "whatHappened": "Beginning in 122 AD, legions in Britannia constructed an 80-mile stone and turf wall stretching from the Solway Firth to the River Tyne, complete with milecastles, turrets, and garrison forts at regular intervals.",
            "legacy": "Hadrian's Wall became the most iconic symbol of Roman frontier engineering, regulating immigration, customs, trade, and defense for nearly three centuries."
        },
        "wikiTitle": "Hadrian's_Wall",
        "wikiUrl": "https://en.wikipedia.org/wiki/Hadrian%27s_Wall"
    },
    {
        "id": "evt-0132-bar-kokhba",
        "title": "Bar Kokhba Revolt in Judea",
        "year": 132,
        "dateDisplay": "132–136 AD",
        "lat": 31.7683,
        "lng": 35.2137,
        "locationName": "Judea / Aelia Capitolina",
        "category": "conflict",
        "significance": 8,
        "summary": "Simon bar Kokhba led a fierce national revolt of Jews in Judea against Roman rule, inflicting heavy casualties before being crushed by Julius Severus.",
        "deepDive": {
            "context": "Tensions boiled over in Judea due to Hadrian's decision to found the pagan colony of Aelia Capitolina on the ruins of Jerusalem and plans to build a temple to Jupiter on the Temple Mount.",
            "whatHappened": "Bar Kokhba established an independent Jewish state that held out against Rome for three years. Hadrian recalled his best general, Julius Severus, from Britain, who adopted a scorched-earth strategy of attrition that systematically starved and crushed the insurgency.",
            "legacy": "The brutal aftermath led to heavy casualties, the renaming of the province to Syria Palaestina, and a profound acceleration of the Jewish Diaspora across the Mediterranean world."
        },
        "wikiTitle": "Bar_Kokhba_revolt",
        "wikiUrl": "https://en.wikipedia.org/wiki/Bar_Kokhba_revolt"
    },
    {
        "id": "evt-0142-zhang-heng-seismoscope",
        "title": "Zhang Heng Invents the First Seismoscope",
        "year": 132,
        "dateDisplay": "132 AD",
        "lat": 34.6963,
        "lng": 112.4540,
        "locationName": "Luoyang, Han Dynasty China",
        "category": "science",
        "significance": 9,
        "summary": "Polymath Zhang Heng of the Han Dynasty unveiled the 'Houfeng Didong Yi', the world's first instrument capable of detecting distant earthquakes across the empire.",
        "deepDive": {
            "context": "Natural disasters were viewed in Han cosmology as crucial cosmic omens reflecting imperial misrule or heavenly displeasure, making rapid and accurate earthquake detection vital for relief coordination and ritual penance.",
            "whatHappened": "Zhang Heng constructed a bronze urn containing an internal pendulum. When a seismic wave shook the instrument from afar, the inertia tipped a delicate lever system that dropped a bronze ball from one of eight dragon mouths into the mouth of a bronze toad below, indicating the precise directional origin of the tremor.",
            "legacy": "This remarkable scientific invention predated European seismology by over seventeen centuries and cemented Zhang Heng's legacy as one of antiquity's greatest natural philosophers."
        },
        "wikiTitle": "Zhang_Heng",
        "wikiUrl": "https://en.wikipedia.org/wiki/Zhang_Heng"
    },
    {
        "id": "evt-0165-antonine-plague",
        "title": "Outbreak of the Antonine Plague",
        "year": 165,
        "dateDisplay": "165–180 AD",
        "lat": 33.3152,
        "lng": 44.3661,
        "locationName": "Seleucia / Roman Empire",
        "category": "disaster",
        "significance": 10,
        "summary": "Returning Roman legions brought back a devastating pandemic—likely smallpox or measles—from Mesopotamia, ravaging the population and weakening the Pax Romana.",
        "deepDive": {
            "context": "The Roman Empire was at its peak interconnected glory when victorious troops under Lucius Verus sacked Seleucia on the Tigris, inadvertently unleashing a virulent pathogen into the Mediterranean trade network.",
            "whatHappened": "The pandemic spread rapidly from the Euphrates to Britain and the Rhine. Up to a third of the empire's population perished, including soldiers on the Danubian frontier and eventually Co-Emperor Lucius Verus and Marcus Aurelius himself.",
            "legacy": "The Antonine Plague devastated the imperial economy, crippled military recruitment, strained agricultural production, and marked the definitive beginning of the end of the Golden Age of the Roman Empire."
        },
        "wikiTitle": "Antonine_Plague",
        "wikiUrl": "https://en.wikipedia.org/wiki/Antonine_Plague"
    },
    {
        "id": "evt-0180-marcus-aurelius-meditations",
        "title": "Marcus Aurelius Writes 'Meditations' on the Frontier",
        "year": 180,
        "dateDisplay": "180 AD",
        "lat": 48.3061,
        "lng": 14.2861,
        "locationName": "Vindobona (Vienna), Danubian Limes",
        "category": "culture",
        "significance": 9,
        "summary": "Emperor-philosopher Marcus Aurelius penned his personal Stoic reflections while campaigning against Germanic tribes on the freezing Danubian frontier.",
        "deepDive": {
            "context": "Plagued by unending barbarian invasions, economic crisis, and the devastating Antonine Plague, Emperor Marcus Aurelius sought solace and ethical guidance in Stoic philosophy while living in military tents along the Danube.",
            "whatHappened": "In his private journals written in Greek—later titled 'Meditations'—Aurelius meditated on duty, mortality, self-restraint, and the cosmic harmony of the universe without ever intending them for publication.",
            "legacy": "The work became one of the greatest masterpieces of ancient philosophy, offering timeless ethical wisdom that resonated across subsequent civilizations and centuries."
        },
        "wikiTitle": "Meditations",
        "wikiUrl": "https://en.wikipedia.org/wiki/Meditations"
    },
    {
        "id": "evt-0184-yellow-turban-rebellion",
        "title": "Outbreak of the Yellow Turban Rebellion",
        "year": 184,
        "dateDisplay": "184 AD",
        "lat": 36.6512,
        "lng": 117.1201,
        "locationName": "Shandong / Northern China",
        "category": "conflict",
        "significance": 10,
        "summary": "A massive peasant uprising led by Zhang Jue wearing yellow headscarves shattered the Han Dynasty, triggering warlord chaos and leading to the Three Kingdoms era.",
        "deepDive": {
            "context": "Decades of severe agrarian distress, landlord exploitation, government corruption, and devastating floods drove millions of starving peasants into religious secret societies promising millenarian salvation.",
            "whatHappened": "Zhang Jue launched a synchronized uprising under the banner of the 'Way of Supreme Peace'. Although imperial armies and regional warlords eventually suppressed the main rebel armies, the reliance on provincial strongmen permanently shattered central Han authority.",
            "legacy": "The rebellion initiated the cataclysmic collapse of the Han Dynasty, immortalized in Chinese literature and history as the turbulent, romanticized era of the Three Kingdoms."
        },
        "wikiTitle": "Yellow_Turban_Rebellion",
        "wikiUrl": "https://en.wikipedia.org/wiki/Yellow_Turban_Rebellion"
    },
    {
        "id": "evt-0193-severan-dynasty",
        "title": "Septimius Severus Seizes Power and Founds Severan Dynasty",
        "year": 193,
        "dateDisplay": "193 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Roman Empire",
        "category": "politics",
        "significance": 8,
        "summary": "General Septimius Severus marched his Danubian legions on Rome to avenge Pertinax, establishing a militaristic dynasty that transformed the Roman state.",
        "deepDive": {
            "context": "The assassination of Emperor Commodus and the farcical auction of the imperial purple by the Praetorian Guard plunged Rome into civil war among competing frontier generals.",
            "whatHappened": "Severus outmaneuvered rivals Didius Julianus, Pescennius Niger, and Clodius Albinus in lightning campaigns. Once secure, he disbanded the corrupt Praetorian Guard, replaced them with elite frontier troops, and famously advised his sons: 'Enrich the soldiers, scorn everyone else.'",
            "legacy": "The Severan era shifted the Roman Empire toward overt militarism, increased provincial representation in the Senate, and laid the groundwork for the Crisis of the Third Century."
        },
        "wikiTitle": "Septimius_Severus",
        "wikiUrl": "https://en.wikipedia.org/wiki/Septimius_Severus"
    },

    # --- CENTURY 3 (201–300 AD) ---
    {
        "id": "evt-0208-red-cliffs",
        "title": "Battle of Red Cliffs (Chibi)",
        "year": 208,
        "dateDisplay": "208 AD",
        "lat": 29.8973,
        "lng": 113.6284,
        "locationName": "Yangtze River, China",
        "category": "conflict",
        "significance": 10,
        "summary": "Southern allied forces under Liu Bei and Sun Quan decisively defeated northern warlord Cao Cao's massive armada, cementing the tripartite division of China.",
        "deepDive": {
            "context": "Warlord Cao Cao had unified northern China and swept south across the Yangtze River with an overwhelming naval and infantry force, threatening to annihilate remaining southern resistance and reconstitute the Han Empire under his sole rule.",
            "whatHappened": "Utilizing stratagems, fire ships, and a clever exploitation of winter easterly winds, the allied commanders Zhou Yu and Zhuge Liang launched a devastating surprise attack that incinerated Cao Cao's chained warships on the Yangtze River.",
            "legacy": "The battle thwarted China's reunification, permanently establishing the Three Kingdoms (Wei, Shu, and Wu) and inspiring the greatest epic novel in Chinese literature, 'Romance of the Three Kingdoms'."
        },
        "wikiTitle": "Battle_of_Red_Cliffs",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Red_Cliffs"
    },
    {
        "id": "evt-0224-sassanid-empire",
        "title": "Ardashir I Founds the Sassanid Empire",
        "year": 224,
        "dateDisplay": "224 AD",
        "lat": 30.7752,
        "lng": 51.5833,
        "locationName": "Battle of Hormozdgan, Pars, Persia",
        "category": "politics",
        "significance": 10,
        "summary": "Ardashir I defeated Artabanus IV, overthrowing the Parthian Arsacid dynasty and establishing the resurgent Sassanid Persian Empire.",
        "deepDive": {
            "context": "The Arsacid Parthian Empire had grown politically fractured and exhausted by centuries of recurrent warfare with Rome, creating a power vacuum in the Iranian plateau.",
            "whatHappened": "Ardashir, local ruler of Pars in southwestern Iran, mobilized loyal Persian nobility and defeated the last Parthian King of Kings at the Battle of Hormozdgan. He established a centralized monarchy allied tightly with Zoroastrian clergy as state religion.",
            "legacy": "The Sassanid Empire emerged as Rome's most formidable, culturally sophisticated geopolitical rival for the next four centuries, reshaping Near Eastern trade, religion, and warfare."
        },
        "wikiTitle": "Sasanian_Empire",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sasanian_Empire"
    },
    {
        "id": "evt-0230-nagarjuna-madhyamaka",
        "title": "Nagarjuna and the Zenith of Madhyamaka Philosophy",
        "year": 230,
        "dateDisplay": "c. 200–250 AD",
        "lat": 16.5062,
        "lng": 80.6480,
        "locationName": "Amaravati, Andhra Pradesh, India",
        "category": "culture",
        "significance": 8,
        "summary": "Buddhist philosopher Nagarjuna articulated the Madhyamaka (Middle Way) philosophy, profoundly shaping Mahayana Buddhist thought across Asia.",
        "deepDive": {
            "context": "During the vibrant cultural flowering of the Satavahana Empire in southern India, Buddhist scholasticism flourished as scholars sought to synthesize and deepen the philosophical foundations of early Buddhist texts.",
            "whatHappened": "Through seminal treatises such as the 'Mulamadhyamakakarika', Nagarjuna rigorously argued for the doctrine of 'Śūnyatā' (emptiness), demonstrating that all phenomena are devoid of intrinsic independent existence while operating dependently.",
            "legacy": "Nagarjuna's intellectual breakthrough became foundational to Mahayana Buddhism, deeply influencing Tibetan, Chinese, Japanese, and Korean philosophical traditions for millennia."
        },
        "wikiTitle": "Nāgārjuna",
        "wikiUrl": "https://en.wikipedia.org/wiki/N%C4%81g%C4%81rjuna"
    },
    {
        "id": "evt-0250-maya-classic-tikal",
        "title": "Rise of Classic Maya Dynasties at Tikal",
        "year": 250,
        "dateDisplay": "c. 250 AD",
        "lat": 17.2220,
        "lng": -89.6237,
        "locationName": "Tikal, Petén Basin, Guatemala",
        "category": "culture",
        "significance": 9,
        "summary": "The coronation of Yax Ehb Xook's dynastic descendants initiated the monumental Classic Period of Maya civilization at Tikal.",
        "deepDive": {
            "context": "The dense tropical rainforests of the Mesoamerican lowlands witnessed an explosion of sophisticated agricultural terracing, monumental stone architecture, and complex hieroglyphic literacy.",
            "whatHappened": "Tikal emerged as a dominant metropolitan superpower in the Maya heartland, constructing towering stepped pyramids, astronomical observatories, and carved stelae recording divine dynastic lineages and warfare.",
            "legacy": "This era established the architectural, mathematical, and astronomical pinnacle of Maya civilization, creating a vibrant network of city-states across Central America."
        },
        "wikiTitle": "Tikal",
        "wikiUrl": "https://en.wikipedia.org/wiki/Tikal"
    },
    {
        "id": "evt-0260-valerian-captured",
        "title": "Shapur I Captures Roman Emperor Valerian",
        "year": 260,
        "dateDisplay": "260 AD",
        "lat": 36.3314,
        "lng": 43.1436,
        "locationName": "Edessa, Mesopotamia",
        "category": "conflict",
        "significance": 10,
        "summary": "Sassanid King Shapur I defeated and captured Roman Emperor Valerian in battle, plunging the Roman Empire into its deepest existential crisis.",
        "deepDive": {
            "context": "Amid the anarchic Crisis of the Third Century, Roman Emperor Valerian marched east to halt sweeping Sassanid incursions into Roman Syria and Mesopotamia.",
            "whatHappened": "At the Battle of Edessa, Shapur I decisively outmaneuvered the Roman army and captured Valerian alive during peace negotiations. Valerian spent the remainder of his life in Persian captivity, an unprecedented humiliation commemorated in Sassanid rock reliefs at Naqsh-e Rustam.",
            "legacy": "The disaster fractured the Roman Empire into three competing parts (the central empire, the Gallic Empire, and the Palmyrene Empire) before eventual reunification by Aurelian."
        },
        "wikiTitle": "Battle_of_Edessa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Edessa"
    },
    {
        "id": "evt-0271-battle-of-placentia",
        "title": "Aurelian Fortifies Rome and Reconstructs the Empire",
        "year": 271,
        "dateDisplay": "271 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Italy",
        "category": "politics",
        "significance": 9,
        "summary": "Emperor Aurelian ('Restorer of the World') began constructing massive defensive brick walls around Rome and successfully reunified the splintered empire.",
        "deepDive": {
            "context": "Barbarian Alemanni tribes had recently breached the Alps and raided deep into northern Italy, exposing Rome's shocking vulnerability after centuries of secure internal peace.",
            "whatHappened": "Aurelian rallied Roman legions, drove out the invaders, and immediately initiated construction of the colossal Aurelian Walls—a nearly 19-kilometer fortification enclosing all seven hills of Rome. He subsequently reconquered both the breakaway Gallic and Palmyrene empires.",
            "legacy": "Aurelian's brilliant military campaigns saved the Roman state from total collapse, while his massive walls defined Rome's urban defensive perimeter for over a millennium."
        },
        "wikiTitle": "Aurelian",
        "wikiUrl": "https://en.wikipedia.org/wiki/Aurelian"
    },
    {
        "id": "evt-0285-diocletian-tetrarchy",
        "title": "Diocletian Establishes the Tetrarchy",
        "year": 285,
        "dateDisplay": "285–293 AD",
        "lat": 44.5108,
        "lng": 18.6653,
        "locationName": "Nicomedia / Sirmium",
        "category": "politics",
        "significance": 10,
        "summary": "Emperor Diocletian radically restructured the Roman Empire by dividing administrative power among two Augusti and two Caesars, ending the Third Century Crisis.",
        "deepDive": {
            "context": "Fifty years of civil wars, assassinations, economic hyperinflation, and barbarian raids had brought the Roman Empire to the brink of permanent dissolution.",
            "whatHappened": "Recognizing that the empire was too vast for a single mortal ruler, Diocletian appointed Maximian as co-emperor, later adding Galerius and Constantius Chlorus as junior Caesars. He decentralized administration, reformed taxation, and separated military command from civil governance.",
            "legacy": "The Tetrarchy successfully restored internal stability and secured the frontiers, though it also set the administrative precedent for the permanent eventual division of the Roman world."
        },
        "wikiTitle": "Tetrarchy",
        "wikiUrl": "https://en.wikipedia.org/wiki/Tetrarchy"
    },
    {
        "id": "evt-0293-moche-sipan",
        "title": "Rise of the Moche Civilization and Royal Tombs of Sipan",
        "year": 293,
        "dateDisplay": "c. 250–300 AD",
        "lat": -6.8044,
        "lng": -79.6083,
        "locationName": "Huaca Rajada, Sipán, Peru",
        "category": "culture",
        "significance": 8,
        "summary": "The Moche civilization flourished along the arid coastal deserts of Peru, constructing monumental adobe pyramids and mastering metallurgy.",
        "deepDive": {
            "context": "Thriving in one of the world's most arid coastal deserts, the Moche engineered complex irrigation canals from Andean snowmelt to turn river valleys into lush agricultural oases.",
            "whatHappened": "Ruled by divine warrior-priests known as the Lords of Sipán, Moche society produced breathtaking gold, silver, and copper metallurgy, alongside incredibly expressive, realistic portrait ceramics depicting daily life, mythology, and ritual warfare.",
            "legacy": "The Moche left behind some of the most spectacular archaeological treasures in the Americas, shedding profound light on early Andean statecraft and ritual art."
        },
        "wikiTitle": "Moche_culture",
        "wikiUrl": "https://en.wikipedia.org/wiki/Moche_culture"
    },

    # --- CENTURY 4 (301–400 AD) ---
    {
        "id": "evt-0312-milvian-bridge",
        "title": "Battle of the Milvian Bridge and Constantine's Conversion",
        "year": 312,
        "dateDisplay": "312 AD",
        "lat": 41.9333,
        "lng": 12.4667,
        "locationName": "Milvian Bridge, Rome",
        "category": "culture",
        "significance": 10,
        "summary": "Constantine the Great defeated Maxentius after seeing a Christian vision in the sky, transforming Christianity from a persecuted sect into the favored religion of the Roman Empire.",
        "deepDive": {
            "context": "Civil war erupted between rival claimants to the Western Roman Empire. Constantine marched on Rome to confront his rival Maxentius at the Tiber River with inferior numbers.",
            "whatHappened": "According to Christian historians, Constantine saw a vision of the Chi-Rho symbol in the sky bearing the words 'In this sign, conquer'. He ordered his soldiers to paint the emblem on their shields, won a stunning victory at the Milvian Bridge, and subsequently issued the Edict of Milan legalizing Christianity.",
            "legacy": "This pivotal moment permanently altered European history, initiating the Christianization of the Roman Empire and laying the foundation for medieval Christendom."
        },
        "wikiTitle": "Battle_of_the_Milvian_Bridge",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_the_Milvian_Bridge"
    },
    {
        "id": "evt-0325-council-of-nicea",
        "title": "Convening of the First Council of Nicaea",
        "year": 325,
        "dateDisplay": "325 AD",
        "lat": 40.4253,
        "lng": 29.7214,
        "locationName": "Nicaea (İznik), Bithynia",
        "category": "politics",
        "significance": 10,
        "summary": "Emperor Constantine convened the first ecumenical council of Christian bishops to resolve theological disputes, producing the foundational Nicene Creed.",
        "deepDive": {
            "context": "Bitter theological controversies—specifically the Arian dispute over the divine nature of Jesus Christ—threatened to fracture the newly unified Christian church and destabilize the Roman state.",
            "whatHappened": "Constantine summoned hundreds of bishops from across the Roman world to Nicaea, presiding over debates and pressing for a unified doctrinal consensus. The council overwhelmingly condemned Arianism and formulated the Nicene Creed, establishing orthodox Christian dogma.",
            "legacy": "The Council of Nicaea established the precedent for imperial-papal cooperation in defining religious orthodoxy, creating a unified creed still recited by millions today."
        },
        "wikiTitle": "First_Council_of_Nicaea",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Council_of_Nicaea"
    },
    {
        "id": "evt-0330-constantinople",
        "title": "Dedication of Constantinople as New Rome",
        "year": 330,
        "dateDisplay": "330 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople (Istanbul)",
        "category": "politics",
        "significance": 10,
        "summary": "Emperor Constantine officially dedicated his magnificent new capital on the Bosporus, shifting the geopolitical center of the Roman world to the East.",
        "deepDive": {
            "context": "Recognizing the strategic economic and military superiority of the wealthy Eastern provinces over a decaying Rome, Constantine selected the ancient Greek colony of Byzantium for his imperial capital.",
            "whatHappened": "Surrounded by impregnable triple walls, adorned with art plundered from across the Mediterranean, and blessed with unrivaled control over Black Sea and Aegean trade routes, Constantinople was inaugurated with grand multi-day celebrations.",
            "legacy": "The city became the beating heart of the Byzantine Empire, preserving Greco-Roman civilization, law, and commerce for over a thousand years until 1453."
        },
        "wikiTitle": "Constantinople",
        "wikiUrl": "https://en.wikipedia.org/wiki/Constantinople"
    },
    {
        "id": "evt-0372-buddhism-goguryeo",
        "title": "Introduction of Buddhism to Goguryeo (Korea)",
        "year": 372,
        "dateDisplay": "372 AD",
        "lat": 39.0392,
        "lng": 125.7625,
        "locationName": "Pyongyang, Goguryeo Kingdom, Korea",
        "category": "culture",
        "significance": 8,
        "summary": "Monk Sundo arrived from Former Qin China bearing Buddhist scriptures and statues to the northern Korean kingdom of Goguryeo, initiating Korean Buddhist history.",
        "deepDive": {
            "context": "During the tumultuous Sixteen Kingdoms period in China, northern Korean kingdoms actively engaged in diplomatic and cultural exchanges with continental Chinese dynasties.",
            "whatHappened": "King Sosurim of Goguryeo officially welcomed the Chinese monk Sundo, promptly establishing state academies and royal monasteries to integrate Buddhist philosophy and Confucian statecraft into Korean governance.",
            "legacy": "This event sparked a profound cultural renaissance across the Korean peninsula, paving the way for the transmission of Buddhism to Baekje, Silla, and eventually Japan."
        },
        "wikiTitle": "Buddhism_in_Korea",
        "wikiUrl": "https://en.wikipedia.org/wiki/Buddhism_in_Korea"
    },
    {
        "id": "evt-0378-battle-of-adrianople",
        "title": "Battle of Adrianople and Death of Valens",
        "year": 378,
        "dateDisplay": "378 AD",
        "lat": 41.6772,
        "lng": 26.5556,
        "locationName": "Adrianople (Edirne), Thrace",
        "category": "conflict",
        "significance": 10,
        "summary": "Gothic cavalry annihilated the Roman field army and killed Emperor Valens, shattering the myth of Roman invincibility and altering European military tactics.",
        "deepDive": {
            "context": "Fleeing the advancing Huns, massive Gothic populations crossed the Danube into Roman territory. Abusive treatment by corrupt Roman officials drove the Goths into open revolt.",
            "whatHappened": "Eager for personal glory, Eastern Emperor Valens attacked the Gothic wagon laager at Adrianople without waiting for Western reinforcements. Gothic heavy cavalry charged out of the hills mid-battle, surrounding and slaughtering two-thirds of the Roman army alongside Valens himself.",
            "legacy": "Adrianople marked a turning point in military history, demonstrating the supremacy of heavy cavalry over traditional Roman infantry and signaling the beginning of the collapse of the Western Roman frontier."
        },
        "wikiTitle": "Battle_of_Adrianople",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Adrianople"
    },
    {
        "id": "evt-0381-council-of-constantinople",
        "title": "First Council of Constantinople",
        "year": 381,
        "dateDisplay": "381 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople, Byzantine Empire",
        "category": "politics",
        "significance": 8,
        "summary": "Emperor Theodosius I convened the Second Ecumenical Council, confirming the Nicene Creed and establishing Nicene Christianity as the exclusive state religion of Rome.",
        "deepDive": {
            "context": "Decades of theological debate regarding the divinity of the Holy Spirit and lingering Arian factions required definitive imperial resolution under the staunchly orthodox Emperor Theodosius I.",
            "whatHappened": "The council completed the Nicene-Constantinopolitan Creed, condemned remaining heresies, and formally elevated the See of Constantinople to second rank behind Rome.",
            "legacy": "By outlawing paganism and heresy while cementing orthodox Christian doctrine, the council permanently welded imperial Roman law to Christian ecclesiastical authority."
        },
        "wikiTitle": "First_Council_of_Constantinople",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Council_of_Constantinople"
    },
    {
        "id": "evt-0395-roman-empire-split",
        "title": "Permanent Division of the Roman Empire",
        "year": 395,
        "dateDisplay": "395 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome and Constantinople",
        "category": "politics",
        "significance": 10,
        "summary": "Following the death of Theodosius I, the Roman Empire was permanently partitioned between his young sons Honorius (West) and Arcadius (East).",
        "deepDive": {
            "context": "The vast Mediterranean world had experienced administrative partitions before, but intense court rivalries, linguistic differences between Latin West and Greek East, and distinct economic pressures made a permanent split inevitable.",
            "whatHappened": "The dying Emperor Theodosius divided the empire between Honorius in Milan/Ravenna and Arcadius in Constantinople under the regency of ambitious generals like Stilicho and Rufinus.",
            "legacy": "The Western Roman Empire entered a fatal spiral of economic decay and barbarian invasions leading to its collapse in 476, while the Eastern Byzantine Empire endured for another thousand years."
        },
        "wikiTitle": "Fall_of_the_Western_Roman_Empire",
        "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_the_Western_Roman_Empire"
    },
    {
        "id": "evt-0400-aksum-expansion",
        "title": "Peak and Christianization of the Kingdom of Aksum",
        "year": 400,
        "dateDisplay": "c. 350–400 AD",
        "lat": 14.1319,
        "lng": 38.7278,
        "locationName": "Aksum, Ethiopian Highlands",
        "category": "exploration",
        "significance": 8,
        "summary": "The Kingdom of Aksum reigned as a major global trading superpower linking the Roman Empire, India, and the interior of Africa while minting sophisticated gold coinage.",
        "deepDive": {
            "context": "Strategically situated in the Ethiopian highlands overlooking the Red Sea, Aksum controlled vital maritime and overland trade networks connecting the Mediterranean world with the Indian Ocean.",
            "whatHappened": "Following King Ezana's conversion to Christianity in the 4th century, Aksum erected monumental monolithic obelisk stelae, established Ge'ez as a literary language, and minted renowned gold coins used across international markets.",
            "legacy": "Aksum preserved one of the oldest Christian traditions in the world and anchored East African maritime commerce for centuries."
        },
        "wikiTitle": "Kingdom_of_Aksum",
        "wikiUrl": "https://en.wikipedia.org/wiki/Kingdom_of_Aksum"
    },

    # --- CENTURY 5 (401–500 AD) ---
    {
        "id": "evt-0410-sack-of-rome",
        "title": "Visigoths Under Alaric Sack Rome",
        "year": 410,
        "dateDisplay": "410 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Italy",
        "category": "conflict",
        "significance": 10,
        "summary": "Alaric's Visigoths breached the walls of Rome and sacked the Eternal City for three days, sending psychological shockwaves throughout the Mediterranean world.",
        "deepDive": {
            "context": "Repeated refusals by the Western Roman court in Ravenna to grant land and grain subsidies to Alaric's federate Goths drove the barbarian king to lay siege to the undefended capital.",
            "whatHappened": "On August 24, 410, the Salarian Gate was opened—whether by treachery or starvation—and Visigothic warriors poured into Rome, plundering palaces, temples, and villas while sparing most churches.",
            "legacy": "The sack of Rome shattered the illusion of eternal imperial invincibility, inspiring Augustine to write 'City of God' to comfort distraught Christians questioning God's favor."
        },
        "wikiTitle": "Sack_of_Rome_(410)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sack_of_Rome_(410)"
    },
    {
        "id": "evt-0431-council-of-ephesus",
        "title": "Council of Ephesus and Christological Schism",
        "year": 431,
        "dateDisplay": "431 AD",
        "lat": 37.9404,
        "lng": 27.3653,
        "locationName": "Ephesus, Asia Minor",
        "category": "politics",
        "significance": 8,
        "summary": "Emperor Theodosius II convened the Council of Ephesus, which condemned Nestorianism and sparked the first major permanent schism in global Christianity.",
        "deepDive": {
            "context": "Intense theological rivalries between the theological schools of Alexandria and Antioch over the divine and human natures of Jesus Christ polarized the Eastern church.",
            "whatHappened": "Led by Cyril of Alexandria, the council condemned Patriarch Nestorius of Constantinople for separating Christ's divine and human natures, affirming the Virgin Mary as 'Theotokos' (Mother of God).",
            "legacy": "Nestorian Christians fled eastward into Sassanid Persia, India, and eventually Tang China, establishing a vast missionary network across Central Asia."
        },
        "wikiTitle": "Council_of_Ephesus",
        "wikiUrl": "https://en.wikipedia.org/wiki/Council_of_Ephesus"
    },
    {
        "id": "evt-0451-battle-catalunian-plains",
        "title": "Battle of the Catalaunian Plains vs. Attila the Hun",
        "year": 451,
        "dateDisplay": "451 AD",
        "lat": 48.9566,
        "lng": 4.3631,
        "locationName": "Catalaunian Plains (Chalons), Gaul",
        "category": "conflict",
        "significance": 10,
        "summary": "A coalition of Roman legions and Visigothic federates under Aetius halted Attila the Hun's devastating invasion of Western Europe.",
        "deepDive": {
            "context": "Attila the Hun, known as the 'Scourge of God', crossed the Rhine with a massive horde of nomadic warriors and Germanic vassals, ravaging Gaul and threatening the survival of Western civilization.",
            "whatHappened": "Roman general Flavius Aetius cobbled together a desperate coalition including Visigoths under Theodoric I. The two colossal armies clashed in a brutally bloody battle on the Catalaunian Plains; although King Theodoric fell, Attila's forces were checked and forced to retreat.",
            "legacy": "This rare cooperation between Romans and Germanic tribes broke the aura of invincibility surrounding the Hunnic Empire, leading to its rapid dissolution upon Attila's death."
        },
        "wikiTitle": "Battle_of_the_Catalaunian_Plains",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_the_Catalaunian_Plains"
    },
    {
        "id": "evt-0455-sack-of-rome-vandals",
        "title": "Vandals Sack Rome Under King Gaiseric",
        "year": 455,
        "dateDisplay": "455 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Italy",
        "category": "conflict",
        "significance": 9,
        "summary": "King Gaiseric sailed his Vandal fleet from North Africa to sack Rome for two weeks, giving birth to the term 'vandalism' for senseless destruction.",
        "deepDive": {
            "context": "The assassination of Emperor Valentinian III destroyed the fragile political alliance between Rome and the Vandal Kingdom of North Africa, prompting Gaiseric to launch a naval expedition against Italy.",
            "whatHappened": "Finding Rome defenseless, Pope Leo I persuaded Gaiseric to spare the inhabitants from slaughter and arson, but Vandal troops systematically stripped the city of its wealth, statues, and imperial treasures.",
            "legacy": "The systematic pillage sealed the irrevocable economic and political collapse of the Western Roman Empire."
        },
        "wikiTitle": "Sack_of_Rome_(455)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sack_of_Rome_(455)"
    },
    {
        "id": "evt-0476-fall-of-rome",
        "title": "Deposition of Romulus Augustulus and Fall of the Western Roman Empire",
        "year": 476,
        "dateDisplay": "476 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Ravenna, Italy",
        "category": "politics",
        "significance": 10,
        "summary": "Germanic general Odoacer deposed the last Western Roman Emperor, Romulus Augustulus, sending the imperial regalia to Constantinople and ending ancient Rome.",
        "deepDive": {
            "context": "For decades, Germanic mercenary generals had wielded actual political power behind puppet emperors in Ravenna while the Western empire's tax base and territorial integrity evaporated.",
            "whatHappened": "When Odoacer's mercenary troops demanded land grants and were refused, Odoacer deposed the teenage emperor Romulus Augustulus. Crucially, instead of claiming the purple, he ruled Italy as a king under nominal subordination to the Eastern Emperor in Constantinople.",
            "legacy": "Traditionally marked by historians as the definitive dividing line between Antiquity and the Middle Ages in Europe."
        },
        "wikiTitle": "Fall_of_the_Western_Roman_Empire",
        "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_the_Western_Roman_Empire"
    },
    {
        "id": "evt-0486-clovis-soissons",
        "title": "Clovis Defeats Syagrius and Unifies the Franks",
        "year": 486,
        "dateDisplay": "486 AD",
        "lat": 49.3808,
        "lng": 3.3258,
        "locationName": "Soissons, Gaul",
        "category": "conflict",
        "significance": 9,
        "summary": "Clovis, king of the Salian Franks, defeated the last Roman rump state in Gaul at Soissons, laying the territorial foundation for modern France.",
        "deepDive": {
            "context": "Following the collapse of central Roman authority in the West, Roman general Syagrius ruled an independent enclave in northern Gaul between the Somme and Loire rivers.",
            "whatHappened": "Ambitious Frankish chieftain Clovis led his warriors to a decisive victory at the Battle of Soissons, absorbing Syagrius's territory and rapidly expanding Frankish hegemony across Gaul.",
            "legacy": "Clovis founded the Merovingian dynasty and cleverly converted to orthodox Catholic Christianity rather than Arianism, securing the vital backing of the Gallo-Roman episcopate."
        },
        "wikiTitle": "Clovis_I",
        "wikiUrl": "https://en.wikipedia.org/wiki/Clovis_I"
    },
    {
        "id": "evt-0493-theodoric-ostrogoths",
        "title": "Theodoric the Great Establishes the Ostrogothic Kingdom in Italy",
        "year": 493,
        "dateDisplay": "493 AD",
        "lat": 44.4184,
        "lng": 12.2015,
        "locationName": "Ravenna, Italy",
        "category": "politics",
        "significance": 8,
        "summary": "Theodoric the Great defeated Odoacer and established a prosperous, culturally tolerant Ostrogothic kingdom centered in Ravenna.",
        "deepDive": {
            "context": "Commissioned by Byzantine Emperor Zeno to oust Odoacer from Italy, Ostrogothic leader Theodoric led his people across the Alps into the Italian peninsula.",
            "whatHappened": "After a protracted war, Theodoric eliminated Odoacer at a banquet in Ravenna and established a dual-administration system that preserved Roman law, senate institutions, and municipal infrastructure while granting military dominance to the Goths.",
            "legacy": "Theodoric's reign brought a brief cultural golden age of peace and architectural restoration to Italy before subsequent wars devastated the peninsula."
        },
        "wikiTitle": "Theodoric_the_Great",
        "wikiUrl": "https://en.wikipedia.org/wiki/Theodoric_the_Great"
    },
    {
        "id": "evt-0500-gupta-golden-age",
        "title": "Culmination of the Gupta Golden Age in India",
        "year": 500,
        "dateDisplay": "c. 450–500 AD",
        "lat": 25.4358,
        "lng": 81.8463,
        "locationName": "Pataliputra, Gupta Empire, India",
        "category": "science",
        "significance": 9,
        "summary": "The Gupta Empire fostered unprecedented advancements in mathematics, astronomy, classical Sanskrit literature, and Hindu art, highlighted by Aryabhata's breakthroughs.",
        "deepDive": {
            "context": "Under enlightened imperial patronage, northern India experienced a vibrant golden age characterized by economic prosperity, religious tolerance, and brilliant intellectual achievements.",
            "whatHappened": "Mathematician and astronomer Aryabhata calculated pi, formulated the concept of zero, and explained solar and lunar eclipses, while Kalidasa penned immortal Sanskrit dramas and cave temples at Ajanta were carved.",
            "legacy": "Gupta scientific and mathematical innovations—especially the decimal place-value system—diffused across the Islamic world and Europe, revolutionizing global science."
        },
        "wikiTitle": "Gupta_Empire",
        "wikiUrl": "https://en.wikipedia.org/wiki/Gupta_Empire"
    },

    # --- CENTURY 6 (501–600 AD) ---
    {
        "id": "evt-0527-justinian-accession",
        "title": "Accession of Emperor Justinian I and Empress Theodora",
        "year": 527,
        "dateDisplay": "527 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople, Byzantine Empire",
        "category": "politics",
        "significance": 10,
        "summary": "Justinian I ascended the Byzantine throne alongside his brilliant wife Theodora, embarking on an ambitious campaign to reconquer the Western Roman Empire and codify Roman law.",
        "deepDive": {
            "context": "The Eastern Roman Empire stood at a crossroads between preserving its classical Roman heritage and developing a distinct medieval Byzantine identity.",
            "whatHappened": "Justinian instituted sweeping administrative reforms, commissioned Tribonian to compile the Corpus Juris Civilis (Roman law), and relied on brilliant generals like Belisarius to reconquer North Africa, Italy, and parts of Spain.",
            "legacy": "Justinian's Corpus Juris Civilis became the foundational legal bedrock for most of modern continental Europe, while his architectural masterpieces redefined sacred art."
        },
        "wikiTitle": "Justinian_I",
        "wikiUrl": "https://en.wikipedia.org/wiki/Justinian_I"
    },
    {
        "id": "evt-0532-nika-riots",
        "title": "Nika Riots and Construction of Hagia Sophia",
        "year": 532,
        "dateDisplay": "532 AD",
        "lat": 41.0086,
        "lng": 28.9802,
        "locationName": "Constantinople, Byzantine Empire",
        "category": "conflict",
        "significance": 9,
        "summary": "Brutal chariot faction riots nearly toppled Justinian until Empress Theodora's courage rallied the court, leading to the rebuilding of Hagia Sophia.",
        "deepDive": {
            "context": "Deep public resentment over heavy taxation and corruption united the Blues and Greens chariot factions into a violent insurrection chanting 'Nika' (Victory) in the Hippodrome.",
            "whatHappened": "As Justinian prepared to flee, Empress Theodora delivered an inspiring speech declaring that royal purple made a fine burial shroud. Belisarius led troops into the Hippodrome, slaughtering 30,000 rioters. Justinian then commissioned Isidore of Miletus and Anthemius of Tralles to build the magnificent Hagia Sophia.",
            "legacy": "Hagia Sophia stood as the world's largest cathedral for nearly a millennium, representing the pinnacle of Byzantine engineering and architectural majesty."
        },
        "wikiTitle": "Nika_riots",
        "wikiUrl": "https://en.wikipedia.org/wiki/Nika_riots"
    },
    {
        "id": "evt-0541-justinianic-plague",
        "title": "Outbreak of the Plague of Justinian",
        "year": 541,
        "dateDisplay": "541–542 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople / Mediterranean Basin",
        "category": "disaster",
        "significance": 10,
        "summary": "The first major recorded pandemic of bubonic plague struck Constantinople, killing hundreds of thousands and derailing Justinian's imperial reconquest.",
        "deepDive": {
            "context": "Flourishing maritime trade routes connecting Egypt and the Red Sea inadvertently carried infected rats and fleas harboring Yersinia pestis into the crowded imperial capital.",
            "whatHappened": "At its peak, the plague claimed up to 5,000 lives daily in Constantinople. Even Emperor Justinian contracted the disease and survived, though the demographic collapse devastated the economy, military recruitment, and tax revenues.",
            "legacy": "The pandemic permanently weakened the Byzantine Empire and Sassanid Persia just as the Arabian Peninsula was entering a period of monumental geopolitical transformation."
        },
        "wikiTitle": "Plague_of_Justinian",
        "wikiUrl": "https://en.wikipedia.org/wiki/Plague_of_Justinian"
    },
    {
        "id": "evt-0552-buddhism-japan",
        "title": "Official Introduction of Buddhism to Japan",
        "year": 552,
        "dateDisplay": "552 AD",
        "lat": 34.6937,
        "lng": 135.5022,
        "locationName": "Asuka / Yamato, Japan",
        "category": "culture",
        "significance": 9,
        "summary": "King Seong of Baekje sent Buddhist scriptures and a golden image of Shakyamuni Buddha to the Yamato court in Japan, sparking intense religious and political debate.",
        "deepDive": {
            "context": "Japan was governed by clan-based Shinto chieftains when continental Korean kingdoms sought military alliances by introducing advanced East Asian philosophy, technology, and religion.",
            "whatHappened": "The Soga clan embraced Buddhism as a sophisticated state ideology, while conservative clans like the Mononobe blamed native deity displeasure for subsequent plagues. The Soga victory paved the way for Asuka period cultural flowering.",
            "legacy": "Buddhism profoundly integrated with Shinto, shaping Japanese art, architecture, literacy, and statecraft for the next 1,500 years."
        },
        "wikiTitle": "Buddhism_in_Japan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Buddhism_in_Japan"
    },
    {
        "id": "evt-0570-birth-prophet-muhammad",
        "title": "Birth of the Prophet Muhammad in Mecca",
        "year": 570,
        "dateDisplay": "c. 570 AD",
        "lat": 21.3891,
        "lng": 39.8579,
        "locationName": "Mecca, Arabian Peninsula",
        "category": "culture",
        "significance": 10,
        "summary": "The birth of Muhammad in Mecca heralded the rise of Islam, an epochal monotheistic faith that would rapidly unite Arabia and reshape global history.",
        "deepDive": {
            "context": "The Arabian Peninsula was inhabited largely by nomadic pastoral tribes and merchant trading cities like Mecca, situated at the lucrative crossroads between Byzantine and Sassanid empires.",
            "whatHappened": "Born into the Banu Hashim clan of the Quraysh tribe, Muhammad grew up as an orphan merchant. In 610 AD, he began receiving divine revelations from the Angel Gabriel, establishing the Quranic foundation of Islam.",
            "legacy": "The religious and political movement ignited by Muhammad united the fractured tribes of Arabia and launched one of the most explosive imperial expansions in human history."
        },
        "wikiTitle": "Muhammad",
        "wikiUrl": "https://en.wikipedia.org/wiki/Muhammad"
    },
    {
        "id": "evt-0589-sui-dynasty-unification",
        "title": "Sui Dynasty Reunifies China",
        "year": 589,
        "dateDisplay": "589 AD",
        "lat": 34.3416,
        "lng": 108.9398,
        "locationName": "Chang'an (Xi'an), China",
        "category": "politics",
        "significance": 10,
        "summary": "Emperor Wen of Sui conquered the Southern Chen Dynasty, ending nearly three centuries of division and reunifying all of China under a single imperial house.",
        "deepDive": {
            "context": "Following the fall of the Han Dynasty, China had endured nearly 300 years of bloody fragmentation, northern nomadic incursions, and southern dynastic instability.",
            "whatHappened": "General Yang Jian—posthumously Emperor Wen—mobilized northern military strength to defeat the southern Chen Dynasty. He instituted sweeping institutional reforms, standardized coinage, founded the Grand Canal project, and revitalized Confucian examinations.",
            "legacy": "The Sui reunification established the centralized administrative framework and territorial integrity that enabled the glorious cultural golden age of the subsequent Tang Dynasty."
        },
        "wikiTitle": "Sui_dynasty",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sui_dynasty"
    },
    {
        "id": "evt-0600-srivijaya-empire",
        "title": "Rise of the Srivijaya Maritime Empire",
        "year": 600,
        "dateDisplay": "c. 600–650 AD",
        "lat": -2.9761,
        "lng": 104.7754,
        "locationName": "Palembang, Sumatra, Indonesia",
        "category": "exploration",
        "significance": 8,
        "summary": "The thalassocratic empire of Srivijaya emerged in Sumatra, controlling the vital maritime choke point of the Strait of Malacca for international trade.",
        "deepDive": {
            "context": "Maritime commerce between Tang China, maritime India, and the Middle East surged, making control of Southeast Asian sea lanes the most lucrative geopolitical asset in the region.",
            "whatHappened": "Centered in Palembang, Srivijaya capitalized on naval power and diplomatic alliances to dominate trade through the Strait of Malacca, transforming into a magnificent center of Mahayana Buddhist scholarship visited by pilgrims like Yijing.",
            "legacy": "Srivijaya anchored maritime Southeast Asian commerce and culture for half a millennium, spreading Sanskrit literacy and Buddhist art across the archipelago."
        },
        "wikiTitle": "Srivijaya",
        "wikiUrl": "https://en.wikipedia.org/wiki/Srivijaya"
    },

    # --- CENTURY 7 (601–700 AD) ---
    {
        "id": "evt-0622-the-hijra",
        "title": "The Hijra and Founding of the First Islamic State",
        "year": 622,
        "dateDisplay": "622 AD",
        "lat": 24.5247,
        "lng": 39.5692,
        "locationName": "Medina (Yathrib), Arabia",
        "category": "politics",
        "significance": 10,
        "summary": "Prophet Muhammad and his followers migrated from Mecca to Medina (the Hijra), marking Year 1 of the Islamic lunar calendar and establishing the first Muslim community-state.",
        "deepDive": {
            "context": "Increasing persecution by the pagan oligarchy in Mecca forced Prophet Muhammad and early Muslims to seek refuge among welcoming tribes in the oasis city of Yathrib.",
            "whatHappened": "The migration, known as the Hijra, established the Constitution of Medina, which united warring tribal clans under a singular religious and civic framework. This provided the military and political base for Islam's expansion.",
            "legacy": "The Hijra remains the foundational epoch of the Islamic calendar, initiating a civilization that would soon span from Spain to the borders of China."
        },
        "wikiTitle": "Hijra_(Islam)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Hijra_(Islam)"
    },
    {
        "id": "evt-0632-early-caliphate-expansion",
        "title": "Rise of the Rashidun Caliphate and Islamic Expansion",
        "year": 632,
        "dateDisplay": "632–661 AD",
        "lat": 33.5138,
        "lng": 36.2765,
        "locationName": "Damascus / Near East",
        "category": "conflict",
        "significance": 10,
        "summary": "Under the Rashidun Caliphs, Muslim armies swept across the Near East, defeating both the Byzantine and Sassanid empires in stunning lightning campaigns.",
        "deepDive": {
            "context": "Both the Byzantine and Sassanid empires were exhausted from decades of mutual warfare and plague, leaving the Near East vulnerable to the disciplined, mobile armies of the newly unified Caliphate.",
            "whatHappened": "Guided by brilliant generals like Khalid ibn al-Walid, Muslim forces triumphed at Yarmouk and Qadisiyyah, entirely conquering the Sassanid Persian Empire and stripping Syria, Palestine, and Egypt from Byzantium.",
            "legacy": "This unprecedented geopolitical shockwave permanently transformed the religious, linguistic, and political landscape of the Middle East and North Africa."
        },
        "wikiTitle": "Rashidun_Caliphate",
        "wikiUrl": "https://en.wikipedia.org/wiki/Rashidun_Caliphate"
    },
    {
        "id": "evt-0645-taika-reforms",
        "title": "Taika Reforms and Centralization of the Japanese State",
        "year": 645,
        "dateDisplay": "645 AD",
        "lat": 34.6851,
        "lng": 135.8048,
        "locationName": "Asuka Palace, Yamato, Japan",
        "category": "politics",
        "significance": 8,
        "summary": "Prince Naka no Ōe and Nakatomi no Kamatari overthrew the Soga clan and launched the Taika Reforms, centralizing Japan around the divine authority of the Emperor.",
        "deepDive": {
            "context": "Impressed by the brilliant administrative centralization and cultural sophistication of Tang Dynasty China, progressive Japanese aristocrats sought to modernize Yamato governance.",
            "whatHappened": "Through a coup d'état eliminating the dominant Soga clan, reformers introduced land nationalization, unified tax codes, and Chinese-style bureaucratic court ranks, laying the structural basis for the imperial state.",
            "legacy": "The reforms accelerated Japan's transition toward a centralized imperial legal and administrative system, culminating in the establishment of Nara and Kyoto."
        },
        "wikiTitle": "Taika_Reforms",
        "wikiUrl": "https://en.wikipedia.org/wiki/Taika_Reforms"
    },
    {
        "id": "evt-0661-umayyad-caliphate",
        "title": "Establishment of the Umayyad Caliphate",
        "year": 661,
        "dateDisplay": "661 AD",
        "lat": 33.5138,
        "lng": 36.2765,
        "locationName": "Damascus, Syria",
        "category": "politics",
        "significance": 9,
        "summary": "Following the First Fitna, Mu'awiyah I seized power and established the Umayyad Caliphate, shifting the Islamic capital to Damascus and instituting hereditary dynastic rule.",
        "deepDive": {
            "context": "The assassination of Caliph Uthman and the subsequent civil war (First Fitna) between Ali ibn Abi Talib and Mu'awiyah fractured the early Islamic community into Sunni and Shia branches.",
            "whatHappened": "Mu'awiyah emerged victorious, founding the Umayyad dynasty centered in Damascus. He professionalized the imperial administration, expanded naval power in the Mediterranean, and resumed major territorial conquests.",
            "legacy": "The Umayyads forged the largest contiguous empire the world had seen up to that time, spanning from the Atlantic coast of North Africa to the Indus Valley."
        },
        "wikiTitle": "Umayyad_Caliphate",
        "wikiUrl": "https://en.wikipedia.org/wiki/Umayyad_Caliphate"
    },
    {
        "id": "evt-0674-arab-sieges-constantinople",
        "title": "First Arab Siege of Constantinople and Greek Fire",
        "year": 674,
        "dateDisplay": "674–678 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople, Byzantine Empire",
        "category": "conflict",
        "significance": 9,
        "summary": "The Byzantine Empire successfully repelled the Umayyad navy's first massive siege of Constantinople, aided by the secret naval weapon known as Greek Fire.",
        "deepDive": {
            "context": "Intent on completing the conquest of Christendom, Caliph Mu'awiyah launched a colossal combined land and sea expedition to capture the impregnable Byzantine capital.",
            "whatHappened": "For four years, Umayyad fleets besieged the city walls. However, Byzantine engineers deployed 'Greek Fire'—a combustible liquid chemical weapon that burned on water—which incinerated the Muslim fleet and broke the siege.",
            "legacy": "The victory saved the Byzantine Empire from premature destruction, ensuring that Constantinople remained a vital bastion preserving Greco-Roman culture in Eastern Europe."
        },
        "wikiTitle": "First_Arab_Siege_of_Constantinople",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Arab_Siege_of_Constantinople"
    },
    {
        "id": "evt-0690-empress-wu-zetian",
        "title": "Wu Zetian Ascends as Sole Female Emperor of China",
        "year": 690,
        "dateDisplay": "690 AD",
        "lat": 34.3416,
        "lng": 108.9398,
        "locationName": "Luoyang, Zhou Dynasty, China",
        "category": "politics",
        "significance": 9,
        "summary": "Wu Zetian broke historical precedent by officially proclaiming herself Emperor of China (Zhou Dynasty), reigning as the sole female sovereign in Chinese history.",
        "deepDive": {
            "context": "Beginning as a concubine of Emperor Taizong, Wu Zetian cunningly outmaneuvered court rivals, eliminated aristocratic factions, and held effective power behind the scenes before seizing the throne directly.",
            "whatHappened": "Ruling with ruthless political acumen, she expanded the imperial civil service examinations to meritocratic candidates outside the old aristocracy, aggressively promoted Buddhism, and secured China's western borders against nomadic incursions.",
            "legacy": "Wu Zetian's extraordinary reign demonstrated that women could successfully wield absolute imperial sovereignty in East Asia, though her dynasty was eventually restored as the Tang."
        },
        "wikiTitle": "Wu_Zetian",
        "wikiUrl": "https://en.wikipedia.org/wiki/Wu_Zetian"
    },
    {
        "id": "evt-0698-fall-of-carthage",
        "title": "Fall of Carthage to the Umayyad Caliphate",
        "year": 698,
        "dateDisplay": "698 AD",
        "lat": 36.8528,
        "lng": 10.3236,
        "locationName": "Carthage, North Africa",
        "category": "conflict",
        "significance": 8,
        "summary": "Umayyad forces under Hassan ibn al-Nu'man captured and permanently destroyed the ancient metropolis of Carthage, completing the Arab conquest of Byzantine North Africa.",
        "deepDive": {
            "context": "North Africa had been a cornerstone of Roman, Vandal, and Byzantine civilization for over a millennium before facing the westward surge of the Umayyad Caliphate.",
            "whatHappened": "Following fierce resistance from both Byzantine garrisons and indigenous Berber coalitions led by Queen Dihya (Kahina), Umayyad forces successfully took Carthage, ending Byzantine presence in the Maghreb.",
            "legacy": "The conquest permanently integrated North Africa into the Islamic world, paving the way for the subsequent Moorish invasion of the Iberian Peninsula."
        },
        "wikiTitle": "Muslim_conquest_of_the_Maghreb",
        "wikiUrl": "https://en.wikipedia.org/wiki/Muslim_conquest_of_the_Maghreb"
    },
    {
        "id": "evt-0700-classic-maya-copan",
        "title": "Peak of Maya Scientific and Artistic Achievement at Copán",
        "year": 700,
        "dateDisplay": "c. 700 AD",
        "lat": 14.8406,
        "lng": -89.1417,
        "locationName": "Copán, Honduras",
        "category": "culture",
        "significance": 8,
        "summary": "The Classic Maya city of Copán reached its artistic and intellectual zenith, producing exquisite hieroglyphic stairways and precise astronomical calendar calculations.",
        "deepDive": {
            "context": "In the fertile river valleys of modern Honduras, the Maya city-state of Copán flourished as a major center of astronomy, hieroglyphic writing, and sculpture under kings like Uaxaclajuun Ub'aah K'awiil.",
            "whatHappened": "Architects and scribes constructed the monumental Hieroglyphic Stairway—the longest known Maya inscription—recording dynastic history, while astronomers tracked Venus cycles with pinpoint accuracy.",
            "legacy": "Copán left behind some of the most sophisticated sculptural art and mathematical inscriptions in the pre-Columbian Americas."
        },
        "wikiTitle": "Copán",
        "wikiUrl": "https://en.wikipedia.org/wiki/Copán"
    },

    # --- CENTURY 8 (701–800 AD) ---
    {
        "id": "evt-0711-conquest-of-spania",
        "title": "Umbrella Invasion of Hispania and Battle of Guadalete",
        "year": 711,
        "dateDisplay": "711 AD",
        "lat": 36.1408,
        "lng": -5.3536,
        "locationName": "Guadalete River / Al-Andalus, Spain",
        "category": "conflict",
        "significance": 10,
        "summary": "Berber general Tariq ibn Ziyad led an invading Islamic army across the strait into Hispania, defeating Visigothic King Roderic and initiating Islamic rule in Al-Andalus.",
        "deepDive": {
            "context": "The Visigothic Kingdom in Hispania was plagued by fierce civil wars among rival royal factions, creating a golden opportunity for cross-strait intervention by the Umayyad governor Musa ibn Nusayr.",
            "whatHappened": "Tariq ibn Ziyad landed his army at Gibraltar (Jabal Tariq) in 711. At the decisive Battle of Guadalete, King Roderic was defeated and killed. Within a few short years, almost the entire Iberian Peninsula fell under Umayyad control.",
            "legacy": "This campaign established Al-Andalus, a brilliant multi-religious civilization that became a glittering medieval center of science, philosophy, and art in Western Europe."
        },
        "wikiTitle": "Umayyad_conquest_of_Hispania",
        "wikiUrl": "https://en.wikipedia.org/wiki/Umayyad_conquest_of_Hispania"
    },
    {
        "id": "evt-0718-tours-or-constantinople-718",
        "title": "Second Arab Siege of Constantinople Fails",
        "year": 718,
        "dateDisplay": "718 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople, Byzantine Empire",
        "category": "conflict",
        "significance": 10,
        "summary": "Emperor Leo III and Bulgarian allies decisively repelled the massive Umayyad land and sea siege of Constantinople, halting Islamic expansion into Eastern Europe.",
        "deepDive": {
            "context": "Emperor Maslama ibn Abd al-Malik led a colossal Umayyad army of 120,000 troops and an immense fleet to achieve what previous sieges failed to do: conquer the Byzantine imperial capital once and for all.",
            "whatHappened": "Byzantine defenders utilized Greek Fire, heavy stone walls, and harsh winter conditions to decimate the besieging army. Simultaneously, Bulgarian allied cavalry attacked the Umayyad rear guard, routing the invaders.",
            "legacy": "Historians frequently rank the failure of this siege alongside the Battle of Tours as one of the most decisive turning points in European history, checking Islamic expansion into southeastern Europe."
        },
        "wikiTitle": "Second_Arab_Siege_of_Constantinople",
        "wikiUrl": "https://en.wikipedia.org/wiki/Second_Arab_Siege_of_Constantinople"
    },
    {
        "id": "evt-0732-battle-of-tours",
        "title": "Charles Martel Triumphs at the Battle of Tours",
        "year": 732,
        "dateDisplay": "732 AD",
        "lat": 47.3941,
        "lng": 0.6848,
        "locationName": "Tours / Poitiers, Francia",
        "category": "conflict",
        "significance": 10,
        "summary": "Frankish leader Charles Martel ('The Hammer') defeated an Umayyad raiding party near Poitiers, halting Islamic incursions into Western Europe.",
        "deepDive": {
            "context": "Umayyad governor Abdul Rahman al-Ghafiqi led an expedition northward from Al-Andalus into Aquitaine to plunder the wealthy shrine of Saint Martin at Tours.",
            "whatHappened": "Frankish infantry formed an impenetrable defensive wall that withstood repeated Umayyad cavalry charges. When Abdul Rahman was killed in the fray, the Muslim forces withdrew overnight, leaving Charles the victor.",
            "legacy": "Though later romanticized as saving Christian Europe, the battle cemented Charles Martel's political dominance and paved the way for the rise of the Carolingian Empire under his grandson Charlemagne."
        },
        "wikiTitle": "Battle_of_Tours",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Tours"
    },
    {
        "id": "evt-0751-battle-of-talas",
        "title": "Battle of Talas and Transmission of Papermaking",
        "year": 751,
        "dateDisplay": "751 AD",
        "lat": 42.5272,
        "lng": 72.2347,
        "locationName": "Talas River, Central Asia",
        "category": "science",
        "significance": 9,
        "summary": "Abbasid forces defeated a Tang Dynasty expeditionary army near the Talas River, capturing Chinese papermakers and introducing papermaking technology to the Islamic world.",
        "deepDive": {
            "context": "As both the expanding Abbasid Caliphate and the expanding Tang Dynasty projected imperial power into Central Asia's lucrative Silk Road oases, a military collision became inevitable.",
            "whatHappened": "Near the Talas River, Abbasid and allied forces clashed with General Gao Xianzhi's Tang army. Although the tactical outcome was inconclusive, Karluk mercenaries defected from Chinese ranks, handing victory to the Abbasids.",
            "legacy": "Captured Chinese prisoners revealed the closely guarded secret of papermaking to Islamic artisans in Samarkand, sparking a literary and scientific revolution across the Middle East and eventually medieval Europe."
        },
        "wikiTitle": "Battle_of_Talas",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Talas"
    },
    {
        "id": "evt-0762-founding-baghdad",
        "title": "Caliph Al-Mansur Founds Baghdad (The Round City)",
        "year": 762,
        "dateDisplay": "762 AD",
        "lat": 33.3152,
        "lng": 44.3661,
        "locationName": "Baghdad, Abbasid Caliphate",
        "category": "politics",
        "significance": 10,
        "summary": "Abbasid Caliph Al-Mansur established the magnificent circular imperial capital of Baghdad, initiating the Islamic Golden Age of science, philosophy, and arts.",
        "deepDive": {
            "context": "Following the overthrow of the Umayyads, the new Abbasid dynasty needed a fresh imperial capital removed from Umayyad loyalist strongholds in Syria.",
            "whatHappened": "Strategically positioned on the Tigris River along ancient trade routes, Al-Mansur designed the 'Round City' with concentric defensive walls, four grand gates, and a central palace and mosque complex.",
            "legacy": "Baghdad rapidly grew into the world's most vibrant metropolis, housing the legendary House of Wisdom where scholars translated, preserved, and advanced global science and philosophy."
        },
        "wikiTitle": "Baghdad",
        "wikiUrl": "https://en.wikipedia.org/wiki/Baghdad"
    },
    {
        "id": "evt-0794-heian-kyo-capital",
        "title": "Establishment of Heian-kyō (Kyoto) as Japan's Capital",
        "year": 794,
        "dateDisplay": "794 AD",
        "lat": 35.0116,
        "lng": 135.7681,
        "locationName": "Heian-kyō (Kyoto), Japan",
        "category": "politics",
        "significance": 8,
        "summary": "Emperor Kammu relocated the Japanese imperial capital to Heian-kyō (modern Kyoto), inaugurating Japan's refined classical Heian cultural period.",
        "deepDive": {
            "context": "To escape the overwhelming political interference and Buddhist monastic domination in Nara, Emperor Kammu sought a pristine new location for the imperial seat.",
            "whatHappened": "Modelled geometrically after the Tang capital of Chang'an, Heian-kyō was laid out in a grand grid pattern with palaces, temples, and aristocratic residences nestled in the Yamashiro basin.",
            "legacy": "This marked the beginning of the Heian period, renowned for exquisite court literature, poetry, aesthetic refinement, and the emergence of distinctive Japanese culture."
        },
        "wikiTitle": "Heian-kyō",
        "wikiUrl": "https://en.wikipedia.org/wiki/Heian-kyō"
    },
    {
        "id": "evt-0800-charlemagne-emperor",
        "title": "Charlemagne Crowned Holy Roman Emperor",
        "year": 800,
        "dateDisplay": "Christmas Day, 800 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Old St. Peter's Basilica, Rome",
        "category": "culture",
        "significance": 10,
        "summary": "Pope Leo III crowned Charlemagne, King of the Franks, as Imperator Romanorum on Christmas Day, reviving the imperial title in Western Europe and launching the Carolingian Renaissance.",
        "deepDive": {
            "context": "Having conquered vast territories spanning modern France, Germany, and Italy, Frankish King Charlemagne emerged as the supreme secular protector of Western Christendom.",
            "whatHappened": "During Christmas Mass in Rome, Pope Leo III unexpectedly placed an imperial crown upon Charlemagne's head and acclaimed him emperor. Though Charlemagne was initially displeased by papal maneuvering, the coronation forged a permanent alliance between the papacy and Frankish monarchy.",
            "legacy": "The event established the concept of the Holy Roman Empire, laying the political and cultural foundations for medieval European civilization and the Carolingian Renaissance."
        },
        "wikiTitle": "Charlemagne",
        "wikiUrl": "https://en.wikipedia.org/wiki/Charlemagne"
    }
]

output_path = "/home/antigravity/chronocodex/public/data/enriched_antiquity.json"
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(events, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {len(events)} events to {output_path}")
