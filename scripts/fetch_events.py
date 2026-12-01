#!/usr/bin/env python3
"""
ChronoCodex Event Dataset Builder (Wave 1)
Generates /home/antigravity/chronocodex/public/data/events_base.json

Two-pronged strategy:
  Part A: ~153 curated iconic world history milestones (1 AD - 2025 AD)
          across all 21 centuries, all 6 categories, and all populated continents.
  Part B: Live Wikidata SPARQL harvest across 6 time buckets and 6 event categories
          with coordinate, date, English label/description, and enwiki sitelink validation.

Outputs 750 - 1,200 deduplicated, validated events conforming strictly to SCHEMA.md.
"""

import json
import math
import os
import re
import socket
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

OUTPUT_PATH = "/home/antigravity/chronocodex/public/data/events_base.json"
SPARQL_ENDPOINT = "https://query.wikidata.org/sparql"
USER_AGENT = "ChronoCodexHistoryApp/1.0 (educational project)"

ALLOWED_CATEGORIES = {
    "conflict",
    "politics",
    "science",
    "culture",
    "exploration",
    "disaster",
}

TARGET_MIN = 750
TARGET_MAX = 1200
TARGET_IDEAL = 1050

# Force IPv4 resolution so environments without IPv6 routing don't hit Errno 101
_orig_getaddrinfo = socket.getaddrinfo


def _ipv4_getaddrinfo(*args, **kwargs):
    res = _orig_getaddrinfo(*args, **kwargs)
    ipv4 = [r for r in res if r[0] == socket.AF_INET]
    return ipv4 if ipv4 else res


socket.getaddrinfo = _ipv4_getaddrinfo


def make_event(
    eid,
    title,
    year,
    lat,
    lng,
    location_name,
    category,
    significance,
    summary,
    context,
    what_happened,
    legacy,
    wiki_title,
):
    return {
        "id": eid,
        "title": title,
        "year": int(year),
        "dateDisplay": f"{int(year)} AD",
        "lat": round(float(lat), 4),
        "lng": round(float(lng), 4),
        "locationName": location_name,
        "category": category,
        "significance": int(significance),
        "summary": summary.strip(),
        "deepDive": {
            "context": context.strip(),
            "whatHappened": what_happened.strip(),
            "legacy": legacy.strip(),
        },
        "wikiTitle": wiki_title,
        "wikiUrl": f"https://en.wikipedia.org/wiki/{wiki_title}",
    }


def get_curated_milestones():
    """Part A: ~153 essential world history turning points from 1 AD to 2025 AD."""
    raw = [
        # --- 1st Century (1 - 100 AD) ---
        ("evt-0009-teutoburg-forest", "Battle of the Teutoburg Forest", 9, 52.4075, 8.1258, "Kalkriese, Germania", "conflict", 10,
         "A coalition of Germanic tribes led by Arminius ambushed and annihilated three Roman legions, halting Roman expansion east of the Rhine.",
         "Following Augustus's campaigns across the Rhine, Rome sought to organize Germania as a formal province under Publius Quinctilius Varus. Arminius, a Cheruscan nobleman raised in Rome as an auxiliary commander, secretly forged an anti-Roman alliance.",
         "Over three days of relentless rain and forest ambushes near Kalkriese, Germanic warriors trapped the stretched Roman column between bog and hill. Three entire legions—XVII, XVIII, and XIX—were destroyed, and Varus took his own life.",
         "Rome permanently abandoned plans to conquer Germania beyond the Rhine, fixing the imperial frontier for four centuries. The battle reshaped European linguistic and cultural boundaries between Romance and Germanic worlds.",
         "Battle_of_the_Teutoburg_Forest"),
        ("evt-0033-crucifixion-jesus", "Crucifixion of Jesus", 33, 31.7784, 35.2297, "Jerusalem", "culture", 10,
         "Jesus of Nazareth was executed by Roman authorities in Jerusalem, becoming the foundational event of Christianity.",
         "In first-century Judea, Roman prefect Pontius Pilate governed a restless province marked by messianic expectations and tensions around the Second Temple. Jesus's teachings and growing following alarmed both local temple elites and Roman officials.",
         "Arrested after the Passover meal, Jesus was tried before the Sanhedrin and handed over to Pilate, who ordered his crucifixion at Golgotha outside Jerusalem. His followers subsequently proclaimed his resurrection.",
         "From this small Jewish movement emerged Christianity, which spread across the Mediterranean world and beyond. Within four centuries it became the official religion of the Roman Empire and a defining force in global history.",
         "Crucifixion_of_Jesus"),
        ("evt-0043-roman-britain", "Roman Conquest of Britain", 43, 51.2939, 1.3319, "Richborough, Britain", "conflict", 9,
         "Emperor Claudius launched a full-scale invasion of Britain, incorporating most of the island into the Roman Empire.",
         "Julius Caesar had raided Britain in 55–54 BC, but the island remained independent for nearly a century. Seeking military prestige to secure his new reign, Emperor Claudius seized on appeals from exiled British rulers.",
         "Four legions commanded by Aulus Plautius landed in Kent and defeated Catuvellauni forces along the Medway and Thames. Claudius personally arrived with war elephants to accept the surrender of Colchester.",
         "Roman rule endured in Britain for nearly 370 years, founding cities such as Londinium and introducing stone roads, law, and Latin literacy. Its eventual withdrawal opened the way for Anglo-Saxon kingdoms.",
         "Roman_conquest_of_Britain"),
        ("evt-0060-boudica-uprising", "Boudica's Uprising", 60, 51.8892, 0.9042, "Camulodunum (Colchester), Britain", "conflict", 9,
         "Queen Boudica of the Iceni led a fierce rebellion of British tribes that burned Camulodunum, Londinium, and Verulamium before Rome crushed the revolt.",
         "After the death of client king Prasutagus, Roman officials seized Iceni lands and brutally mistreated his widow Boudica and her daughters. Resentment over heavy taxation and land confiscation united neighboring tribes.",
         "While Governor Gaius Suetonius Paulinus was campaigning in Wales, Boudica's army sacked the Roman colony at Colchester and razed London. Suetonius eventually defeated the larger rebel host at the Battle of Watling Street.",
         "Boudica's revolt forced Rome to moderate provincial governance in Britain to prevent further uprisings. Centuries later she became an enduring national symbol of resistance.",
         "Boudica"),
        ("evt-0070-siege-jerusalem", "Siege of Jerusalem", 70, 31.7780, 35.2354, "Jerusalem", "conflict", 10,
         "Roman legions under Titus besieged and captured Jerusalem, destroying the Second Temple and crushing the First Jewish-Roman War.",
         "Rising taxation, religious friction, and nationalist fervor ignited the Great Jewish Revolt against Rome in 66 AD. After initial defeats, Emperor Vespasian entrusted the campaign to his son Titus.",
         "Despite fierce factional defense inside the city walls, Titus's four legions breached Jerusalem's defenses after a five-month siege. In the ensuing assault, the Second Temple was burned and the city largely razed.",
         "The destruction of the Temple transformed Judaism from a sacrificial, temple-centered faith into rabbinic Judaism. It also accelerated the Jewish diaspora across the Mediterranean and Near East.",
         "Siege_of_Jerusalem_(70_CE)"),
        ("evt-0079-vesuvius-pompeii", "Eruption of Mount Vesuvius", 79, 40.7509, 14.4869, "Pompeii, Italy", "disaster", 10,
         "A catastrophic Plinian eruption of Mount Vesuvius buried Pompeii, Herculaneum, and neighboring Roman towns beneath volcanic ash and pyroclastic surges.",
         "Mount Vesuvius had lain dormant for centuries, allowing fertile volcanic slopes around the Bay of Naples to support prosperous Roman resorts and ports. Minor earthquakes in 62 AD and weeks before the disaster went largely unheeded.",
         "The volcano blasted a towering column of ash and pumice miles into the sky, observed by Pliny the Younger from across the bay. Pyroclastic flows swept down the slopes overnight, suffocating thousands and entombing whole neighborhoods.",
         "Rediscovered in the 18th century, Pompeii and Herculaneum preserved an unmatched snapshot of daily Roman life, art, and architecture. Pliny's letters also founded modern volcanology.",
         "Eruption_of_Mount_Vesuvius_in_79_AD"),
        ("evt-0080-colosseum", "Inauguration of the Colosseum", 80, 41.8902, 12.4922, "Rome, Italy", "culture", 9,
         "Emperor Titus opened Rome's Flavian Amphitheatre with a hundred days of inaugural games, creating the greatest arena of the ancient world.",
         "Built atop the drained lake of Nero's private Golden House, the Flavian Amphitheatre was commissioned by Vespasian to return imperial space to the Roman public. It showcased Roman mastery of concrete and arched engineering.",
         "Holding over 50,000 spectators beneath a retractable awning, the Colosseum staged gladiatorial combats, wild beast hunts, and mock sea battles during its 80 AD opening festival. Complex underground hypogea later hid trapdoors and lifts.",
         "The Colosseum stood as the architectural emblem of imperial Rome's grandeur and brutal entertainment culture. Its surviving travertine facade remains one of the world's most iconic monuments.",
         "Colosseum"),

        # --- 2nd Century (101 - 200 AD) ---
        ("evt-0105-cai-lun-paper", "Cai Lun's Papermaking Innovation", 105, 34.6197, 112.4540, "Luoyang, Han China", "science", 10,
         "Han court official Cai Lun standardized and perfected the manufacture of true paper from mulberry bark, hemp, rags, and fishnets.",
         "Before the Eastern Han era, Chinese scribes wrote primarily on heavy bamboo slips or expensive silk scrolls. Earlier coarse hemp sheets existed, but lacked smooth durability for widespread writing.",
         "In 105 AD, Cai Lun presented Emperor He of Han with a refined pulp-making process using beaten plant fibers suspended in water and drained on fine screens. The resulting sheets were light, cheap, and crisp.",
         "Paper spread gradually along the Silk Road to Samarkand, Baghdad, and eventually medieval Europe. Alongside printing, it became the physical foundation of global literacy, science, and bureaucracy.",
         "Cai_Lun"),
        ("evt-0117-trajan-peak-rome", "Peak Extent of the Roman Empire", 117, 33.0936, 44.5806, "Ctesiphon, Mesopotamia", "politics", 9,
         "Under Emperor Trajan's campaigns in Dacia and Parthia, the Roman Empire reached its greatest territorial extent across Europe, North Africa, and Mesopotamia.",
         "Following the Dacian Wars, Trajan turned east to resolve decades of rivalry with the Parthian Empire over Armenia. His armies marched down the Tigris toward the Persian Gulf.",
         "By 116–117 AD Rome briefly annexed Armenia, Assyria, and Mesopotamia after capturing the Parthian capital Ctesiphon. Soon after, revolts and Trajan's death prompted his successor Hadrian to consolidate defensible borders.",
         "At roughly five million square kilometers, the Trajanic zenith marked the high-water mark of Roman territorial power. Subsequent emperors focused on fortification and internal administration.",
         "Trajan"),
        ("evt-0122-hadrians-wall", "Construction of Hadrian's Wall", 122, 55.0242, -2.2931, "Northern Britain", "politics", 9,
         "Emperor Hadrian ordered a 73-mile stone and turf frontier barrier across northern Britain to demarcate and defend the empire's northwestern edge.",
         "Moving away from Trajan's policy of relentless expansion, Hadrian sought to stabilize imperial borders from the Danube to Britain. Northern tribes posed persistent raiding threats along the Tyne-Solway gap.",
         "Roman legionaries spent six years building a continuous wall studded with milecastles, turrets, and garrison forts from Wallsend to Bowness-on-Solway. It controlled trade, customs, and troop movement.",
         "Hadrian's Wall became the most heavily fortified frontier of the Roman Empire and defined the cultural borderlands of northern Britain for nearly three centuries.",
         "Hadrian's_Wall"),
        ("evt-0132-zhang-heng-seismoscope", "Zhang Heng's Seismoscope", 132, 34.6197, 112.4540, "Luoyang, Han China", "science", 9,
         "Chinese polymath Zhang Heng unveiled the Houfeng Didong Yi, the world's first known instrument capable of detecting distant earthquakes.",
         "Frequent seismic disasters across Han China caused devastating famines and political unrest, yet court officials often learned of distant quakes weeks too late. As Chief Astronomer, Zhang Heng studied mechanics and celestial motion.",
         "In 132 AD, Zhang built a bronze urn adorned with eight dragons holding bronze balls above eight open-mouthed toads. An internal pendulum triggered the dragon facing the direction of a distant tremor, dropping its ball with a clang.",
         "When a ball dropped in Luoyang despite no tremor being felt locally, couriers arrived days later confirming a quake in Longxi. The device pioneered the science of seismology over a millennium before European instruments.",
         "Zhang_Heng"),
        ("evt-0165-antonine-plague", "Antonine Plague", 165, 41.9028, 12.4964, "Rome & Near East", "disaster", 9,
         "A devastating pandemic—likely smallpox—struck the Roman Empire via returning legions from Mesopotamia, killing millions and weakening imperial defenses.",
         "After Roman forces campaigned against Parthia and sacked Seleucia in 165 AD, soldiers contracted a virulent eruptive fever. Imperial roads and maritime grain fleets carried the contagion rapidly westward.",
         "The physician Galen recorded black pustules, high fever, and severe mortality across Italy and the provinces. Outbreaks flared repeatedly over fifteen years, decimating legions and urban populations alike.",
         "Historians link the Antonine Plague to labor shortages, currency debasement, and frontier vulnerability along the Danube. It marked a turning point from the Pax Romana toward the third-century crisis.",
         "Antonine_Plague"),
        ("evt-0184-yellow-turban", "Yellow Turban Rebellion", 184, 34.6197, 112.4540, "North China Plain", "conflict", 9,
         "A massive peasant uprising inspired by Daoist healing sects erupted against the Eastern Han dynasty, fatally shattering central imperial authority.",
         "Decades of floods, famine, crushing taxation, and factional corruption between eunuchs and court scholars alienated millions of peasants. Zhang Jue, leader of the Way of Supreme Peace, promised a new era of cosmic harmony.",
         "Rebels wearing yellow headcloths rose simultaneously across eight provinces in 184 AD, attacking imperial offices. Though Han generals suppressed the main armies within a year, regional warlords retained private forces.",
         "To crush the rebels, the Han court empowered provincial governors with autonomous military command. Those warlords soon fought one another, plunging China into the Three Kingdoms era.",
         "Yellow_Turban_Rebellion"),

        # --- 3rd Century (201 - 300 AD) ---
        ("evt-0208-red-cliffs", "Battle of Red Cliffs", 208, 29.8697, 113.6203, "Chibi, Yangtze River, China", "conflict", 10,
         "Allied southern warlords Sun Quan and Liu Bei used fire ships to defeat Cao Cao's vast northern fleet, securing the division of China into Three Kingdoms.",
         "Having unified northern China after the collapse of Han authority, Chancellor Cao Cao marched south with an enormous army to crush the remaining Yangtze powers. Sun Quan and Liu Bei forged an uneasy defensive alliance.",
         "At Red Cliffs along the Yangtze, Cao Cao chained his river vessels together to steady seasick northern troops. Allied commander Zhou Yu exploited a southeast wind to send burning boats crashing into the fleet.",
         "Cao Cao's retreat ended his dream of immediate reunification and established the durable balance of Wei, Shu, and Wu. The battle became immortalized in Chinese literature and strategy.",
         "Battle_of_Red_Cliffs"),
        ("evt-0220-end-of-han", "Abdication of the Last Han Emperor", 220, 34.6197, 112.4540, "Luoyang, China", "politics", 9,
         "Emperor Xian ceded the throne to Cao Pi, formally ending the four-century Han dynasty and inaugurating China's Three Kingdoms period.",
         "For decades Emperor Xian had been a powerless figurehead controlled by Cao Cao. After Cao Cao's death in 220 AD, his son Cao Pi moved to formalize dynastic succession.",
         "Court officials pressured Xian into performing the traditional ritual of abdication to Cao Pi, who proclaimed the Cao Wei dynasty. Rival rulers Liu Bei and Sun Quan soon declared their own empires in Shu and Wu.",
         "The end of the Han ended China's first long-lived imperial unity, ushering in centuries of division, cultural cross-pollination, and the spread of Buddhism.",
         "End_of_the_Han_dynasty"),
        ("evt-0224-sasanian-empire", "Founding of the Sasanian Empire", 224, 31.3203, 49.6000, "Hormozdgan, Persia", "politics", 9,
         "Ardashir I defeated the last Parthian king at Hormozdgan, founding the Sasanian Empire as Rome's foremost imperial rival for four centuries.",
         "Decentralized Parthian rule had weakened under repeated Roman invasions and regional rebellions. Ardashir, a Persian ruler from Istakhr in Fars, rallied local nobles behind a vision of centralized Persian revival.",
         "At the plain of Hormozdgan in 224 AD, Ardashir slew King Artabanus IV in battle and soon entered Ctesiphon as Shahanshah. He elevated Zoroastrianism alongside a disciplined bureaucratic state.",
         "The Sasanian Empire reshaped Near Eastern art, architecture, and courtly statecraft while engaging Rome and Byzantium in epic wars until the Arab conquests of the seventh century.",
         "Sasanian_Empire"),
        ("evt-0260-battle-edessa", "Battle of Edessa", 260, 37.1500, 38.8000, "Edessa (Şanlıurfa), Upper Mesopotamia", "conflict", 9,
         "Sasanian Shah Shapur I defeated the Roman army and captured Emperor Valerian alive, an unprecedented humiliation for Rome.",
         "During the Crisis of the Third Century, Rome faced plague, civil war, and simultaneous invasions. Emperor Valerian marched east to relieve Mesopotamia from Sasanian offensives.",
         "Outmaneuvered outside Edessa amid disease and supply shortages, Valerian attempted negotiations with Shapur I and was seized along with his surviving troops. Shapur commemorated the triumph on rock reliefs at Naqsh-e Rostam.",
         "No Roman emperor had ever been captured in battle before, shattering Rome's aura of invincibility and triggering breakaway empires in Palmyra and Gaul.",
         "Battle_of_Edessa"),
        ("evt-0272-fall-palmyra", "Fall of the Palmyrene Empire", 272, 34.5506, 38.2681, "Palmyra, Syria", "conflict", 8,
         "Roman Emperor Aurelian defeated Queen Zenobia and captured the oasis metropolis of Palmyra, reunifying the Roman East.",
         "Amid third-century imperial chaos, Palmyra's Queen Zenobia expanded her caravan kingdom into Egypt and Anatolia, asserting independence from Rome. Emperor Aurelian launched a swift eastern campaign to restore unity.",
         "After defeating Palmyrene heavy cavalry near Antioch and Emesa, Aurelian besieged Palmyra across the Syrian desert. Zenobia fled toward the Euphrates but was captured, and a second revolt led to the city's sack.",
         "Aurelian earned the title Restorer of the World for bringing both Palmyra and the Gallic Empire back under Roman control, stabilizing the empire for Diocletian's reforms.",
         "Palmyrene_Empire"),

        # --- 4th Century (301 - 400 AD) ---
        ("evt-0312-milvian-bridge", "Battle of the Milvian Bridge", 312, 41.9356, 12.4669, "Rome, Italy", "conflict", 9,
         "Constantine I defeated rival Emperor Maxentius north of Rome, famously crediting a vision of the Christian Chi-Rho symbol for his victory.",
         "Following the collapse of Diocletian's Tetrarchy, civil war pitted Constantine in Gaul against Maxentius in Italy. Constantine boldly crossed the Alps to strike directly at Rome.",
         "Maxentius marched out across the Tiber via a pontoon bridge beside the stone Milvian Bridge. Constantine's troops bore the Christian monogram on their shields, routing Maxentius's forces into the river where Maxentius drowned.",
         "Victory gave Constantine mastery of the Western Empire and directly paved the way for imperial toleration of Christianity the following year.",
         "Battle_of_the_Milvian_Bridge"),
        ("evt-0313-edict-milan", "Edict of Milan", 313, 45.4642, 9.1900, "Mediolanum (Milan), Italy", "politics", 10,
         "Emperors Constantine and Licinius issued an agreement granting religious toleration throughout the Roman Empire and restoring confiscated Christian property.",
         "For centuries Christians faced sporadic and sometimes brutal imperial persecution, culminating in Diocletian's Great Persecution. After Constantine's victory at the Milvian Bridge, he met eastern ruler Licinius in Milan.",
         "Their joint letter to provincial governors proclaimed freedom of worship for Christians and all other faiths alike. Confiscated churches and communal lands were ordered returned promptly.",
         "The Edict of Milan permanently ended state-sponsored persecution of Christians in Rome and initiated Christianity's rapid integration into imperial institutions.",
         "Edict_of_Milan"),
        ("evt-0325-council-nicaea", "First Council of Nicaea", 325, 40.4286, 29.7211, "Nicaea (İznik), Anatolia", "culture", 10,
         "Constantine convened Christian bishops from across the empire to Nicaea, producing the Nicene Creed and establishing ecumenical church doctrine.",
         "Now sole Roman emperor, Constantine worried that bitter theological disputes—especially Arius's teaching on the nature of Christ—would fracture the church and the empire.",
         "Around 300 bishops debated for weeks in the imperial palace at Nicaea. They rejected Arianism, adopted the original Nicene Creed affirming Christ as 'of one substance' with God the Father, and standardized Easter's date.",
         "The Council of Nicaea established the precedent of church-state cooperation and defined core trinitarian orthodoxy still recited by Christians worldwide.",
         "First_Council_of_Nicaea"),
        ("evt-0330-constantinople", "Dedication of Constantinople", 330, 41.0082, 28.9784, "Constantinople (Istanbul)", "politics", 10,
         "Constantine inaugurated the rebuilt city of Byzantium as 'New Rome,' shifting the empire's geopolitical center to the Bosphorus.",
         "Recognizing that Rome lay far from threatened Danube and Persian frontiers, Constantine sought an impregnable eastern capital commanding sea and land routes between Europe and Asia.",
         "Expanding ancient Byzantium fourfold, engineers raised massive walls, a Hippodrome, imperial palaces, and churches. On May 11, 330 AD, Constantine formally dedicated the city bearing his name.",
         "Constantinople endured as the capital of the Byzantine Empire for over a millennium and later the Ottoman Empire, shaping Mediterranean and Slavic civilization.",
         "Constantinople"),
        ("evt-0350-aksum-kush", "Aksumite Conquest of Kush", 350, 16.9383, 33.7489, "Meroe, Nubia (Sudan)", "politics", 9,
         "King Ezana of Aksum led campaigns into the Nile Valley that ended the ancient Kingdom of Kush and established Aksum as a Christian Horn of Africa power.",
         "Situated between the Ethiopian highlands and the Red Sea, the Kingdom of Aksum grew wealthy from ivory, gold, and Indian Ocean trade. Meanwhile, neighboring Meroitic Kush had fragmented and weakened.",
         "Inscriptions at Aksum record Ezana's military expeditions across the Atbara and Nile rivers, subduing Meroitic towns and erecting victory thrones. Around the same era, Ezana converted to Christianity.",
         "Aksum became one of the first states in the world to adopt Christianity and strike Christian coinage, laying the foundations of Ethiopian civilization.",
         "Kingdom_of_Aksum"),
        ("evt-0378-adrianople", "Battle of Adrianople", 378, 41.6771, 26.5557, "Adrianople (Edirne), Thrace", "conflict", 9,
         "Gothic warriors shattered the Eastern Roman field army and killed Emperor Valens, exposing the vulnerability of late Roman borders.",
         "Fleeing Hunnic expansion across the steppe, tens of thousands of Thervingi Goths received permission to cross the Danube in 376 AD. Exploited and starved by corrupt Roman officials, they rose in revolt.",
         "Impatient to claim victory before Western reinforcements arrived, Emperor Valens attacked the Gothic wagon laager outside Adrianople. Returning Gothic cavalry crushed the Roman flanks, killing two-thirds of the army and Valens himself.",
         "The defeat forced Rome to settle armed Gothic federates inside imperial territory, accelerating the military and political transformation of the empire.",
         "Battle_of_Adrianople"),
        ("evt-0383-fei-river", "Battle of Fei River", 383, 32.5667, 116.7833, "Fei River, Anhui, China", "conflict", 9,
         "Outnumbered Eastern Jin forces routed the Former Qin army, preserving southern Chinese independence and delaying reunification for two centuries.",
         "Fu Jian, ruler of the Former Qin dynasty, had unified northern China and amassed a vast multi-ethnic host to conquer the southern Eastern Jin state and unite all China.",
         "Facing an enormous force across the Fei River, Jin generals agreed to let Qin troops withdraw slightly to cross. The staged pullback triggered panic and a stampede when Jin defectors shouted that Qin had been defeated.",
         "Former Qin rapidly disintegrated into rival northern states, ensuring the long-term survival of southern Chinese courtly culture and Buddhism along the Yangtze.",
         "Battle_of_Fei_River"),

        # --- 5th Century (401 - 500 AD) ---
        ("evt-0410-sack-rome", "Sack of Rome by the Visigoths", 410, 41.9028, 12.4964, "Rome, Italy", "conflict", 10,
         "King Alaric's Visigoths breached Rome and pillaged the city for three days, shocking the Mediterranean world for the first time in 800 years.",
         "After failed negotiations with Western Emperor Honorius in Ravenna for land and grain, Visigothic king Alaric besieged Rome repeatedly between 408 and 410 AD.",
         "On August 24, 410, the Salarian Gate was opened from within, and Visigoths looted palaces and treasuries while largely sparing major churches. They soon marched south with imperial hostages.",
         "Though no longer the administrative capital, Rome's fall sent shockwaves from Britain to Palestine and inspired Augustine of Hippo to write The City of God.",
         "Sack_of_Rome_(410)"),
        ("evt-0427-nalanda", "Founding of Nalanda Mahavihara", 427, 25.1357, 85.4436, "Nalanda, Bihar, India", "culture", 9,
         "Under Gupta patronage, Nalanda grew into one of the ancient world's greatest residential monastic universities, drawing scholars across Asia.",
         "During the Gupta Golden Age, northern India experienced a flowering of Sanskrit literature, mathematics, and Buddhist philosophy. Emperor Kumaragupta I endowed a major monastery near Rajagriha.",
         "Over generations, Nalanda expanded into multi-story brick monasteries, vast libraries, and lecture halls housing up to 10,000 monks and students. Scholars studied logic, astronomy, medicine, and Mahayana Buddhism.",
         "Pilgrims such as Xuanzang carried Nalanda manuscripts back to China and Tibet, preserving Indian scholarship long after the monastery's destruction in the 12th century.",
         "Nalanda_mahavihara"),
        ("evt-0451-catalaunian-plains", "Battle of the Catalaunian Plains", 451, 48.6000, 4.3000, "Champagne, Gaul (France)", "conflict", 9,
         "A coalition of Romans under Flavius Aetius and Visigoths under Theodoric I halted Attila the Hun's invasion of Gaul.",
         "After extracting heavy tribute from Constantinople, Attila turned west in 451 AD, sweeping across the Rhine and besieging Orléans. Western general Aetius forged a rare alliance with Germanic kingdoms.",
         "The two vast armies clashed on the plains of northeastern Gaul in ferocious fighting that killed Visigothic king Theodoric. Attila suffered heavy losses and withdrew behind his wagon camp before retreating across the Rhine.",
         "The battle checked Hunnic dominance in Western Europe and marked the last great field victory of the Western Roman Empire.",
         "Battle_of_the_Catalaunian_Plains"),
        ("evt-0476-fall-western-rome", "Fall of the Western Roman Empire", 476, 44.4184, 12.2035, "Ravenna, Italy", "politics", 10,
         "Germanic commander Odoacer deposed the boy-emperor Romulus Augustulus and returned the imperial regalia to Constantinople, ending Western Roman rule.",
         "Decades of territorial loss, civil war, and reliance on Germanic mercenaries left the Western Roman court controlling little beyond Italy. General Orestes had placed his young son Romulus on the throne in 475 AD.",
         "When Orestes refused Germanic federates land in Italy, Odoacer led a mutiny, executed Orestes, and forced Romulus Augustulus to abdicate in Ravenna. Odoacer ruled Italy as king under nominal Eastern suzerainty.",
         "Traditionally marking the transition from Classical Antiquity to the European Middle Ages, the deposition of 476 formalized the fragmentation of Western Europe into Germanic kingdoms.",
         "Fall_of_the_Western_Roman_Empire"),
        ("evt-0499-aryabhata", "Aryabhata Completes the Aryabhatiya", 499, 25.5941, 85.1376, "Kusumapura (Patna), India", "science", 10,
         "Indian mathematician-astronomer Aryabhata authored the Aryabhatiya, advancing trigonometry, place-value arithmetic, and Earth's axial rotation.",
         "Late Gupta India fostered thriving schools of astronomy and computation at Kusumapura. At just twenty-three years old, Aryabhata synthesized centuries of mathematical inquiry into 121 concise Sanskrit verses.",
         "In 499 AD, the Aryabhatiya calculated pi accurately to four decimal places, introduced sine tables, solved indeterminate equations, and explained eclipses as shadows cast by the Earth and Moon.",
         "Translated into Arabic as the Zij al-Arjabhar in eighth-century Baghdad, Aryabhata's work helped transmit decimal computation and trigonometry across the Islamic world and Europe.",
         "Aryabhata"),

        # --- 6th Century (501 - 600 AD) ---
        ("evt-0529-justinian-code", "Publication of the Justinian Code", 529, 41.0082, 28.9784, "Constantinople", "politics", 9,
         "Byzantine Emperor Justinian I issued the Codex Justinianus, systematically codifying centuries of Roman law into a coherent legal framework.",
         "Upon taking the throne in 527 AD, Justinian inherited a tangled mass of overlapping imperial edicts and conflicting juristic opinions. He appointed legal scholar Tribonian to streamline the empire's laws.",
         "Published in 529 AD and later paired with the Digest and Institutes as the Corpus Juris Civilis, the code eliminated contradictions, harmonized Christian imperial edicts, and established clear property and contract rules.",
         "Rediscovered in eleventh-century Italy, Justinian's compilation became the bedrock of civil law systems across continental Europe, Latin America, and parts of Asia.",
         "Corpus_Juris_Civilis"),
        ("evt-0537-hagia-sophia", "Completion of Hagia Sophia", 537, 41.0086, 28.9802, "Constantinople (Istanbul)", "culture", 10,
         "Emperor Justinian dedicated the monumental domed basilica of Hagia Sophia, a revolutionary triumph of Byzantine engineering and sacred art.",
         "After the Nika Riots of 532 AD destroyed Constantinople's previous cathedral, Justinian commissioned physicists Anthemius of Tralles and Isidore of Miletus to build an unmatched sanctuary.",
         "Using pendentives to support a colossal 31-meter central dome pierced by forty windows, 10,000 laborers completed the church in under six years. Gold mosaics and polychrome marble flooded the nave with light.",
         "Hagia Sophia served as Eastern Christianity's premier cathedral for nine centuries and an imperial Ottoman mosque for nearly five more, inspiring architecture across both traditions.",
         "Hagia_Sophia"),
        ("evt-0541-plague-justinian", "Plague of Justinian", 541, 31.0419, 32.5447, "Pelusium, Egypt & Constantinople", "disaster", 10,
         "The first recorded pandemic of bubonic plague struck Egypt and swept the Byzantine and Sasanian empires, killing tens of millions.",
         "Carried along Red Sea and Nile grain routes from East Africa or Central Asia, Yersinia pestis appeared in the Egyptian port of Pelusium in 541 AD during Justinian's wars of Mediterranean reconquest.",
         "Historian Procopius described victims suffering fever, delirium, and painful groin buboes as Constantinople lost thousands daily at the peak. Recurring waves battered the Mediterranean for two centuries.",
         "The pandemic severely depopulated cities, weakened Byzantine fiscal and military power, and altered the geopolitical balance ahead of the seventh-century Islamic conquests.",
         "Plague_of_Justinian"),
        ("evt-0552-buddhism-japan", "Introduction of Buddhism to Japan", 552, 34.4744, 135.8214, "Asuka, Nara, Japan", "culture", 9,
         "King Seong of Baekje sent Buddhist scriptures and a gilded bronze statue to the Yamato court, officially introducing Buddhism to Japan.",
         "Korean and Chinese immigrants had practiced Buddhism informally in Japan, but formal state contact came through diplomatic ties between Baekje on the Korean peninsula and the Yamato court.",
         "According to the Nihon Shoki, the envoy's gifts sparked fierce debate between the pro-Buddhist Soga clan and traditionalist Mononobe nobles. After initial conflict, the Soga prevailed and Prince Shotoku patronized Buddhist temples.",
         "Buddhism fused with native Shinto traditions, transforming Japanese art, temple architecture, literacy, and statecraft for centuries.",
         "Buddhism_in_Japan"),
        ("evt-0589-sui-reunifies-china", "Sui Dynasty Reunifies China", 589, 34.2655, 108.9540, "Chang'an (Xi'an), China", "politics", 9,
         "Emperor Wen of Sui conquered the southern Chen dynasty, ending nearly four centuries of political division since the fall of the Han.",
         "Since 220 AD, China had been fractured between northern dynasties and southern courts. Yang Jian seized the northern Zhou throne in 581 AD, founding the Sui dynasty and preparing an amphibious invasion.",
         "Crossing the Yangtze with over half a million troops, Sui forces captured the Chen capital Jiankang in 589 AD. Emperor Wen standardized coinage, rebuilt Chang'an, and instituted civil service examinations.",
         "Though short-lived, the Sui laid the administrative, infrastructural, and territorial foundations for the glorious Tang dynasty.",
         "Sui_dynasty"),

        # --- 7th Century (601 - 700 AD) ---
        ("evt-0609-grand-canal", "Completion of the Grand Canal", 609, 34.6197, 112.4540, "Luoyang to Hangzhou, China", "exploration", 9,
         "Emperor Yang of Sui linked major river basins to complete the Grand Canal, creating the longest artificial waterway and inland trade artery in history.",
         "Political unity under the Sui required moving abundant rice harvests from the fertile Yangtze valley to northern capitals and frontier armies near Beijing and Luoyang.",
         "Mobilizing millions of conscripted laborers, Sui engineers connected existing regional channels into a continuous network spanning over 1,700 kilometers between Hangzhou, Luoyang, and the northern frontier.",
         "The Grand Canal unified China's north-south economy, fed imperial capitals for more than a millennium, and remains a vital UNESCO-listed waterway.",
         "Grand_Canal_(China)"),
        ("evt-0622-hijrah", "The Hijrah of Muhammad", 622, 24.4672, 39.6111, "Mecca to Medina, Arabia", "culture", 10,
         "Prophet Muhammad and his early followers migrated from Mecca to Yathrib (Medina), establishing the first Muslim community and marking Year 1 of the Islamic calendar.",
         "Facing escalating persecution and assassination plots from Mecca's Quraysh leadership over his monotheistic message, Muhammad negotiated a protective pact with tribes in the oasis town of Yathrib.",
         "Slipping past Meccan pursuers in 622 AD, Muhammad and Abu Bakr reached Medina, where he drafted the Constitution of Medina uniting Muslim emigrants, local converts, and Jewish tribes into a single civic community.",
         "The Hijrah transformed Islam from a persecuted faith into an organized polity and gave the Islamic world its lunar calendar epoch (AH).",
         "Hijrah"),
        ("evt-0630-xuanzang-journey", "Xuanzang's Journey to India", 630, 34.2655, 108.9540, "Chang'an to Nalanda, Silk Road", "exploration", 9,
         "Tang Buddhist monk Xuanzang defied imperial travel bans to trek across Central Asia to India, returning with hundreds of Sanskrit manuscripts.",
         "Dissatisfied with contradictions in existing Chinese translations of Buddhist texts, twenty-seven-year-old Xuanzang set out westward from Chang'an in 629–630 AD to study at the source.",
         "Braving the Taklamakan Desert, Pamir passes, and bandits, he spent sixteen years touring India, debating scholars at Nalanda, and collecting 657 sacred texts before returning triumphantly to Emperor Taizong's court.",
         "Xuanzang's Great Tang Records on the Western Regions became an invaluable historical source on seventh-century Asia and inspired the classic novel Journey to the West.",
         "Xuanzang"),
        ("evt-0636-battle-yarmuk", "Battle of the Yarmuk", 636, 32.8144, 35.9553, "Yarmouk River Valley, Syria/Jordan", "conflict", 10,
         "Rashidun Muslim armies led by Khalid ibn al-Walid decisively defeated a larger Byzantine force, securing Syria and the Levant for the Caliphate.",
         "Exhausted by decades of war with Sasanian Persia, the Byzantine Empire struggled to halt mobile Arab armies pushing out of Arabia into Syria and Palestine in the 630s.",
         "Over six days along the steep ravines of the Yarmouk River, Khalid ibn al-Walid concentrated his mobile cavalry reserves to isolate Byzantine infantry from their horsemen and drive them into the gorge.",
         "The victory permanently ended Byzantine rule in Syria and opened Egypt, Mesopotamia, and North Africa to rapid Islamic expansion.",
         "Battle_of_the_Yarmuk"),
        ("evt-0661-umayyad-caliphate", "Founding of the Umayyad Caliphate", 661, 33.5138, 36.2765, "Damascus, Syria", "politics", 9,
         "Mu'awiya I established the Umayyad Caliphate in Damascus, creating the first hereditary dynasty in Islamic history and stretching its borders from Iberia to Sindh.",
         "Following the assassination of Caliph Ali during Islam's first civil war (First Fitna), Ali's son Hasan abdicated in favor of Syrian governor Mu'awiya to restore unity.",
         "Moving the imperial capital from Arabia to Damascus in 661 AD, Mu'awiya built a centralized Mediterranean navy, standardized Arabic administration, and oversaw expansion across North Africa and Central Asia.",
         "At its height the Umayyad Caliphate formed one of the largest empires in history, spreading Arabic language, Islamic architecture, and coinage across three continents.",
         "Umayyad_Caliphate"),
        ("evt-0683-pakal-palenque", "Entombment of Pakal at Palenque", 683, 17.4848, -92.0459, "Palenque, Chiapas, Mexico", "culture", 9,
         "Maya ruler K'inich Janaab' Pakal was buried inside the Temple of the Inscriptions at Palenque, marking the height of Classic Maya art and epigraphy.",
         "Ascending the throne of Lakamha' (Palenque) at age twelve in 615 AD, Pakal rebuilt his war-ravaged kingdom into a prosperous lowland Maya power.",
         "Upon his death in 683 AD at age eighty, architects sealed his carved limestone sarcophagus beneath a nine-tiered pyramid inscribed with 617 hieroglyphic blocks recounting royal lineage.",
         "Discovered intact by archaeologist Alberto Ruz Lhuillier in 1952, Pakal's tomb proved Maya pyramids served as royal mausolea and unlocked Classic Maya dynastic history.",
         "K'inich_Janaab'_Pakal"),

        # --- 8th Century (701 - 800 AD) ---
        ("evt-0711-umayyad-hispania", "Umayyad Conquest of Hispania", 711, 36.6000, -5.9333, "Guadalete, Andalusia, Spain", "conflict", 9,
         "Tariq ibn Ziyad crossed the Strait of Gibraltar and defeated Visigothic King Roderic, bringing most of the Iberian Peninsula into Al-Andalus.",
         "Having consolidated North Africa, Umayyad governor Musa ibn Nusayr allied with disaffected factions in the fractured Visigothic Kingdom of Spain.",
         "Landing at Gibraltar in 711 AD, Tariq's Amazigh and Arab army routed Roderic at the Battle of Guadalete. Within a few years, Toledo, Córdoba, and Seville fell under Muslim rule.",
         "The conquest birthed Al-Andalus, a thriving center of Islamic, Jewish, and Christian scholarship, architecture, and science for nearly eight centuries.",
         "Umayyad_conquest_of_Hispania"),
        ("evt-0732-battle-tours", "Battle of Tours", 732, 46.8167, 0.5667, "Tours / Poitiers, France", "conflict", 10,
         "Frankish leader Charles Martel halted an Umayyad expeditionary army between Poitiers and Tours, safeguarding the rise of the Carolingian dynasty.",
         "After crossing the Pyrenees and raiding Aquitaine, Umayyad governor Abd al-Rahman al-Ghafiqi defeated Duke Odo of Aquitaine and advanced north toward the wealthy abbey of Tours.",
         "Forming a tight infantry shield wall on wooded high ground, Charles Martel's Franks withstood repeated Umayyad cavalry charges until al-Ghafiqi was slain and the Umayyad camp withdrew overnight.",
         "The victory cemented Frankish dominance in Western Europe and empowered Charles Martel's descendants—Pepin and Charlemagne—to forge the Carolingian Empire.",
         "Battle_of_Tours"),
        ("evt-0751-battle-talas", "Battle of Talas", 751, 42.5167, 72.2333, "Talas River, Kyrgyzstan/Kazakhstan", "conflict", 10,
         "Abbasid Caliphate forces and Tibetan allies defeated a Tang Chinese army in Central Asia, halting Tang westward expansion and spreading papermaking.",
         "Tang general Gao Xianzhi had extended Chinese influence across the Pamirs into Transoxiana, clashing with the newly established Abbasid Caliphate over Silk Road vassal states.",
         "Near the Talas River, Karluk mercenaries defected from the Tang flank during a multi-day battle, allowing Abbasid forces under Ziyad ibn Salih to crush the Chinese army.",
         "Although Tang power soon reeled from the An Lushan Rebellion, Chinese artisans captured at Talas famously helped establish Samarkand's papermaking industry, accelerating paper's westward spread.",
         "Battle_of_Talas"),
        ("evt-0755-an-lushan", "An Lushan Rebellion", 755, 34.2655, 108.9540, "Chang'an & Luoyang, Tang China", "conflict", 9,
         "Frontier general An Lushan launched an eight-year civil war against the Tang dynasty, devastating northern China and ending the Tang golden age.",
         "Commanding massive northeastern frontier armies along the steppe border, half-Sogdian general An Lushan grew fiercely rivalrous with Tang chief minister Yang Guozhong.",
         "Marching south in 755 AD with 150,000 troops, An Lushan captured Luoyang and forced Emperor Xuanzong to flee Chang'an. Though An was later murdered, bitter fighting raged until 763 AD.",
         "The rebellion caused immense demographic loss and permanently weakened Tang central taxation, empowering regional military governors and reshaping East Asian politics.",
         "An_Lushan_rebellion"),
        ("evt-0793-lindisfarne", "Viking Raid on Lindisfarne", 793, 55.6694, -1.7995, "Lindisfarne, Northumbria", "conflict", 9,
         "Scandinavian seafarers plundered the wealthy island monastery of Lindisfarne off northern England, heralding the start of the Viking Age.",
         "Advances in shallow-draft clinker-built longships enabled Norse raiders from Norway and Denmark to cross open North Sea waters swiftly and strike unfortified coastal targets.",
         "In June 793 AD, raiders stormed Lindisfarne Priory, slaughtering or enslaving monks and seizing gold liturgical treasures. Chronicler Alcuin lamented that such terror had never before appeared in Britain.",
         "Lindisfarne inaugurated two centuries of Viking raids, trade networks, and settlements stretching from Ireland and Normandy to Kiev and North America.",
         "Lindisfarne"),
        ("evt-0794-heian-kyo", "Establishment of Heian-kyo (Kyoto)", 794, 35.0116, 135.7681, "Kyoto, Japan", "politics", 9,
         "Emperor Kanmu moved Japan's imperial capital to Heian-kyo, inaugurating nearly four centuries of classical court culture and more than a millennium as the imperial seat.",
         "Seeking to escape the political interference of powerful Buddhist monasteries in Nara, Emperor Kanmu sought a well-watered valley laid out along Tang Chang'an's geomantic grid.",
         "In 794 AD the court officially relocated to Heian-kyo ('Capital of Peace and Tranquility'), constructing an expansive palace precinct, broad avenues, and aristocratic estates.",
         "Heian-kyo became the cultural heart of Japan, nurturing kana literature, classical court aesthetics, and imperial legitimacy until 1868.",
         "Heian-kyō"),
        ("evt-0800-charlemagne-crowned", "Coronation of Charlemagne", 800, 41.9022, 12.4539, "Rome, Italy", "politics", 10,
         "Pope Leo III crowned Frankish King Charlemagne as Emperor of the Romans on Christmas Day, reviving the concept of a Western Christian empire.",
         "Having united France, Germany, northern Italy, and Saxony, Charlemagne was the dominant ruler of Western Europe. When Roman factions attacked Pope Leo III, Charlemagne intervened to restore him.",
         "Inside Old St. Peter's Basilica on December 25, 800 AD, Leo III placed an imperial crown on Charlemagne's head while the congregation acclaimed him Augustus.",
         "The coronation forged an enduring alliance between the Papacy and Germanic monarchs, laying the political template for the Holy Roman Empire and the Carolingian Renaissance.",
         "Charlemagne"),

        # --- 9th Century (801 - 900 AD) ---
        ("evt-0802-khmer-empire", "Founding of the Khmer Empire", 802, 13.5667, 104.1000, "Phnom Kulen, Angkor, Cambodia", "politics", 9,
         "Jayavarman II declared himself Chakravartin ('universal monarch') on Phnom Kulen, unifying Cambodia and inaugurating the Angkorian Khmer Empire.",
         "For centuries Cambodian principalities were fractured between rival inland and coastal polities and overshadowed by Javanese overlordship.",
         "In a sacred Brahmin ritual atop Mount Mahendraparvata (Phnom Kulen) in 802 AD, Jayavarman II proclaimed independence and established the royal cult of the Devaraja near the Tonlé Sap basin.",
         "Hydraulic cities around Angkor subsequently supported a brilliant Southeast Asian civilization renowned for Angkor Wat and vast sandstone temple complexes.",
         "Khmer_Empire"),
        ("evt-0825-al-khwarizmi-algebra", "Al-Khwarizmi's Treatise on Algebra", 825, 33.3152, 44.3661, "Baghdad, Abbasid Caliphate", "science", 10,
         "Persian polymath Muhammad ibn Musa al-Khwarizmi published his foundational Compendious Book on Algebra, establishing algebra as an independent discipline.",
         "Working in Abbasid Baghdad under Caliph al-Ma'mun, scholars synthesized Greek geometry with Indian decimal numerals and Babylonian problem-solving.",
         "Around 820–825 AD, al-Khwarizmi presented systematic rules—al-jabr (restoration) and al-muqabala (balancing)—for solving linear and quadratic equations for inheritance, surveying, and commerce.",
         "His name gave us the word 'algorithm' and his book title gave us 'algebra,' revolutionizing mathematics across the Islamic world and Renaissance Europe.",
         "Muhammad_ibn_Musa_al-Khwarizmi"),
        ("evt-0830-house-of-wisdom", "Golden Age of Baghdad's House of Wisdom", 830, 33.3386, 44.3839, "Baghdad, Abbasid Caliphate", "science", 10,
         "Under Caliph al-Ma'mun, the Bayt al-Hikma (House of Wisdom) became a premier center of translation, astronomy, and mathematics.",
         "Abbasid caliphs amassed manuscripts in Greek, Syriac, Sanskrit, and Middle Persian from across Eurasia, patronizing Christian, Jewish, and Muslim scholars alike.",
         "Around 830 AD, scholars including al-Khwarizmi, al-Kindi, and the Banu Musa brothers translated Euclid, Ptolemy, and Galen into Arabic while conducting original astronomical measurements.",
         "The Translation Movement preserved classical antiquity and catalyzed the Islamic Golden Age, directly fueling later scientific awakenings in medieval Europe.",
         "House_of_Wisdom"),
        ("evt-0843-treaty-verdun", "Treaty of Verdun", 843, 49.1599, 5.3844, "Verdun, Francia", "politics", 9,
         "Charlemagne's three surviving grandsons partitioned the Carolingian Empire into West, Middle, and East Francia, outlining the future map of France and Germany.",
         "Following the death of Emperor Louis the Pious in 840 AD, his sons Lothair I, Louis the German, and Charles the Bald fought a bitter three-year civil war over imperial succession.",
         "Meeting at Verdun in August 843 AD, the brothers divided the realm into three north-south strips: Charles took West Francia, Louis took East Francia, and Lothair retained the central imperial corridor and Italy.",
         "While Middle Francia fragmented quickly, West and East Francia evolved into the Kingdoms of France and Germany, shaping European geopolitics for over a millennium.",
         "Treaty_of_Verdun"),
        ("evt-0859-al-qarawiyyin", "Founding of Al-Qarawiyyin", 859, 34.0647, -4.9733, "Fez, Morocco", "culture", 9,
         "Fatima al-Fihri founded the Al-Qarawiyyin mosque and learning center in Fez, recognized as the oldest continuously operating university in the world.",
         "Migrating with her wealthy merchant family from Kairouan to Idrisid Fez, Fatima al-Fihri devoted her inheritance to establishing a major house of worship and scholarship.",
         "Established in 859 AD, Al-Qarawiyyin rapidly attracted students of Islamic law, grammar, medicine, and astronomy from across North Africa, Al-Andalus, and Europe—including future Pope Sylvester II.",
         "Its historic library and scholarly tradition anchored intellectual life in the Maghreb for over eleven centuries.",
         "University_of_al-Qarawiyyin"),
        ("evt-0868-diamond-sutra", "Printing of the Diamond Sutra", 868, 40.0358, 94.8031, "Dunhuang, Tang China", "culture", 10,
         "Craftsman Wang Jie produced a woodblock-printed scroll of the Diamond Sutra, the world's earliest dated surviving complete printed book.",
         "By the Tang dynasty, Buddhist devotional merit encouraged copying sacred scriptures in large numbers, spurring the transition from hand-copying to carved wooden printing blocks.",
         "Measuring sixteen feet long with an intricate frontispiece showing the Buddha teaching his disciple Subhuti, the scroll bears a colophon dated May 11, 868 AD dedicating it to Wang Jie's parents.",
         "Sealed inside Dunhuang's Mogao Caves around 1000 AD and rediscovered in 1907, the scroll testifies to East Asia's half-millennium head start in printing technology.",
         "Diamond_Sutra"),

        # --- 10th Century (901 - 1000 AD) ---
        ("evt-0946-paektu-eruption", "Millennium Eruption of Mount Paektu", 946, 42.0056, 128.0553, "Mount Paektu, Korea/Manchuria", "disaster", 9,
         "One of the largest volcanic eruptions of the past two millennia blasted Mount Paektu, blanketing northern Korea and Japan in ash and forming Heaven Lake.",
         "Situated on the border of modern North Korea and China, the Baekdu stratovolcano experienced massive magmatic buildup during the collapse of the Balhae kingdom.",
         "In 946 AD, a VEI-7 eruption ejected tens of cubic kilometers of pumice and tephra, collapsing the summit into a five-kilometer caldera and sending ash layers as far as Hokkaido.",
         "The cataclysm altered regional settlement in Manchuria and northern Korea and left behind the iconic crater lake revered in Korean heritage.",
         "946_eruption_of_Paektu_Mountain"),
        ("evt-0960-song-dynasty", "Founding of the Song Dynasty", 960, 34.7972, 114.3075, "Kaifeng, China", "politics", 9,
         "General Zhao Kuangyin assumed the throne in Kaifeng, ending the Five Dynasties turmoil and launching China's Song era of economic and technological brilliance.",
         "Following the Tang collapse in 907 AD, China fractured into warring regional regimes plagued by military coups. As commander of the Later Zhou palace guard, Zhao Kuangyin gained troops' loyalty.",
         "In 960 AD at Chenqiao, soldiers draped a yellow imperial robe over Zhao, who peacefully persuaded rival generals to retire on generous estates, elevating civilian scholar-officials above warlords.",
         "Song China pioneered paper currency, the magnetic compass, movable type, gunpowder weapons, and explosive urban commerce.",
         "Song_dynasty"),
        ("evt-0969-fatimid-cairo", "Founding of Cairo", 969, 30.0444, 31.2357, "Cairo, Egypt", "politics", 9,
         "Fatimid general Jawhar conquered Egypt and laid out Al-Qahira ('The Victorious'), establishing Cairo as a preeminent Islamic metropolis.",
         "Expanding eastward from Tunisia, the Shi'a Fatimid Caliphate targeted wealthy, famine-weakened Egypt to rival the Abbasid caliphs of Baghdad.",
         "In 969 AD Jawhar constructed a walled royal enclosure north of Fustat, quickly followed by the Al-Azhar mosque and academy. Caliph al-Mu'izz arrived in 973 AD to make it his capital.",
         "Al-Azhar became Sunni Islam's foremost center of learning after Saladin, while Cairo grew into the cultural and political crossroads of the Arab world.",
         "Cairo"),
        ("evt-0988-christianization-rus", "Christianization of Kievan Rus'", 988, 50.4501, 30.5234, "Kyiv, Kievan Rus'", "culture", 9,
         "Grand Prince Vladimir the Great adopted Orthodox Christianity and conducted mass baptisms in the Dnieper River, aligning Rus' with Byzantine civilization.",
         "Seeking an ideological bond to unite diverse Slavic and Norse-ruled tribes and secure a royal marriage with Byzantine Emperor Basil II's sister Anna, Vladimir weighed major faiths.",
         "Following his baptism in Chersonesos in 988 AD, Vladimir toppled pagan idols in Kyiv and summoned the city's inhabitants into the Dnieper for collective baptism by Greek priests.",
         "Byzantine liturgy, Cyrillic literacy, icon painting, and stone church architecture took root across Eastern Europe, shaping Ukrainian, Russian, and Belarusian history.",
         "Christianization_of_Kievan_Rus'"),
        ("evt-1000-leif-erikson-vinland", "Leif Erikson Reaches Vinland", 1000, 51.5964, -55.5333, "L'Anse aux Meadows, Newfoundland", "exploration", 10,
         "Norse explorer Leif Erikson sailed westward from Greenland to North America, establishing the earliest known European landing in the Americas.",
         "Norse settlers under Erik the Red colonized Greenland around 985 AD, and merchant Bjarni Herjólfsson sighted unknown forested shores to the west after being blown off course.",
         "Around 1000 AD, Leif Erikson bought Bjarni's ship, sailed west past rocky Helluland and forested Markland, and wintered in fertile Vinland, corroborated archaeologically at L'Anse aux Meadows in Newfoundland.",
         "Though Norse outposts proved brief amid Indigenous resistance and distance, Leif's voyage marked the first recorded transatlantic link between Afro-Eurasia and the Americas.",
         "Vinland"),

        # --- 11th Century (1001 - 1100 AD) ---
        ("evt-1008-tale-of-genji", "Murasaki Shikibu's The Tale of Genji", 1008, 35.0116, 135.7681, "Heian-kyo (Kyoto), Japan", "culture", 9,
         "Court lady Murasaki Shikibu authored The Tale of Genji, widely celebrated as the world's first psychological novel.",
         "During the Fujiwara Regency at the Heian court, aristocratic women excluded from official Chinese scholarship developed expressive vernacular prose and poetry in hiragana script.",
         "Circulating in serialized chapters around 1008 AD, the 54-chapter masterwork chronicled the loves, political intrigues, and poignant impermanence ('mono no aware') of Prince Genji and his descendants.",
         "Genji set the gold standard for Japanese aesthetics, poetry, and visual arts for a thousand years and remains a landmark of world literature.",
         "The_Tale_of_Genji"),
        ("evt-1021-ibn-al-haytham-optics", "Ibn al-Haytham's Book of Optics", 1021, 30.0444, 31.2357, "Cairo, Fatimid Caliphate", "science", 10,
         "Scholar Ibn al-Haytham (Alhazen) completed Kitab al-Manazir, proving vision occurs when light enters the eye and pioneering the experimental method.",
         "Ancient Greek authorities like Euclid and Ptolemy debated whether vision worked by rays emitted from the eye or forms entering it. Placed under house arrest in Cairo, Ibn al-Haytham investigated light empirically.",
         "Using dark chambers (camera obscura), mirrors, and glass lenses, he demonstrated rectilinear propagation of light, reflection, and refraction, insisting hypotheses be tested by repeatable experiments.",
         "Translated into Latin as De Aspectibus, his work guided Roger Bacon, Johannes Kepler, and the birth of modern experimental physics.",
         "Book_of_Optics"),
        ("evt-1044-wujing-zongyao", "First Written Gunpowder Formulas", 1044, 34.7972, 114.3075, "Kaifeng, Song China", "science", 9,
         "Song military scholars published the Wujing Zongyao, recording the earliest surviving chemical formulas for gunpowder and incendiary weapons.",
         "Tang Daoist alchemists searching for elixirs of immortality had accidentally discovered explosive mixtures of saltpeter, sulfur, and charcoal by the ninth century.",
         "Compiled in 1044 AD by Zeng Gongliang and colleagues, the military compendium detailed three saltpeter-rich recipes for fire arrows, smoke bombs, and proto-grenades.",
         "Song innovations soon evolved into fire lances and true metal-barreled guns, whose diffusion across Eurasia revolutionized global warfare.",
         "Wujing_Zongyao"),
        ("evt-1054-great-schism", "The Great East-West Schism", 1054, 41.0086, 28.9802, "Constantinople", "culture", 10,
         "Mutual excommunications between papal legates and Patriarch Michael Cerularius formalized the enduring split between Roman Catholicism and Eastern Orthodoxy.",
         "For centuries linguistic, liturgical, and jurisdictional differences—including papal supremacy and the Filioque clause—had widened the divide between Rome and Constantinople.",
         "In July 1054 AD, Cardinal Humbert laid a bull of excommunication upon Hagia Sophia's altar; Patriarch Cerularius responded by anathematizing the legates.",
         "Though few realized the rupture would be permanent, the 1054 schism defined the religious and cultural map of Europe for nearly a millennium.",
         "East–West_Schism"),
        ("evt-1066-hastings", "Battle of Hastings", 1066, 50.9119, 0.4875, "Battle (near Hastings), England", "conflict", 10,
         "Duke William of Normandy defeated King Harold Godwinson, initiating the Norman Conquest of England.",
         "Upon King Edward the Confessor's death in 1066, Harold II claimed the English throne and defeated a Norwegian invasion at Stamford Bridge before marching south against William's cross-Channel landing.",
         "In a grueling day-long battle on Senlac Hill, Harold's Anglo-Saxon shield wall held until feigned Norman cavalry retreats broke its cohesion and Harold fell, struck fatally late in the afternoon.",
         "Norman rule replaced England's aristocracy, built stone castles and Domesday surveys, infused French vocabulary into English, and bound England to continental politics.",
         "Battle_of_Hastings"),
        ("evt-1071-manzikert", "Battle of Manzikert", 1071, 39.1469, 42.5364, "Manzikert (Malazgirt), Anatolia", "conflict", 9,
         "Seljuk Sultan Alp Arslan defeated and captured Byzantine Emperor Romanos IV Diogenes, opening Anatolia to Turkish settlement.",
         "Following the rise of the Seljuk Empire across Persia, Turkish raiders increasingly probed Byzantine eastern borders while Constantinople suffered court factionalism.",
         "Near Manzikert in eastern Anatolia, treacherous Byzantine commanders withdrew from the field, allowing Seljuk horse archers to encircle and capture Romanos IV. Alp Arslan treated the emperor honorably and ransomed him.",
         "Subsequent Byzantine civil wars enabled Turkoman tribes to settle across central Anatolia, laying the demographic foundation of modern Turkey and prompting Byzantine appeals that sparked the Crusades.",
         "Battle_of_Manzikert"),
        ("evt-1088-bologna-university", "Founding of the University of Bologna", 1088, 44.4968, 11.3526, "Bologna, Italy", "culture", 9,
         "Associations of international law students in Bologna coalesced into the Alma Mater Studiorum, Europe's oldest continually operating university.",
         "Europe's eleventh-century commercial revival sparked demand for trained jurists after the rediscovery of Justinian's Digest in Italy.",
         "Beginning traditionally in 1088 AD under masters like Irnerius, student guilds ('universitates') hired professors, set lecture standards, and received imperial protection from Frederick Barbarossa.",
         "Bologna pioneered autonomous higher education, academic degrees, and even early female lecturers, serving as the prototype for universities worldwide.",
         "University_of_Bologna"),
        ("evt-1099-crusade-jerusalem", "Siege of Jerusalem (First Crusade)", 1099, 31.7780, 35.2354, "Jerusalem", "conflict", 9,
         "Western European Crusaders stormed Fatimid-held Jerusalem after a brutal siege, establishing the Kingdom of Jerusalem.",
         "Answering Pope Urban II's 1095 call to aid Byzantium and capture the Holy Land, thousands of knights and pilgrims endured three years of marches, sieges at Antioch, and starvation.",
         "Constructing mobile siege towers from dismantled Genoese ships, Crusaders breached Jerusalem's northern walls on July 15, 1099, unleashing a notorious massacre of Muslim and Jewish inhabitants.",
         "The Crusader states reshaped Levant politics for two centuries, deepening religious hostility while accelerating Mediterranean trade and cultural exchange.",
         "Siege_of_Jerusalem_(1099)"),

        # --- 12th Century (1101 - 1200 AD) ---
        ("evt-1150-angkor-wat", "Completion of Angkor Wat", 1150, 13.4125, 103.8670, "Angkor, Cambodia", "culture", 10,
         "Khmer King Suryavarman II completed the vast temple-mountain of Angkor Wat, the largest religious monument ever constructed.",
         "Harnessing monsoon water through immense baray reservoirs, Angkor supported hundreds of thousands of residents and monumental royal building campaigns.",
         "Surrounded by a five-kilometer moat, Angkor Wat's concentric sandstone galleries rise to five lotus-bud towers symbolizing Mount Meru, adorned with miles of bas-reliefs depicting Hindu epics and royal processions.",
         "Later rededicated to Theravada Buddhism, Angkor Wat survived jungle encroachment to become Cambodia's supreme cultural emblem.",
         "Angkor_Wat"),
        ("evt-1185-dan-no-ura", "Battle of Dan-no-ura", 1185, 33.9636, 130.9589, "Shimonoseki Strait, Japan", "conflict", 9,
         "The Minamoto clan annihilated the rival Taira fleet in the Shimonoseki Strait, ending the Genpei War and ushering in samurai military rule.",
         "Five years of civil war between the Taira and Minamoto warrior clans climaxed as Taira forces retreated westward by sea with the child Emperor Antoku and the imperial regalia.",
         "Exploiting shifting tidal currents in the narrow strait, Minamoto no Yoshitsune targeted Taira helmsmen with archers. Defeated Taira nobles and the dowager empress drowned with the young emperor.",
         "Minamoto victory terminated courtier dominance in Kyoto and initiated nearly seven centuries of samurai shogunates.",
         "Battle_of_Dan-no-ura"),
        ("evt-1187-hattin", "Battle of Hattin", 1187, 32.8017, 35.4594, "Horns of Hattin, Galilee", "conflict", 9,
         "Sultan Saladin encircled and destroyed the Crusader field army in Galilee, paving the way for his recapture of Jerusalem.",
         "Having united Egypt and Syria under the Ayyubid dynasty, Saladin provoked King Guy of Lusignan into marching across arid summer terrain to relieve besieged Tiberias.",
         "Cutting the Crusaders off from water at Lake Tiberias and lighting grass fires upwind, Saladin's horse archers crushed the exhausted army below the twin volcanic peaks of Hattin, capturing King Guy and the True Cross.",
         "Jerusalem surrendered peacefully to Saladin three months later, sparking the Third Crusade led by Richard the Lionheart.",
         "Battle_of_Hattin"),
        ("evt-1192-kamakura-shogunate", "Establishment of the Kamakura Shogunate", 1192, 35.3192, 139.5467, "Kamakura, Japan", "politics", 9,
         "Minamoto no Yoritomo received the title Seii Taishogun, establishing Japan's first bakufu (shogunate) military government at Kamakura.",
         "Following victory in the Genpei War, Minamoto no Yoritomo built a network of loyal provincial constables (shugo) and estate stewards (jito) independent of Kyoto's imperial court.",
         "In 1192 AD the court formally appointed Yoritomo shogun, legitimizing his eastern headquarters at Kamakura as the real locus of administrative and military power.",
         "The Kamakura shogunate defined Japan's feudal warrior code, repelled two Mongol invasions, and set the precedent for Tokugawa rule.",
         "Kamakura_shogunate"),

        # --- 13th Century (1201 - 1300 AD) ---
        ("evt-1206-genghis-khan", "Genghis Khan Unites the Mongol Tribes", 1206, 48.5000, 110.5000, "Onon River, Mongolia", "politics", 10,
         "Temüjin was proclaimed Genghis Khan ('Universal Ruler') at a grand kurultai assembly, forging the nomadic Mongol confederation that created history's largest contiguous empire.",
         "After surviving childhood betrayal and decades of steppe warfare against rival Tatars, Keraits, and Naimans, Temüjin unified Mongolia's pastoral tribes through meritocracy and strict loyalty.",
         "At the 1206 AD kurultai near the Onon River, he raised a nine-tailed white banner, reorganized warriors into decimal units (tumens), codified the Yassa law, and adopted the Uyghur script.",
         "Within two generations Mongol armies conquered from Korea and China to Persia and Eastern Europe, initiating the Pax Mongolica across Eurasia.",
         "Genghis_Khan"),
        ("evt-1215-magna-carta", "Sealing of the Magna Carta", 1215, 51.4426, -0.5629, "Runnymede, England", "politics", 10,
         "Rebellious English barons forced King John to seal the Magna Carta, asserting that even the monarch is subject to the law of the land.",
         "Exhausted by King John's arbitrary taxes, lost French territories, and disputes with the Church, armed English barons occupied London and demanded written guarantees of feudal liberties.",
         "Meeting on the Thames meadow of Runnymede in June 1215 AD, John affixed the Great Seal to clauses protecting church rights, curbing unlawful imprisonment, and requiring baronial consent for extraordinary taxes.",
         "Though quickly annulled and reissued, Magna Carta's clauses on due process and rule of law became a cornerstone of constitutionalism across the world.",
         "Magna_Carta"),
        ("evt-1257-samalas-eruption", "1257 Samalas Volcanic Eruption", 1257, -8.4100, 116.4050, "Mount Rinjani (Samalas), Lombok, Indonesia", "disaster", 9,
         "A colossal VEI-7 eruption on Lombok island injected vast sulfur aerosols into the stratosphere, triggering global cooling and crop failures.",
         "Medieval chronicles across Europe and Asia recorded a mysterious 'year without summer' and severe famines in 1258 AD, though the volcano's location remained unknown until 2013.",
         "Samalas blasted an ash plume over 40 kilometers high, burying Lombok in pumice and devastating neighboring Bali and Java while leaving sulfate spikes in both polar ice caps.",
         "The resulting climate shock caused widespread mortality in Europe and East Asia and reshaped archaeological insights into global volcanic forcing.",
         "1257_Samalas_eruption"),
        ("evt-1258-siege-baghdad", "Siege of Baghdad", 1258, 33.3152, 44.3661, "Baghdad, Iraq", "conflict", 10,
         "Mongol Ilkhan Hulagu Khan captured and sacked Baghdad, ending the five-century Abbasid Caliphate and devastating the Islamic Golden Age's capital.",
         "Appointed by Great Khan Möngke to subdue southwestern Asia, Hulagu Khan marched west with Chinese siege engineers and allied contingents after Abbasid Caliph al-Musta'sim refused submission.",
         "Breaching Baghdad's floodgates and walls in February 1258, Mongol armies sacked the city, destroyed irrigation works, burned grand libraries, and executed the Caliph.",
         "Baghdad never regained its former demographic or intellectual preeminence, shifting the center of Islamic power toward Mamluk Cairo and later Ottoman Istanbul.",
         "Siege_of_Baghdad"),
        ("evt-1271-marco-polo", "Marco Polo's Journey to China", 1271, 45.4408, 12.3155, "Venice to Shangdu, Silk Road", "exploration", 10,
         "Venetian merchant Marco Polo set out with his father and uncle across Asia to Kublai Khan's court, inspiring European curiosity about the East.",
         "During the Pax Mongolica, overland Silk Road travel became unusually secure for merchants and envoys. Niccolò and Maffeo Polo had already visited Kublai Khan and returned for Christian scholars and oil.",
         "Departing Venice in 1271 AD, seventeen-year-old Marco traveled across Anatolia, Persia, the Pamirs, and the Gobi Desert over three years, serving Kublai Khan in China for seventeen years.",
         "Dictated in a Genoese prison, The Travels of Marco Polo introduced Europeans to paper money, coal, Hangzhou, and East Asian wealth, directly inspiring Columbus.",
         "Marco_Polo"),
        ("evt-1279-battle-yamen", "Battle of Yamen & Yuan Unification", 1279, 22.1928, 113.0636, "Yamen, Guangdong, China", "conflict", 9,
         "Mongol-led Yuan naval forces destroyed the last Southern Song fleet, completing Kublai Khan's conquest of all China.",
         "After Hangzhou fell in 1276 AD, Song loyalists fled south along the coast with young imperial heirs, making a final stand on the Pearl River delta.",
         "Yuan commander Zhang Hongfan blockaded the chained Song fleet at Yamen. As defenses collapsed, Song Prime Minister Lu Xiufu leaped into the sea carrying the eight-year-old Emperor Bing.",
         "For the first time, all of China came under non-Han rule under the Yuan dynasty, linking East Asia directly into the transcontinental Mongol Empire.",
         "Battle_of_Yamen"),

        # --- 14th Century (1301 - 1400 AD) ---
        ("evt-1324-mansa-musa-hajj", "Mansa Musa's Pilgrimage to Mecca", 1324, 16.7666, -3.0026, "Timbuktu to Cairo & Mecca", "exploration", 10,
         "Emperor Mansa Musa of Mali undertook an opulent hajj across the Sahara, putting West Africa's wealth dramatically on European and Islamic maps.",
         "Ruling the Mali Empire at its peak, Mansa Musa controlled immense goldfields at Bambuk and Bure as well as trans-Saharan salt and scholarly hubs like Timbuktu.",
         "Setting out in 1324 AD with a caravan of tens of thousands of attendants and camels laden with gold, Musa distributed so much bullion in Cairo that local gold prices dropped for over a decade.",
         "Returning with Andalusian architect al-Sahili, he built Timbuktu's Sankore and Djinguereber mosques and earned a gilded portrait on the 1375 Catalan Atlas.",
         "Mansa_Musa"),
        ("evt-1325-tenochtitlan", "Founding of Tenochtitlan", 1325, 19.4326, -99.1332, "Lake Texcoco (Mexico City)", "politics", 10,
         "The Mexica people established Tenochtitlan on a marshy island in Lake Texcoco, transforming it into the monumental capital of the Aztec Empire.",
         "Migrating southward into the densely populated Valley of Mexico, the Mexica sought a promised homeland guided by their patron deity Huitzilopochtli.",
         "According to tradition, priests beheld an eagle perched on a prickly pear cactus devouring a serpent on a rocky islet in 1325 AD. Engineers expanded the island with chinampa floating gardens and stone causeways.",
         "Within two centuries Tenochtitlan grew into a dazzling metropolis of over 200,000 inhabitants before its 1521 conquest became modern Mexico City.",
         "Tenochtitlan"),
        ("evt-1347-black-death", "Arrival of the Black Death in Europe", 1347, 38.1938, 15.5540, "Messina, Sicily (from Caffa)", "disaster", 10,
         "Genoese merchant ships fleeing Crimea carried bubonic plague into Sicilian ports, unleashing a pandemic that killed a third to half of Europe's population.",
         "Originating in Central Asia and spreading along trade routes through the Mongol realm, Yersinia pestis reached the Genoese trading post of Caffa on the Black Sea in 1346.",
         "By autumn 1347, infected galleys docked at Messina, Genoa, and Marseille, spreading pneumatic and bubonic plague across Western Eurasia and North Africa within four years.",
         "Massive mortality shattered feudal labor structures, raised peasant wages, sparked religious upheaval, and permanently altered European society and medicine.",
         "Black_Death"),
        ("evt-1368-ming-dynasty", "Founding of the Ming Dynasty", 1368, 32.0603, 118.7969, "Nanjing, China", "politics", 9,
         "Former peasant monk Zhu Yuanzhang overthrew Mongol Yuan rule and proclaimed the Ming dynasty, restoring native Han imperial governance.",
         "Plague, Yellow River floods, and Red Turban uprisings shattered Yuan control across China in the 1350s. Rising through rebel ranks, Zhu Yuanzhang consolidated the Yangtze valley.",
         "Proclaiming himself the Hongwu Emperor in Nanjing in 1368 AD, Zhu dispatched armies north to capture Dadu (Beijing), driving the last Yuan court back to the Mongolian steppe.",
         "The Ming dynasty presided over three centuries of population growth, porcelain and literary flowering, the Great Wall's stone reconstruction, and Zheng He's fleets.",
         "Ming_dynasty"),
        ("evt-1377-ibn-khaldun", "Ibn Khaldun Writes the Muqaddimah", 1377, 35.3350, 1.3180, "Qalat Ibn Salama, Algeria", "culture", 9,
         "North African scholar Ibn Khaldun drafted the Muqaddimah, pioneering modern historiography, sociology, and economics.",
         "After turbulent decades serving rival Marinid, Hafsid, and Nasrid courts across North Africa and Spain, Ibn Khaldun retreated to a desert fortress near Tiaret to reflect on why empires rise and fall.",
         "In 1377 AD he completed his sweeping introduction to universal history, analyzing social cohesion ('asabiyyah'), division of labor, taxation, and cyclical dynastic decay.",
         "Celebrated centuries later by Arnold Toynbee and modern social scientists, the Muqaddimah stands as a foundational masterpiece of historical theory.",
         "Muqaddimah"),

        # --- 15th Century (1401 - 1500 AD) ---
        ("evt-1405-zheng-he", "Zheng He's Treasure Voyages", 1405, 32.0603, 118.7969, "Nanjing, Ming China", "exploration", 10,
         "Ming Admiral Zheng He launched the first of seven colossal maritime expeditions, projecting Chinese diplomacy across Southeast Asia, India, Arabia, and East Africa.",
         "Upon seizing the Ming throne, the Yongle Emperor sought maritime prestige, tribute trade, and diplomatic ties across the Indian Ocean littoral.",
         "Commanding hundreds of vessels and over 27,000 sailors from Nanjing's shipyards in 1405 AD, Zheng He sailed colossal multi-deck treasure ships to Champa, Java, Malacca, Calicut, Hormuz, and later Malindi.",
         "Though later Ming courts halted oceanic voyages to focus on northern defense, Zheng He's fleets showcased the zenith of pre-industrial maritime engineering.",
         "Ming_treasure_voyages"),
        ("evt-1438-inca-pachacuti", "Pachacuti Launches the Inca Empire", 1438, -13.5319, -71.9675, "Cusco, Peru", "politics", 9,
         "Prince Cusi Yupanqui repelled a Chanka invasion of Cusco and took the title Pachacuti ('Earth-Shaker'), transforming a highland chiefdom into Tawantinsuyu.",
         "In the early fifteenth century, the Kingdom of Cusco was one of many competing Andean polities around the Peruvian highlands.",
         "When the rival Chanka confederation marched on Cusco around 1438 AD, Pachacuti rallied defenders, rebuilt Cusco in puma-shaped stone masonry, and launched sweeping conquests from Lake Titicaca northward.",
         "Within three generations, the Inca Empire stretched over 4,000 kilometers along the Andes, linked by stone highways, quipu accounting, and terraced agriculture.",
         "Pachacuti"),
        ("evt-1450-gutenberg", "Gutenberg's Movable-Type Printing Press", 1450, 49.9929, 8.2473, "Mainz, Germany", "science", 10,
         "Johannes Gutenberg perfected cast-metal movable type, oil-based ink, and a mechanical screw press, igniting Europe's Information Revolution.",
         "While East Asia had pioneered woodblock and movable-type printing centuries earlier, European manuscripts were still painstakingly copied by hand on parchment or paper.",
         "In Mainz around 1450 AD, Gutenberg combined a durable lead-tin-antimony alloy, adjustable hand molds, and modified wine-press mechanics to print the 42-line Gutenberg Bible.",
         "Within fifty years millions of books circulated across Europe, accelerating the Renaissance, the Protestant Reformation, and the Scientific Revolution.",
         "Gutenberg_Bible"),
        ("evt-1453-constantinople", "Fall of Constantinople", 1453, 41.0082, 28.9784, "Constantinople (Istanbul)", "conflict", 10,
         "Ottoman Sultan Mehmed II captured the Byzantine capital after a 53-day siege, ending the thousand-year Byzantine Empire.",
         "Reduced to little more than its fortified city, Byzantium stood as a Christian enclave inside expanding Ottoman domains. Twenty-one-year-old Mehmed II resolved to take the city.",
         "Deploying colossal bronze cannons cast by Orban and hauling warships overland across Galata to bypass the Golden Horn chain, Ottoman forces breached the Theodosian Walls on May 29, 1453, as Emperor Constantine XI died fighting.",
         "Renamed Kostantiniyye, the city became the imperial heart of the Ottoman Empire, while fleeing Greek scholars helped enrich the Italian Renaissance and Europeans sought ocean routes to Asia.",
         "Fall_of_Constantinople"),
        ("evt-1488-dias-cape", "Bartolomeu Dias Rounds the Cape of Good Hope", 1488, -34.3568, 18.4740, "Cape of Good Hope, South Africa", "exploration", 9,
         "Portuguese navigator Bartolomeu Dias rounded the southern tip of Africa, proving the Atlantic and Indian Oceans were connected.",
         "For decades Portuguese Crown expeditions under Henry the Navigator and King John II pushed down West Africa seeking an oceanic spice route bypassing Venetian and Mamluk monopolies.",
         "Driven southward past the African coast by storms in early 1488 AD, Dias turned east and north, making landfall at Mossel Bay before his exhausted crew forced a return past the Cape of Storms—renamed Good Hope.",
         "Dias's breakthrough directly unlocked Vasco da Gama's 1497–1498 voyage to India and reshaped global maritime trade.",
         "Bartolomeu_Dias"),
        ("evt-1492-columbus", "Columbus Reaches the Americas", 1492, 24.0528, -74.5314, "San Salvador Island, Bahamas", "exploration", 10,
         "Sailing under the Spanish Crown, Christopher Columbus crossed the Atlantic and landed in the Bahamas, initiating sustained contact between the Old and New Worlds.",
         "Relying on underestimated calculations of Earth's circumference, Genoese mariner Christopher Columbus persuaded Ferdinand and Isabella of Spain to fund a westward voyage to East Asia.",
         "Commanding the Santa María, Pinta, and Niña from Palos, Columbus sighted land on October 12, 1492, encountering Taíno communities on Guanahaní before exploring Cuba and Hispaniola.",
         "The voyage ignited the Columbian Exchange of crops, livestock, peoples, and Old World diseases—transforming global ecology, empires, and Indigenous civilizations forever.",
         "Voyages_of_Christopher_Columbus"),
        ("evt-1494-tordesillas", "Treaty of Tordesillas", 1494, 41.5008, -5.0006, "Tordesillas, Spain", "politics", 9,
         "Spain and Portugal divided newly explored non-European lands along an Atlantic meridian, shaping the linguistic map of the Americas.",
         "Following Columbus's return in 1493, Pope Alexander VI issued bulls favoring Spain, prompting Portuguese King John II to demand a shifted boundary protecting Africa and sea lanes to India.",
         "Signed in Tordesillas on June 7, 1494, the treaty drew a north-south line 370 leagues west of the Cape Verde Islands—allotting the west to Spain and the east (including eastern Brazil) to Portugal.",
         "While rival European powers ignored the pact, Tordesillas explains why Brazil speaks Portuguese while most of Latin America speaks Spanish.",
         "Treaty_of_Tordesillas"),
        ("evt-1498-vasco-da-gama", "Vasco da Gama Reaches India by Sea", 1498, 11.2588, 75.7804, "Kozhikode (Calicut), India", "exploration", 10,
         "Portuguese fleet commander Vasco da Gama completed the first direct sea voyage from Europe to India, opening the European maritime age in Asia.",
         "Building on Bartolomeu Dias's route, King Manuel I dispatched four ships under Vasco da Gama in July 1497 to forge direct access to Malabar's pepper and spice markets.",
         "Swinging wide into the South Atlantic to catch westerly winds, rounding the Cape, and hiring an experienced Gujarati navigator in Malindi, da Gama anchored off Calicut in May 1498.",
         "Direct maritime access bypassed overland Silk Road intermediaries, launching Portuguese Estado da Índia and centuries of European imperial competition in Asia.",
         "Vasco_da_Gama"),

        # --- 16th Century (1501 - 1600 AD) ---
        ("evt-1503-mona-lisa", "Leonardo da Vinci Paints the Mona Lisa", 1503, 43.7696, 11.2558, "Florence, Italy", "culture", 10,
         "Renaissance polymath Leonardo da Vinci began painting the Mona Lisa in Florence, perfecting sfumato shading and psychological portraiture.",
         "Returning to Florence after serving Cesare Borgia as military engineer, Leonardo accepted a commission from silk merchant Francesco del Giocondo to paint his wife Lisa Gherardini.",
         "Working on poplar wood over many years and carrying the painting to France, Leonardo blended atmospheric perspective with subtle shadow transitions ('sfumato') around her enigmatic expression.",
         "Acquired by King Francis I and later displayed at the Louvre, the Mona Lisa became the most celebrated painting of the Italian Renaissance.",
         "Mona_Lisa"),
        ("evt-1517-ninety-five-theses", "Martin Luther's Ninety-five Theses", 1517, 51.8663, 12.6383, "Wittenberg, Germany", "culture", 10,
         "Augustinian monk Martin Luther challenged papal indulgences in Wittenberg, sparking the Protestant Reformation across Europe.",
         "To finance St. Peter's Basilica in Rome, church agents sold plenary indulgences across Germany, troubling theology professor Martin Luther over salvation by faith.",
         "On October 31, 1517, Luther sent his Ninety-five Theses to Archbishop Albert of Mainz—and by tradition nailed them to Wittenberg's Castle Church door. Rapidly printed in German, his critique went viral.",
         "Luther's defiance fractured Western Christendom into Protestant and Catholic Europe, fueling literacy, vernacular Bibles, and a century of religious wars.",
         "Ninety-five_Theses"),
        ("evt-1519-magellan-circumnavigation", "Magellan-Elcano First Circumnavigation", 1519, 37.3891, -5.9845, "Seville to Spice Islands", "exploration", 10,
         "Ferdinand Magellan launched a Spanish fleet seeking a western passage to the Spice Islands; Juan Sebastián Elcano completed humanity's first circumnavigation.",
         "Blocked from eastern routes by the Treaty of Tordesillas, Portuguese mariner Ferdinand Magellan convinced Spain's Charles I that the Moluccas lay in the Spanish hemisphere.",
         "Sailing from Seville in 1519 with five ships, Magellan discovered the stormy strait at South America's tip and crossed the vast Pacific. Killed in Mactan in 1521, his remaining ship Victoria under Elcano limped home in 1522.",
         "The three-year voyage proved the true scale of the Pacific Ocean and physically demonstrated a single interconnected global ocean.",
         "Magellan_expedition"),
        ("evt-1521-fall-tenochtitlan", "Fall of Tenochtitlan", 1521, 19.4326, -99.1332, "Tenochtitlan, Mexico", "conflict", 10,
         "Hernán Cortés, Indigenous Tlaxcalan allies, and devastating smallpox epidemics toppled the Aztec capital after an 80-day siege.",
         "Landing on the Gulf Coast in 1519, Spanish conquistador Hernán Cortés allied with subject peoples resentful of Aztec tribute, initially entering Tenochtitlan before being driven out during La Noche Triste.",
         "Building brigantines to dominate Lake Texcoco and cutting aqueducts, Cortés's coalition starved and assaulted the shattered city as smallpox decimated Emperor Cuauhtémoc's defenders in August 1521.",
         "Upon the ruins rose New Spain's capital Mexico City, anchoring Spain's American empire and silver-fueled global economy.",
         "Fall_of_Tenochtitlan"),
        ("evt-1526-panipat-mughal", "First Battle of Panipat & Mughal Empire", 1526, 29.3909, 76.9635, "Panipat, Haryana, India", "conflict", 9,
         "Babur employed Ottoman-style field artillery and matchlocks to defeat Ibrahim Lodi, founding the Mughal Empire in India.",
         "Driven from his Central Asian homeland of Fergana and ruling Kabul, Timurid prince Babur saw opportunity in the fractured Delhi Sultanate of Ibrahim Lodi.",
         "At Panipat in April 1526, Babur linked 700 carts with rawhide ropes behind field cannons and wheeling cavalry charges (tulughma), routing Lodi's far larger elephant army.",
         "Babur's dynasty—expanded under Akbar, Jahangir, and Shah Jahan—ruled most of the Indian subcontinent for three centuries, blending Persianate, Turkic, and Indian culture.",
         "First_Battle_of_Panipat"),
        ("evt-1532-fall-inca", "Battle of Cajamarca & Fall of the Inca", 1532, -7.1638, -78.5003, "Cajamarca, Peru", "conflict", 10,
         "Francisco Pizarro's tiny Spanish force ambushed and captured Inca Emperor Atahualpa at Cajamarca, shattering the Inca Empire.",
         "Even before Spaniards reached the Andes, Old World diseases triggered a succession civil war between brothers Huáscar and Atahualpa, leaving Atahualpa victorious yet exposed.",
         "Arriving in November 1532 with 168 men, Pizarro lured Atahualpa's unarmed ceremonial entourage into Cajamarca's plaza, opened fire with cannon and cavalry, and seized the Sapa Inca.",
         "Despite paying a roomful of gold and silver ransom, Atahualpa was executed in 1533, enabling Spain to seize Potosí's silver mines and reshape Andean society.",
         "Battle_of_Cajamarca"),
        ("evt-1543-copernicus", "Copernicus Publishes Heliocentric Theory", 1543, 54.3578, 19.6819, "Frombork, Poland", "science", 10,
         "Nicolaus Copernicus published De revolutionibus orbium coelestium, placing the Sun rather than Earth at the center of the planetary system.",
         "For fourteen centuries Ptolemaic geocentric astronomy required complex epicycles to explain retrograde planetary motion. Canon astronomer Nicolaus Copernicus circulated a Sun-centered sketch decades before printing.",
         "Printed just before his death in May 1543, Copernicus's mathematical treatise proposed Earth rotates daily on its axis and orbits the Sun annually alongside the other planets.",
         "The Copernican Revolution ignited modern astronomy—carried forward by Tycho Brahe, Kepler, Galileo, and Newton—and transformed humanity's cosmic perspective.",
         "De_revolutionibus_orbium_coelestium"),
        ("evt-1556-shaanxi-earthquake", "1556 Shaanxi Earthquake", 1556, 34.5000, 109.7000, "Huaxian, Shaanxi, China", "disaster", 10,
         "The deadliest earthquake in recorded human history struck Ming China's Wei River valley, killing an estimated 830,000 people.",
         "Dense populations along China's Loess Plateau lived in yaodong—artificial cave dwellings carved into soft, vertical loess silt cliffs prone to collapse.",
         "On the morning of January 23, 1556, a magnitude ~8 quake ruptured across Shaanxi and Shanxi, flattening fortified cities, opening fissures, and collapsing loess hillsides within seconds.",
         "Imperial reliefs, tax remissions, and detailed Ming gazetteers documented the catastrophe, prompting early Chinese reflections on seismic construction.",
         "1556_Shaanxi_earthquake"),
        ("evt-1571-lepanto", "Battle of Lepanto", 1571, 38.3000, 21.3000, "Gulf of Patras, Greece", "conflict", 9,
         "The Catholic Holy League's galley fleet defeated the Ottoman Navy off western Greece, checking Ottoman naval dominance in the western Mediterranean.",
         "After Ottoman forces invaded Venetian-held Cyprus in 1570, Pope Pius V forged the Holy League uniting Venice, Spain, Genoa, and the Papal States under Don John of Austria.",
         "On October 7, 1571, over 400 oared galleys clashed in the Gulf of Patras. Six heavy Venetian galleasses bristling with cannon broke the Ottoman line in fierce boarding actions.",
         "Lepanto was the last major naval battle fought primarily by rowing galleys and halted Ottoman expansion westward, though Venice still ceded Cyprus.",
         "Battle_of_Lepanto"),
        ("evt-1588-spanish-armada", "Defeat of the Spanish Armada", 1588, 50.9000, 1.5000, "English Channel & Gravelines", "conflict", 9,
         "Faster English warships and North Sea storms shattered King Philip II's Great Armada, preserving Protestant England and shifting Atlantic naval power.",
         "Angered by English privateering and Elizabeth I's support for Dutch rebels, Philip II dispatched 130 ships under Medina Sidonia to escort Parma's army across the Channel.",
         "Outgunned at long range by English race-built galleons, the Armada anchored off Calais where English fireships scattered its crescent formation before the Battle of Gravelines and Arctic gales around Scotland wrecked dozens of ships.",
         "England avoided invasion, emerging as a maritime power that would soon compete globally in North America and Asia.",
         "Spanish_Armada"),

        # --- 17th Century (1601 - 1700 AD) ---
        ("evt-1600-sekigahara", "Battle of Sekigahara", 1600, 35.3711, 136.4614, "Sekigahara, Gifu, Japan", "conflict", 9,
         "Tokugawa Ieyasu defeated Ishida Mitsunari's Western Army, securing supremacy over Japan and inaugurating 260 years of Edo peace.",
         "Toyotomi Hideyoshi's death in 1598 left a five-year-old heir and a divided council of warlords. Tokugawa Ieyasu built eastern alliances while Ishida Mitsunari rallied western daimyo.",
         "In heavy morning fog on October 21, 1600, over 160,000 samurai clashed in a narrow mountain pass. Crucial defections—led by Kobayakawa Hideaki—crushed the Western flanks within hours.",
         "Appointed shogun in 1603, Ieyasu moved the political capital to Edo (Tokyo), establishing domestic stability, rigid social order, and national seclusion.",
         "Battle_of_Sekigahara"),
        ("evt-1609-galileo-telescope", "Galileo's Telescopic Discoveries", 1609, 45.4064, 11.8768, "Padua, Republic of Venice", "science", 10,
         "Galileo Galilei turned an improved refracting telescope skyward, discovering lunar craters, stars of the Milky Way, and Jupiter's four largest moons.",
         "Hearing reports of Dutch spyglasses in 1609, mathematics professor Galileo ground his own lenses in Padua to reach twentyfold magnification.",
         "Over the winter of 1609–1610, he sketched shadowed mountains on the Moon and tracked four 'Medicean stars' orbiting Jupiter, publishing Sidereus Nuncius in March 1610.",
         "Seeing bodies orbit something other than Earth shattered Aristotelian cosmology and supplied decisive observational backing for Copernican heliocentrism.",
         "Galileo_Galilei"),
        ("evt-1628-harvey-circulation", "Harvey Describes Blood Circulation", 1628, 51.5074, -0.1278, "London, England", "science", 9,
         "Physician William Harvey published De Motu Cordis, proving the heart pumps blood in a continuous closed circuit through the body.",
         "Since Galen in the second century, physicians believed blood was constantly produced in the liver and consumed by tissues without returning.",
         "Combining dissections, valve studies in veins, and quantitative flow calculations in 1628, Harvey proved the heart drives a single unidirectional loop through arteries and back via veins.",
         "Harvey's physiological revolution overturned fifteen centuries of medical dogma and laid the foundation of modern cardiology and experimental biology.",
         "William_Harvey"),
        ("evt-1648-westphalia", "Peace of Westphalia", 1648, 51.9607, 7.6261, "Münster & Osnabrück, Germany", "politics", 10,
         "A series of treaties ended the Thirty Years' War and Eighty Years' War, establishing the modern principle of state sovereignty.",
         "Since 1618, confessional and dynastic conflict had devastated Central Europe, killing up to a third of Germany's population while dragging in France, Spain, and Sweden.",
         "After five years of pioneering multilateral diplomacy in Münster and Osnabrück, delegates signed peace in October 1648, recognizing Dutch and Swiss independence and equal legal status for Calvinism alongside Catholicism and Lutheranism.",
         "The Westphalian system anchored international law on territorial sovereignty and non-interference—concepts that still underpin the United Nations.",
         "Peace_of_Westphalia"),
        ("evt-1653-taj-mahal", "Completion of the Taj Mahal", 1653, 27.1751, 78.0421, "Agra, Mughal India", "culture", 10,
         "Mughal Emperor Shah Jahan completed the ivory-white marble mausoleum for Empress Mumtaz Mahal, creating the crowning jewel of Indo-Islamic architecture.",
         "Devastated when his beloved wife Mumtaz Mahal died during childbirth in 1631, Shah Jahan mobilized 20,000 artisans from India, Persia, and Central Asia under architect Ustad Ahmad Lahori.",
         "Set along the Yamuna River in symmetrical charbagh gardens, the double-domed mausoleum features pietra dura floral inlays of semi-precious stones and balanced minarets.",
         "Completed around 1653, the Taj Mahal stands as an enduring global icon of Mughal artistry and architectural harmony.",
         "Taj_Mahal"),
        ("evt-1687-newton-principia", "Newton Publishes Principia Mathematica", 1687, 52.2053, 0.1218, "Cambridge, England", "science", 10,
         "Isaac Newton unveiled his three laws of motion and universal gravitation, uniting terrestrial mechanics and celestial orbits under universal mathematical laws.",
         "Spurred by a wager among Edmond Halley, Robert Hooke, and Christopher Wren over what force kept planets in elliptical orbits, Newton worked intensely in Cambridge.",
         "Financed by Halley and published in July 1687, the Principia derived Kepler's planetary laws, tides, comets, and projectile motion from inverse-square gravity and geometric calculus.",
         "Principia Mathematica crowned the Scientific Revolution, grounding physics and engineering for over two centuries until Einstein.",
         "Philosophiæ_Naturalis_Principia_Mathematica"),

        # --- 18th Century (1701 - 1800 AD) ---
        ("evt-1755-lisbon-earthquake", "1755 Lisbon Earthquake", 1755, 38.7223, -9.1393, "Lisbon, Portugal", "disaster", 10,
         "A massive Atlantic megathrust quake, tsunami, and firestorm leveled Lisbon on All Saints' Day, sparking Europe's Enlightenment debate on reason and disaster.",
         "Lisbon was one of Europe's wealthiest Atlantic capitals, packed with churches and maritime warehouses funded by Brazilian gold.",
         "On November 1, 1755, three violent shocks tore through the city, followed by a towering tsunami up the Tagus and a five-day firestorm. Minister Pombal swiftly organized sanitation, surveys, and seismic-resistant rebuilding.",
         "Shocking thinkers like Voltaire and Kant, the disaster catalyzed modern seismology, urban planning, and Enlightenment skepticism.",
         "1755_Lisbon_earthquake"),
        ("evt-1769-watt-steam-engine", "Watt's Separate Condenser Steam Engine", 1769, 55.8642, -4.2518, "Glasgow, Scotland", "science", 10,
         "Scottish engineer James Watt patented a separate condenser for steam engines, slashing fuel consumption and powering the Industrial Revolution.",
         "Earlier Newcomen mine pumps wasted enormous coal heating and cooling the main cylinder on every stroke, restricting engines to coalfields.",
         "While repairing a model engine at the University of Glasgow, Watt realized steam could condense in an external chamber while keeping the cylinder continuously hot, later partnering with Matthew Boulton to add rotary motion.",
         "Watt's engine liberated factories, mills, mines, and eventually locomotives from river sites, unleashing fossil-fueled industrial modernity.",
         "Watt_steam_engine"),
        ("evt-1770-cook-australia", "James Cook Charts Eastern Australia", 1770, -34.0000, 151.2300, "Botany Bay, Australia", "exploration", 9,
         "Lieutenant James Cook aboard HMS Endeavour charted New Zealand and Australia's eastern coastline, claiming New South Wales for Britain.",
         "Dispatched by the Royal Society and Admiralty to observe the 1769 Transit of Venus in Tahiti, Cook carried secret orders to search the South Pacific for Terra Australis.",
         "After circumnavigating New Zealand, Endeavour reached southeastern Australia in April 1770, anchoring at Botany Bay where Joseph Banks gathered botanical specimens, before navigating the Great Barrier Reef.",
         "Cook's precise charts ended speculation over a habitable southern continent and led directly to British penal colonization at Sydney in 1788, profoundly impacting Indigenous Australians.",
         "First_voyage_of_James_Cook"),
        ("evt-1776-us-declaration", "United States Declaration of Independence", 1776, 39.9489, -75.1500, "Philadelphia, Pennsylvania", "politics", 10,
         "The Continental Congress adopted Thomas Jefferson's declaration severing the thirteen American colonies from British rule on Enlightenment principles.",
         "Years of imperial taxation disputes, the Boston Tea Party, and armed clashes at Lexington and Bunker Hill pushed colonial delegates toward full separation.",
         "Drafted primarily by Thomas Jefferson with edits from John Adams and Benjamin Franklin, the document was adopted on July 4, 1776 in Philadelphia, proclaiming unalienable rights to life, liberty, and the pursuit of happiness.",
         "The Declaration launched the first modern constitutional republic in the Americas and inspired anti-colonial movements across the globe.",
         "United_States_Declaration_of_Independence"),
        ("evt-1789-french-revolution", "Outbreak of the French Revolution", 1789, 48.8533, 2.3691, "Paris, France", "politics", 10,
         "Parisians stormed the Bastille fortress, toppling royal absolutism and inaugurating the Declaration of the Rights of Man and of the Citizen.",
         "Crushing debt from global wars, poor harvests, and rigid feudal privileges drove King Louis XVI to summon the Estates-General in May 1789, where Third Estate deputies formed the National Assembly.",
         "Fearing royal troops surrounding Paris, crowds seized arms and stormed the medieval Bastille on July 14, 1789, quickly followed by the abolition of feudalism and the Rights of Man.",
         "Though followed by the Reign of Terror and Napoleonic wars, the French Revolution spread nationalism, metric standards, and secular citizenship across Europe.",
         "French_Revolution"),
        ("evt-1791-haitian-revolution", "Outbreak of the Haitian Revolution", 1791, 19.7592, -72.1981, "Cap-Haïtien, Saint-Domingue", "politics", 10,
         "Enslaved Africans in French Saint-Domingue rose in coordinated rebellion, creating the world's first independent Black republic and abolishing slavery.",
         "Saint-Domingue generated immense European sugar and coffee wealth through the brutal enslavement of half a million Africans, creating explosive tension when French Revolutionary ideals reached the island.",
         "Following the Bois Caïman ceremony in August 1791, insurrection swept northern plantations. Under Toussaint Louverture and Jean-Jacques Dessalines, insurgents defeated French, Spanish, and British armies to proclaim Haiti in 1804.",
         "Haiti's triumph shattered myths of racial hierarchy, prompted France's Louisiana Purchase sale, and inspired abolitionists everywhere.",
         "Haitian_Revolution"),
        ("evt-1796-jenner-vaccine", "Edward Jenner's Smallpox Vaccine", 1796, 51.6908, -2.4567, "Berkeley, Gloucestershire, England", "science", 10,
         "Country doctor Edward Jenner demonstrated that cowpox inoculation safely protected humans against deadly smallpox, founding immunology.",
         "Smallpox killed hundreds of thousands annually and scarred survivors; risky variolation with live smallpox could still trigger fatal outbreaks.",
         "In May 1796, Jenner inoculated eight-year-old James Phipps with matter from milkmaid Sarah Nelmes's cowpox lesion and later showed Phipps completely resisted live smallpox exposure.",
         "Jenner's vaccination method spread worldwide within a decade, culminating in the global eradication of smallpox in 1980.",
         "Edward_Jenner"),
        ("evt-1799-rosetta-stone", "Discovery of the Rosetta Stone", 1799, 31.4044, 30.4164, "Rashid (Rosetta), Egypt", "culture", 9,
         "French soldiers unearthed a trilingual Ptolemaic stele near Rosetta, providing the crucial key to deciphering ancient Egyptian hieroglyphs.",
         "Knowledge of how to read Egyptian hieroglyphs had vanished after the fourth century AD, leaving three millennia of pharaonic inscriptions mute.",
         "While fortifying Fort Julien in July 1799 during Napoleon's Egyptian campaign, Pierre-François Bouchard spotted a dark granodiorite slab bearing identical 196 BC royal decrees in hieroglyphic, Demotic, and Ancient Greek.",
         "Using the Greek text and cartouche names, Jean-François Champollion cracked the hieroglyphic system in 1822, founding modern Egyptology.",
         "Rosetta_Stone"),

        # --- 19th Century (1801 - 1900 AD) ---
        ("evt-1815-waterloo", "Battle of Waterloo", 1815, 50.6801, 4.4121, "Waterloo, Belgium", "conflict", 10,
         "Allied British-led forces under Wellington and Prussians under Blücher decisively defeated Napoleon Bonaparte, ending the Napoleonic Wars.",
         "Having escaped exile on Elba in early 1815, Napoleon regained France and marched rapidly into Belgium to split Anglo-Allied and Prussian armies before Austria and Russia arrived.",
         "On rain-soaked slopes near Waterloo on June 18, 1815, Wellington's squares withstood fierce French cavalry and Imperial Guard assaults until Blücher's Prussians broke Napoleon's right flank at dusk.",
         "Napoleon abdicated days later and was exiled to Saint Helena, ushering in the Congress of Vienna balance of power in Europe.",
         "Battle_of_Waterloo"),
        ("evt-1815-tambora", "1815 Eruption of Mount Tambora", 1815, -8.2500, 118.0000, "Sumbawa, Indonesia", "disaster", 10,
         "The largest volcanic eruption in recorded history blew away Mount Tambora's summit, killing tens of thousands and causing 1816's 'Year Without a Summer.'",
         "After centuries of dormancy on Sumbawa island in the Dutch East Indies, Tambora began rumbling in 1812 before building colossal subterranean pressure.",
         "In April 1815, a VEI-7 paroxysm sent pyroclastic flows into the sea, lowered the mountain by 1,400 meters, and darkened skies across Indonesia for days while stratospheric sulfates circled Earth.",
         "Global temperatures plunged in 1816, triggering snow in June across New England, crop failures in Europe and China, and even inspiring Mary Shelley's Frankenstein.",
         "1815_eruption_of_Mount_Tambora"),
        ("evt-1844-telegraph", "First Public Telegraph Transmission", 1844, 38.8898, -77.0091, "Washington, D.C. to Baltimore", "science", 9,
         "Samuel Morse tapped 'What hath God wrought' from the U.S. Capitol to Baltimore, inaugurating instantaneous long-distance electric communication.",
         "Earlier optical semaphores failed at night or in fog; pioneers like Gauss, Wheatstone, and Morse raced to harness electromagnetism over copper wires.",
         "Funded by a $30,000 congressional grant, Morse and Alfred Vail strung lines along the B&O Railroad and transmitted the famous biblical message on May 24, 1844.",
         "Within decades, overland telegraphs and transatlantic cables decoupled communication speed from human travel for the first time in history.",
         "Electrical_telegraph"),
        ("evt-1848-revolutions", "Revolutions of 1848", 1848, 48.2082, 16.3738, "Vienna, Paris & Europe", "politics", 9,
         "A wave of democratic, liberal, and nationalist uprisings swept more than fifty countries across Europe in the 'Springtime of the Peoples.'",
         "Widespread industrial hardship, the 1845–1847 potato and grain blights, censorship, and suppressed national aspirations created explosive pressure across conservative European monarchies.",
         "Beginning in Sicily and Paris in early 1848, barricades toppled France's July Monarchy and forced Metternich from Vienna, sparking constitutional assemblies across Italy, Germany, and Hungary before conservative armies crushed most revolts.",
         "Though short-term reaction returned, 1848 ended serfdom in Central Europe and set the agenda for Italian and German unification and universal suffrage.",
         "Revolutions_of_1848"),
        ("evt-1850-taiping-rebellion", "Outbreak of the Taiping Rebellion", 1850, 23.4333, 110.2000, "Jintian, Guangxi, China", "conflict", 9,
         "Hong Xiuquan launched a vast millenarian uprising against the Qing dynasty that grew into the bloodiest civil war of the nineteenth century.",
         "Humiliated by the Opium War and impoverished by famine and corruption, southern China proved fertile ground for Hong Xiuquan, who claimed to be Jesus's younger brother preaching egalitarian land reform.",
         "Rising in Guangxi in late 1850, Taiping armies surged north to capture Nanjing in 1853, establishing the Taiping Heavenly Kingdom and holding rich Yangtze provinces for over a decade before Qing and Western-backed armies prevailed in 1864.",
         "Costing 20 to 30 million lives, the conflict permanently decentralized Qing military power toward regional Chinese governors.",
         "Taiping_Rebellion"),
        ("evt-1859-origin-of-species", "Darwin Publishes On the Origin of Species", 1859, 51.3311, 0.0531, "Down House / London, England", "science", 10,
         "Charles Darwin published his theory of evolution by natural selection, unifying the life sciences with an evidence-backed mechanism for biodiversity.",
         "Drawing on specimens gathered during his five-year HMS Beagle voyage—especially Galápagos finches—and two decades of careful breeding experiments, Darwin hesitated until Alfred Russel Wallace reached similar insights.",
         "Released on November 24, 1859, the first printing of 1,250 copies sold out immediately as Darwin argued that all species descend with modification from common ancestors through differential survival.",
         "Combined later with Mendelian genetics, Darwinian evolution became the foundational unifying framework of modern biology, ecology, and medicine.",
         "On_the_Origin_of_Species"),
        ("evt-1868-meiji-restoration", "The Meiji Restoration", 1868, 35.0116, 135.7681, "Kyoto & Tokyo, Japan", "politics", 10,
         "Reformist samurai ended the Tokugawa Shogunate and restored imperial rule under Emperor Meiji, launching Japan's rapid industrialization.",
         "Western gunboat diplomacy—beginning with Commodore Perry in 1853—exposed Japan's vulnerability to unequal treaties and sparked intense debate over modernization.",
         "In January 1868, allied Chōshū and Satsuma domains proclaimed imperial restoration, defeated shogunal loyalists in the Boshin War, moved the capital to Tokyo, and abolished feudal domains.",
         "Within a single generation Japan built railways, compulsory schools, a constitution, and heavy industry, becoming the first non-Western industrialized great power.",
         "Meiji_Restoration"),
        ("evt-1869-suez-canal", "Opening of the Suez Canal", 1869, 30.5852, 32.2654, "Suez & Ismailia, Egypt", "exploration", 9,
         "Ferdinand de Lesseps and hundreds of thousands of Egyptian laborers cut a sea-level canal linking the Mediterranean and Red Seas.",
         "For centuries ships sailing between Europe and Asia had to round Africa's Cape of Good Hope, motivating plans since antiquity to link the Nile or Mediterranean with the Red Sea.",
         "After ten years of grueling excavation across desert and salt lakes, a grand international flotilla led by Empress Eugénie's yacht traversed the 164-kilometer waterway in November 1869.",
         "Cutting the London-to-Mumbai voyage by over 7,000 kilometers, the Suez Canal transformed global maritime trade and turned Egypt into a focal point of imperial geopolitics.",
         "Suez_Canal"),
        ("evt-1883-krakatoa", "1883 Eruption of Krakatoa", 1883, -6.1021, 105.4230, "Sunda Strait, Indonesia", "disaster", 10,
         "The volcanic island of Krakatoa exploded in the Sunda Strait, generating the loudest sound in modern history and deadly 30-meter tsunamis.",
         "Located between Java and Sumatra, Krakatoa awakened in May 1883 with months of steam plumes before seawater entered its fracturing magma chamber.",
         "On August 27, 1883, four colossal blasts shattered two-thirds of the island; pressure waves circled the globe seven times, acoustics were heard nearly 5,000 kilometers away, and tsunamis killed over 36,000 people.",
         "High-altitude volcanic dust turned sunsets crimson worldwide for years, while undersea telegraph cables enabled news of the disaster to circle Earth within hours.",
         "1883_eruption_of_Krakatoa"),
        ("evt-1884-berlin-conference", "The Berlin Conference", 1884, 52.5163, 13.3777, "Berlin, Germany", "politics", 9,
         "Fourteen European powers and the United States met in Berlin without a single African representative to regulate the colonial partition of Africa.",
         "By the 1880s, Belgium's King Leopold II, France, Britain, and Germany raced to claim territories in the Congo basin and across Africa, risking European war.",
         "Hosted by Chancellor Otto von Bismarck from November 1884 to February 1885, the conference established 'effective occupation' rules for claiming coastal and interior lands and recognized Leopold's Congo Free State.",
         "Accelerating the Scramble for Africa, the conference drew arbitrary colonial borders that divided ethnic communities and still shape African geopolitics today.",
         "Berlin_Conference"),
        ("evt-1896-battle-adwa", "Battle of Adwa", 1896, 14.1667, 38.9000, "Adwa, Tigray, Ethiopia", "conflict", 10,
         "Emperor Menelik II and Empress Taytu Betul's Ethiopian army decisively defeated Italian colonial forces, securing Ethiopian sovereignty.",
         "Disputing the bilingual Treaty of Wuchale—whose Italian text claimed an Italian protectorate over Ethiopia—Menelik II mobilized over 100,000 soldiers equipped with modern rifles and artillery.",
         "When Italian General Oreste Baratieri launched an ill-coordinated night advance through rugged mountain passes on March 1, 1896, Ethiopian columns encircled and destroyed each brigade piecemeal.",
         "Adwa became the premier symbol of African resistance to European imperialism, forcing Italy to recognize Ethiopia's independence and inspiring Pan-Africanism worldwide.",
         "Battle_of_Adwa"),

        # --- 20th Century (1901 - 2000 AD) ---
        ("evt-1903-wright-flyer", "First Powered Flight by the Wright Brothers", 1903, 36.0176, -75.6678, "Kitty Hawk, North Carolina", "science", 10,
         "Orville and Wilbur Wright achieved the first sustained, controlled, powered heavier-than-air flights on the sandy dunes of Kitty Hawk.",
         "Drawing on wind-tunnel tests in Dayton, Ohio, bicycle mechanics Orville and Wilbur Wright solved three-axis aerodynamic control through wing-warping and a movable rudder.",
         "On December 17, 1903, Orville piloted the Wright Flyer for 12 seconds and 120 feet into a freezing headwind; by the fourth flight that morning Wilbur covered 852 feet in 59 seconds.",
         "Within sixty-six years, powered flight evolved from fragile spruce-and-muslin biplanes to supersonic jets and crewed Moon landings.",
         "Wright_brothers"),
        ("evt-1911-xinhai-revolution", "Xinhai Revolution", 1911, 30.5450, 114.3050, "Wuchang (Wuhan), China", "politics", 9,
         "An uprising in Wuchang sparked a nationwide revolution that overthrew the Qing dynasty and ended over two millennia of Chinese imperial rule.",
         "Decades of foreign concessions, failed reforms, and Sun Yat-sen's Tongmenghui revolutionary agitation undermined Manchu Qing legitimacy.",
         "When an accidental bomb explosion forced mutinous New Army soldiers in Wuchang to rise on October 10, 1911, province after province declared independence, leading to the Republic of China in 1912.",
         "Though followed by warlord fragmentation, the Xinhai Revolution ended China's dynastic cycle and launched its modern republican era.",
         "1911_Revolution"),
        ("evt-1911-amundsen-south-pole", "Amundsen Reaches the South Pole", 1911, -84.5000, 0.0001, "Polar Plateau (South Pole), Antarctica", "exploration", 9,
         "Norwegian explorer Roald Amundsen and four companions became the first humans to reach the Geographic South Pole, beating Robert Falcon Scott by a month.",
         "Originally planning an Arctic expedition, Amundsen secretly pivoted south in 1910 upon hearing claims of North Pole conquest, setting up camp closer to the pole on the Bay of Whales.",
         "Relying on expert skiing, Greenland sled dogs, and careful supply depots, Amundsen's five-man team reached 90° South on December 14, 1911, raising the Norwegian flag before returning safely.",
         "Scott's tragic British team arrived 34 days later and perished on the return trek, immortalizing the Heroic Age of Antarctic Exploration.",
         "Amundsen's_South_Pole_expedition"),
        ("evt-1914-ww1-outbreak", "Outbreak of World War I", 1914, 43.8576, 18.4289, "Sarajevo, Bosnia", "conflict", 10,
         "The assassination of Archduke Franz Ferdinand triggered a chain of alliances that plunged Europe and global empires into World War I.",
         "Tangled military alliances, arms races, and Balkan nationalism had turned Europe into a powder keg by the summer of 1914.",
         "On June 28, 1914, Bosnian Serb nationalist Gavrilo Princip shot Austria-Hungary's heir Franz Ferdinand in Sarajevo. Within five weeks, Austria-Hungary, Russia, Germany, France, and Britain declared war.",
         "Four years of industrialized trench warfare killed ~20 million people, toppled four empires, redrew the Middle East, and set the stage for World War II.",
         "World_War_I"),
        ("evt-1917-october-revolution", "Russian October Revolution", 1917, 59.9343, 30.3351, "Petrograd (Saint Petersburg), Russia", "politics", 10,
         "Vladimir Lenin's Bolsheviks overthrew Russia's Provisional Government in Petrograd, establishing the world's first socialist state.",
         "Exhausted by World War I casualties and food shortages, Russians had already ousted Tsar Nicholas II in February 1917, leaving a fragile Provisional Government sharing power with workers' soviets.",
         "On November 7, 1917 (October 25 Old Style), Red Guards stormed the Winter Palace and seized telegraph hubs, proclaiming Soviet power and promising 'Peace, Land, and Bread.'",
         "Following a brutal civil war, the Bolsheviks founded the Soviet Union in 1922, shaping global Cold War geopolitics for the next seventy years.",
         "October_Revolution"),
        ("evt-1918-spanish-flu", "1918 Influenza Pandemic", 1918, 39.0742, -96.7717, "Camp Funston, Kansas & Worldwide", "disaster", 10,
         "An unusually lethal H1N1 influenza pandemic swept the war-weary globe in three waves, infecting a third of humanity and killing ~50 million people.",
         "Wartime troop movements across crowded rail hubs, trenches, and ocean liners created ideal conditions for viral mutation and rapid global transmission in 1918.",
         "Unlike seasonal flu, the autumn 1918 wave struck healthy young adults with violent immune responses and pneumonia across North America, Europe, India, Africa, and Pacific islands.",
         "Claiming far more lives than World War I combat, the pandemic reshaped public health surveillance, epidemiology, and healthcare systems.",
         "Spanish_flu"),
        ("evt-1928-penicillin", "Fleming Discovers Penicillin", 1928, 51.5174, -0.1743, "St Mary's Hospital, London", "science", 10,
         "Bacteriologist Alexander Fleming noticed mold inhibiting bacteria on a neglected Petri dish, ushering in the age of antibiotics.",
         "Prior to antibiotics, minor scratches, strep throat, or battlefield wounds routinely developed fatal bacterial sepsis.",
         "Returning from holiday in September 1928, Fleming spotted a Penicillium notatum mold colony dissolving surrounding Staphylococcus bacteria and isolated the active 'mold juice' he named penicillin.",
         "Mass-produced during World War II by Howard Florey, Ernst Chain, and American labs, penicillin saved hundreds of millions of lives and doubled modern surgical safety.",
         "Penicillin"),
        ("evt-1944-d-day", "D-Day Normandy Landings", 1944, 49.3697, -0.8711, "Normandy Coast, France", "conflict", 10,
         "Allied forces launched history's largest amphibious invasion across five Normandy beaches, opening the decisive Western Front against Nazi Germany.",
         "After years of Soviet pleas for a second front in Western Europe, General Dwight D. Eisenhower assembled over 150,000 Allied troops, 5,000 ships, and 11,000 aircraft in southern England.",
         "Through treacherous weather on June 6, 1944, airborne divisions dropped behind coastal defenses while British, Canadian, and American soldiers stormed Utah, Omaha, Gold, Juno, and Sword beaches.",
         "Breaking out of Normandy two months later, Allied armies liberated Paris and advanced into Germany from the west alongside Soviet forces from the east.",
         "Normandy_landings"),
        ("evt-1945-hiroshima", "Atomic Bombing of Hiroshima & End of WWII", 1945, 34.3955, 132.4536, "Hiroshima, Japan", "conflict", 10,
         "The United States dropped the first nuclear weapon used in warfare on Hiroshima, followed by Nagasaki, hastening Japan's surrender and opening the Atomic Age.",
         "Developed by the secret Manhattan Project, nuclear weapons emerged as Allied planners weighed heavy casualties in a projected invasion of the Japanese home islands.",
         "On August 6, 1945, the B-29 Enola Gay detonated 'Little Boy' over Hiroshima, obliterating the city center and killing over 70,000 instantly, with tens of thousands more dying from radiation; Nagasaki was bombed three days later.",
         "Emperor Hirohito announced surrender on August 15, ending World War II while confronting humanity with the existential threat of nuclear proliferation.",
         "Atomic_bombings_of_Hiroshima_and_Nagasaki"),
        ("evt-1945-united-nations", "Founding of the United Nations", 1945, 37.7793, -122.4193, "San Francisco, California", "politics", 10,
         "Delegates from fifty nations signed the UN Charter in San Francisco, creating a global organization to prevent future world wars and defend human rights.",
         "With the League of Nations discredited by its failure to stop 1930s aggression, Allied leaders drafted a stronger collective security framework at Dumbarton Oaks and Yalta.",
         "Gathering in San Francisco from April to June 1945, delegates established the General Assembly, Security Council, International Court of Justice, and Secretariat before the Charter took effect on October 24.",
         "Despite Cold War vetoes, the UN coordinated decolonization, peacekeeping, WHO disease eradication, and the Universal Declaration of Human Rights.",
         "United_Nations"),
        ("evt-1947-indian-independence", "Independence of India and Partition", 1947, 28.6139, 77.2090, "New Delhi, India", "politics", 10,
         "British colonial rule in the Indian subcontinent ended with the birth of independent India and Pakistan amid massive partition displacement.",
         "Decades of mass nonviolent resistance led by Mahatma Gandhi, Jawaharlal Nehru, and the Indian National Congress—alongside Muhammad Ali Jinnah's push for a Muslim homeland—rendered British rule untenable after WWII.",
         "At midnight on August 14–15, 1947, Pakistan and India became sovereign nations. Hastily drawn Radcliffe boundaries triggered one of history's largest migrations and tragic communal violence.",
         "Indian independence ignited the rapid wave of post-war decolonization across Asia and Africa, birthing the world's largest democracy.",
         "Indian_independence_movement"),
        ("evt-1953-dna-structure", "Discovery of the DNA Double Helix", 1953, 52.2033, 0.1189, "Cavendish Laboratory, Cambridge", "science", 10,
         "James Watson and Francis Crick—drawing on Rosalind Franklin and Maurice Wilkins's X-ray diffraction data—elucidated the double-helix structure of DNA.",
         "Once Avery proved DNA carried hereditary information, rival teams at Cambridge and King's College London raced to deduce its three-dimensional molecular architecture.",
         "Building on Franklin's crisp Photo 51 diffraction image and Chargaff's base-pairing ratios, Watson and Crick modeled two antiparallel sugar-phosphate strands linked by complementary A-T and G-C rungs in April 1953.",
         "Revealing immediately how genetic information copies itself, the double helix launched molecular biology, biotechnology, and genomic medicine.",
         "DNA"),
        ("evt-1957-sputnik-1", "Launch of Sputnik 1", 1957, 45.9203, 63.3422, "Baikonur Cosmodrome, Kazakhstan", "science", 10,
         "The Soviet Union placed the first artificial Earth satellite into orbit, inaugurating the Space Age and the Cold War Space Race.",
         "Led by chief designer Sergei Korolev, Soviet engineers adapted the R-7 intercontinental ballistic missile to loft a polished metal sphere equipped with radio transmitters.",
         "Lifting off from Baikonur on October 4, 1957, Sputnik 1 orbited Earth every 96 minutes, broadcasting steady radio 'beeps' audible to amateur operators worldwide for twenty-one days.",
         "Sputnik stunned the West, spurred the creation of NASA, and birthed satellite telecommunications, GPS, and Earth observation.",
         "Sputnik_1"),
        ("evt-1969-apollo-11", "Apollo 11 Moon Landing", 1969, 28.5729, -80.6490, "Kennedy Space Center, Florida", "exploration", 10,
         "NASA's Apollo 11 mission carried Neil Armstrong, Buzz Aldrin, and Michael Collins to the Moon, achieving humanity's first footsteps on another world.",
         "Responding to Soviet space firsts and President Kennedy's 1961 pledge to land astronauts on the Moon within the decade, over 400,000 engineers built the Saturn V rocket and Apollo spacecraft.",
         "Launching from Cape Kennedy on July 16, 1969, the lunar module Eagle touched down on the Sea of Tranquility four days later as Armstrong proclaimed 'one giant leap for mankind' before 650 million TV viewers.",
         "Apollo 11 returned lunar samples that revealed the Moon's origin and forever expanded human horizons beyond Earth.",
         "Apollo_11"),
        ("evt-1986-chernobyl", "Chernobyl Nuclear Disaster", 1986, 51.3890, 30.0990, "Pripyat, Soviet Ukraine", "disaster", 10,
         "An explosion and graphite fire at Reactor 4 of the Chernobyl Nuclear Power Plant released massive radioactive fallout across Europe.",
         "During an overdue safety test in April 1986, design flaws in the Soviet RBMK-1000 reactor combined with disabled safety systems at dangerously low power.",
         "Power surged uncontrollably on April 26, blowing off the 1,000-ton reactor lid and spewing radioactive isotopes northward until helicopters dropped sand, boron, and lead and liquidators built a concrete sarcophagus.",
         "Prompting the evacuation of Pripyat and a 30-km exclusion zone, Chernobyl eroded faith in Soviet secrecy and transformed global nuclear safety standards.",
         "Chernobyl_disaster"),
        ("evt-1989-berlin-wall", "Fall of the Berlin Wall", 1989, 52.5163, 13.3777, "Berlin, Germany", "politics", 10,
         "Jubilant Berliners climbed and dismantled the concrete barrier dividing East and West Berlin, heralding German reunification and the end of the Cold War.",
         "By autumn 1989, Gorbachev's reforms, Poland's Solidarity triumph, and Hungary's border opening triggered mass demonstrations across East Germany.",
         "When a confused official announced immediate border crossings at a live press conference on November 9, 1989, tens of thousands thronged checkpoints until overwhelmed guards opened the gates.",
         "Germany formally reunified in October 1990, and within two years the Soviet Union dissolved, ending forty-five years of Cold War division.",
         "Fall_of_the_Berlin_Wall"),
        ("evt-1989-world-wide-web", "Invention of the World Wide Web", 1989, 46.2330, 6.0557, "CERN, Geneva, Switzerland", "science", 10,
         "British computer scientist Tim Berners-Lee proposed a global hypertext information system at CERN, giving birth to the World Wide Web.",
         "With thousands of physicists collaborating across incompatible computer systems at CERN, valuable experimental data and documentation were constantly lost.",
         "In March 1989, Berners-Lee submitted 'Information Management: A Proposal,' soon creating HTTP, HTML, URLs, and the first web browser and server—and crucially releasing the Web royalty-free in 1993.",
         "The World Wide Web transformed commerce, science, journalism, education, and human social connection across the planet.",
         "World_Wide_Web"),
        ("evt-1994-end-of-apartheid", "End of Apartheid & Election of Nelson Mandela", 1994, -25.7461, 28.1881, "Pretoria, South Africa", "politics", 10,
         "South Africa held its first fully multiracial democratic election, electing former prisoner Nelson Mandela as president and dismantling white-minority Apartheid.",
         "Facing decades of anti-apartheid resistance, international sanctions, and economic strain, President F. W. de Klerk unbanned the ANC and released Nelson Mandela in 1990.",
         "Over four historic days in April 1994, millions of South Africans queued peacefully to cast their first equal ballots, giving the African National Congress a decisive victory and inaugurating Mandela in Pretoria.",
         "Guided by the Truth and Reconciliation Commission, South Africa modeled a peaceful transition from institutionalized racial segregation to constitutional democracy.",
         "1994_South_African_general_election"),

        # --- 21st Century (2001 - 2026 AD) ---
        ("evt-2001-911-attacks", "September 11 Attacks", 2001, 40.7115, -74.0134, "New York City & Washington, D.C.", "conflict", 10,
         "Al-Qaeda hijackers crashed commercial airliners into New York's World Trade Center and the Pentagon, killing nearly 3,000 people and reshaping global security.",
         "Operating from Taliban-ruled Afghanistan, Osama bin Laden's al-Qaeda network plotted coordinated strikes against American financial, military, and political symbols.",
         "On the clear morning of September 11, 2001, four jets were hijacked; two toppled the Twin Towers, one struck the Pentagon, and passengers aboard Flight 93 forced a crash in Pennsylvania.",
         "The attacks triggered the U.S.-led invasions of Afghanistan and Iraq, sweeping surveillance and aviation security reforms, and two decades of global counterterrorism.",
         "September_11_attacks"),
        ("evt-2003-human-genome", "Completion of the Human Genome Project", 2003, 39.0001, -77.1043, "Bethesda, Maryland & Global Consortium", "science", 10,
         "An international public consortium completed the reference sequence of the human genome, mapping roughly three billion DNA base pairs.",
         "Launched in 1990 under James Watson and later Francis Collins, the publicly funded effort raced alongside Craig Venter's private shotgun-sequencing venture to decode human heredity.",
         "Announced complete in April 2003—fifty years to the month after Watson and Crick's DNA paper—the project placed the entire human blueprint into open public databases.",
         "Genomic sequencing revolutionized oncology, rare disease diagnostics, evolutionary anthropology, and targeted therapeutics.",
         "Human_Genome_Project"),
        ("evt-2004-indian-ocean-tsunami", "2004 Indian Ocean Earthquake & Tsunami", 2004, 3.3160, 95.8540, "Aceh, Sumatra, Indonesia", "disaster", 10,
         "A magnitude 9.1–9.3 megathrust earthquake off Sumatra unleashed ocean-wide tsunamis that claimed over 227,000 lives across fourteen nations.",
         "Along the Sunda Trench, centuries of tectonic strain locked the Indo-Australian plate beneath the Burma microplate without modern tsunami warning buoys in the Indian Ocean.",
         "On December 26, 2004, a 1,300-kilometer fault rupture lifted the seafloor and drove waves up to 30 meters high onto Banda Aceh, Sri Lanka, India, Thailand, and East Africa.",
         "The tragedy prompted a global humanitarian mobilization and led UNESCO to build the Indian Ocean Tsunami Warning System.",
         "2004_Indian_Ocean_earthquake_and_tsunami"),
        ("evt-2011-tohoku-fukushima", "2011 Tōhoku Earthquake & Fukushima Crisis", 2011, 38.2970, 142.3730, "Tōhoku & Fukushima, Japan", "disaster", 9,
         "A magnitude 9.0 undersea earthquake off northeastern Japan generated towering tsunamis that devastated coastal towns and crippled the Fukushima Daiichi nuclear plant.",
         "Japan sits atop four converging tectonic plates and maintained the world's most advanced earthquake warning networks and coastal seawalls.",
         "On March 11, 2011, waves overtopping seawalls swept miles inland across Miyagi and Iwate, flooding backup diesel generators at Fukushima Daiichi and causing three reactor meltdowns.",
         "Nearly 20,000 perished or vanished, prompting Germany and other nations to re-evaluate nuclear energy while Japan overhauled disaster resilience.",
         "2011_Tōhoku_earthquake_and_tsunami"),
        ("evt-2012-higgs-boson", "Discovery of the Higgs Boson", 2012, 46.2330, 6.0557, "CERN, Geneva, Switzerland", "science", 9,
         "Physicists at CERN's Large Hadron Collider confirmed a new boson matching the long-sought Higgs field particle that gives elementary particles mass.",
         "Proposed independently in 1964 by Peter Higgs, François Englert, and others, the Higgs boson remained the last missing piece of the Standard Model of particle physics for nearly fifty years.",
         "Smashing protons at unprecedented energies inside the 27-kilometer underground ring, both the ATLAS and CMS collaborations announced a 5-sigma discovery on July 4, 2012.",
         "The breakthrough earned the 2013 Nobel Prize in Physics and opened precision studies into the vacuum stability and early universe.",
         "Higgs_boson"),
        ("evt-2015-gravitational-waves", "First Detection of Gravitational Waves", 2015, 30.5629, -90.7742, "LIGO Livingston & Hanford, USA", "science", 10,
         "Laser interferometers at LIGO detected ripples in spacetime from two colliding black holes, confirming Albert Einstein's century-old prediction.",
         "In 1916 Einstein predicted accelerating masses radiate tiny spacetime distortions, yet measuring shifts smaller than a thousandth of a proton's width seemed impossible for decades.",
         "On September 14, 2015, twin four-kilometer L-shaped detectors in Louisiana and Washington recorded an identical 'chirp' from two black holes merging 1.3 billion light-years away.",
         "Announced in February 2016, LIGO inaugurated gravitational-wave astronomy, allowing scientists to hear cosmic collisions invisible to light.",
         "First_observation_of_gravitational_waves"),
        ("evt-2015-paris-agreement", "Adoption of the Paris Climate Agreement", 2015, 48.9383, 2.4358, "Le Bourget, Paris, France", "politics", 9,
         "196 parties at COP21 adopted the legally binding Paris Agreement, pledging to limit global warming well below 2°C above pre-industrial levels.",
         "Following the disappointing 2009 Copenhagen summit, diplomats sought a universal bottom-up climate treaty combining national pledges with transparent global stocktakes.",
         "After intense round-the-clock negotiations in Paris on December 12, 2015, nations agreed to pursue a 1.5°C warming cap and mobilize climate finance for vulnerable states.",
         "The Paris Agreement became the central multilateral framework driving renewable energy transitions, net-zero targets, and climate diplomacy.",
         "Paris_Agreement"),
        ("evt-2019-covid19-pandemic", "Emergence of the COVID-19 Pandemic", 2019, 30.5928, 114.3055, "Wuhan, China & Worldwide", "disaster", 10,
         "A novel coronavirus (SARS-CoV-2) emerged in late 2019 and rapidly triggered a global pandemic, disrupting societies and accelerating mRNA vaccine science.",
         "Increasing global urbanization, wildlife interfaces, and dense air travel networks made rapid planetary spread of respiratory pathogens an acute twenty-first-century risk.",
         "First identified in Wuhan in December 2019, COVID-19 spread across every continent within months, prompting worldwide lockdowns, remote work shifts, and unprecedented international vaccine development within one year.",
         "Causing millions of excess deaths and historic economic shocks, the pandemic permanently transformed public health, mRNA medicine, and digital society.",
         "COVID-19_pandemic"),
        ("evt-2021-jwst-launch", "Launch of the James Webb Space Telescope", 2021, 5.2360, -52.7686, "Kourou, French Guiana", "exploration", 10,
         "An Ariane 5 rocket lofted the gold-mirrored James Webb Space Telescope toward the Sun-Earth L2 point to peer back at the universe's first galaxies.",
         "Conceived as the infrared successor to Hubble, JWST required over two decades of engineering at NASA, ESA, and CSA to fold a 6.5-meter segmented mirror inside a rocket fairing.",
         "Launching flawlessly on December 25, 2021 from French Guiana, the observatory executed over 300 delicate unfolding steps in deep space before delivering razor-sharp deep-field images in July 2022.",
         "Webb has revolutionized astrophysics by detecting the earliest galaxies after the Big Bang and analyzing exoplanet atmospheres.",
         "James_Webb_Space_Telescope"),
        ("evt-2022-ukraine-invasion", "Russian Invasion of Ukraine", 2022, 50.4501, 30.5234, "Kyiv & Eastern Ukraine", "conflict", 9,
         "Russia launched a full-scale invasion of Ukraine, sparking Europe's largest conventional land war since 1945 and realigning global geopolitics.",
         "Following Ukraine's 2014 Maidan revolution and Russia's annexation of Crimea, Moscow amassed forces along Ukrainian borders before ordering a multi-front offensive.",
         "On February 24, 2022, missile strikes and armored columns targeted Kyiv, Kharkiv, and southern Ukraine; fierce Ukrainian resistance repelled the northern assault and turned the east into an intense drone-and-artillery war.",
         "The war triggered sweeping sanctions, expanded NATO to Finland and Sweden, disrupted global grain and energy flows, and reshaped twenty-first-century warfare.",
         "Russian_invasion_of_Ukraine"),
    ]

    # Add ~40 more curated milestones spanning Oceania, Africa, Americas, Asia, and Middle East
    # to ensure rich geographic, temporal, and category balance across all 21 centuries.
    extra = [
        ("evt-0107-trajan-dacia", "Trajan's Column & Conquest of Dacia", 106, 45.6200, 23.1600, "Sarmizegetusa, Dacia (Romania)", "conflict", 8,
         "Roman legions stormed the Dacian capital Sarmizegetusa, annexing gold-rich Dacia north of the Danube.",
         "Dacian King Decebalus had inflicted humiliating terms on Rome under Domitian, prompting Emperor Trajan to launch two massive Danube campaigns.",
         "Crossing Apollodorus's stone bridge over the Danube, Roman forces besieged Sarmizegetusa in 106 AD; Decebalus took his life rather than surrender.",
         "Dacian gold funded Trajan's Forum in Rome, and Latin took enduring root in the region that became Romania.",
         "Trajan's_Dacian_Wars"),
        ("evt-0250-teotihuacan-pyramid", "Peak Construction at Teotihuacan", 250, 19.6925, -98.8438, "Teotihuacan, Basin of Mexico", "culture", 9,
         "The Mesoamerican metropolis of Teotihuacan completed its monumental Pyramids of the Sun and Moon along the Avenue of the Dead.",
         "Benefiting from rich obsidian deposits and volcanic valleys northeast of Lake Texcoco, Teotihuacan absorbed regional populations into a gridded urban center.",
         "By the third century AD, the multi-ethnic city housed over 100,000 residents across apartment compounds, influencing Maya rulers as far away as Tikal.",
         "Centuries later, Aztecs revered the ruined city as the birthplace of the gods and modeled their own sacred architecture upon it.",
         "Teotihuacan"),
        ("evt-0301-armenia-christianity", "Armenia Adopts Christianity", 301, 40.1619, 44.2911, "Vagharshapat, Armenia", "culture", 9,
         "King Tiridates III proclaimed Christianity the state religion of Armenia under Gregory the Illuminator, making Armenia the first Christian nation.",
         "Wedged between Roman and Sasanian spheres, Armenia experienced early apostolic missions alongside fierce Zoroastrian-pagan traditions.",
         "Traditionally dated to 301 AD, Gregory emerged from years of imprisonment to heal and baptize Tiridates III, establishing Etchmiadzin Cathedral.",
         "Armenian Christianity—soon paired with Mesrop Mashtots's alphabet in 405 AD—forged a resilient national identity across centuries of conquest.",
         "Armenian_Apostolic_Church"),
        ("evt-0450-chichen-itza", "Early Maya Settlement at Chichen Itza", 455, 20.6843, -88.5678, "Chichen Itza, Yucatán, Mexico", "culture", 8,
         "Maya builders established early ceremonial complexes around sacred cenotes at Chichen Itza in the northern Yucatán lowlands.",
         "Lacking surface rivers, northern Yucatán communities depended on limestone sinkholes (cenotes) for fresh water and ritual offerings.",
         "Rising gradually from Classic beginnings into a Toltec-influenced cosmopolitan capital, Chichen Itza later erected El Castillo's astronomical stepped pyramid.",
         "Designated a UNESCO World Heritage Site, its equinox serpent shadows showcase Maya calendrical and architectural mastery.",
         "Chichen_Itza"),
        ("evt-0570-grand-canal-tang", "Battle of Al-Qadisiyyah", 636, 31.5800, 44.5000, "Al-Qadisiyyah, Iraq", "conflict", 9,
         "Arab Muslim forces under Sa'd ibn Abi Waqqas defeated the Sasanian Persian army, opening Mesopotamia and the Persian heartland to Islamic rule.",
         "At the same time Arab forces confronted Byzantium at Yarmuk, Caliph Umar dispatched armies toward the rich Euphrates lowlands of the Sasanian Empire.",
         "Over four days of fierce fighting against Persian war elephants, Arab cavalry broke the Sasanian center and killed commander Rostam Farrokhzad, leading swiftly to Ctesiphon's fall.",
         "The victory initiated the Islamization of Iran while preserving rich Persian administrative and literary traditions inside the Caliphate.",
         "Battle_of_al-Qadisiyyah"),
        ("evt-0641-alexandria-arab", "Arab Conquest of Egypt", 641, 31.2001, 29.9187, "Alexandria, Egypt", "conflict", 9,
         "Amr ibn al-As captured Roman Babylon and Alexandria, ending a millennium of Greco-Roman rule in Egypt.",
         "Weary of heavy taxation and doctrinal persecution by Constantinople, Egypt's Byzantine defenses crumbled before Amr ibn al-As's mobile desert expedition.",
         "After the surrender of Babylon Fortress and a negotiated withdrawal from Alexandria in 641–642 AD, Amr founded the garrison city of Fustat.",
         "Egypt became the agricultural and strategic cornerstone of successive Islamic empires from the Umayyads to the Fatimids and Mamluks.",
         "Muslim_conquest_of_Egypt"),
        ("evt-0756-emirate-cordoba", "Founding of the Emirate of Córdoba", 756, 37.8882, -4.7794, "Córdoba, Spain", "politics", 9,
         "Surviving Umayyad prince Abd al-Rahman I escaped Abbasid purges and established an independent Umayyad emirate in Al-Andalus.",
         "When the Abbasids toppled the Damascus Umayyads in 750 AD, young prince Abd al-Rahman fled across North Africa to sympathetic Syrian troops in Iberia.",
         "Defeating the local governor outside Córdoba in 756 AD, he founded a stable dynasty and began the Great Mosque of Córdoba.",
         "Córdoba blossomed into Europe's largest tenth-century city, celebrated for libraries, hydraulic gardens, and interfaith scholarship.",
         "Emirate_of_Córdoba"),
        ("evt-0800-borobudur", "Construction of Borobudur Temple", 800, -7.6079, 110.2038, "Magelang, Central Java, Indonesia", "culture", 10,
         "The Shailendra dynasty raised the colossal stepped Buddhist monument of Borobudur in Central Java.",
         "Prospering on rice agriculture and Spice Island maritime trade, Javanese kings patronized monumental Mahayana Buddhist and Hindu sanctuaries.",
         "Built from two million volcanic stone blocks without mortar around 800 AD, Borobudur guides pilgrims up nine terraces past 2,672 relief panels to seventy-two perforated stupas.",
         "Rediscovered beneath volcanic ash in 1814, Borobudur remains the world's largest Buddhist temple.",
         "Borobudur"),
        ("evt-0907-kongo-mapungubwe", "Rise of Great Zimbabwe & Stone Enclosures", 1100, -20.2674, 30.9338, "Great Zimbabwe, Masvingo", "culture", 9,
         "Shona ancestors erected dry-stone granite enclosures at Great Zimbabwe, anchoring gold and ivory trade routes to the Indian Ocean coast.",
         "Controlling cattle pastures and goldfields between the Zambezi and Limpopo rivers, inland rulers traded through Swahili ports like Kilwa and Sofala.",
         "Fitted entirely without mortar, the Great Enclosure and Hill Complex stood as royal palaces and sacred precincts housing soapstone bird carvings.",
         "Great Zimbabwe inspired modern Zimbabwe's name and stands as sub-Saharan Africa's grandest medieval stone monument.",
         "Great_Zimbabwe"),
        ("evt-0965-cairo-al-azhar", "Treaty of Mersen", 870, 50.8856, 5.7317, "Meerssen, Netherlands", "politics", 8,
         "Charles the Bald and Louis the German partitioned Lotharingia, further consolidating the linguistic boundary between French and German realms.",
         "After Lothair II died without a legitimate heir, his uncles moved quickly to divide the middle Carolingian kingdom.",
         "Signed at Meerssen in August 870 AD, the pact split Lotharingia roughly along the Meuse and Moselle rivers.",
         "The contested Rhineland corridor between France and Germany remained a flashpoint of European diplomacy for over a thousand years.",
         "Treaty_of_Meerssen"),
        ("evt-1006-sn1006", "Observation of Supernova SN 1006", 1006, 34.7972, 114.3075, "Kaifeng, China & Worldwide", "science", 8,
         "Astronomers in China, Japan, Egypt, and Switzerland recorded the brightest stellar explosion in recorded human history.",
         "Before telescopes existed, court astrologers in Song China, Abbasid Iraq, and Fatimid Cairo closely monitored the night sky for 'guest stars.'",
         "Appearing in the constellation Lupus in April–May 1006 AD, the Type Ia supernova outshone Venus and cast shadows at night, documented in detail by physician Ali ibn Ridwan and Song chroniclers.",
         "Modern radio and X-ray telescopes still trace the expanding SN 1006 remnant 7,200 light-years away.",
         "SN_1006"),
        ("evt-1054-crab-nebula", "Supernova SN 1054 (Crab Nebula)", 1054, 34.7972, 114.3075, "Kaifeng, China & Japan", "science", 9,
         "Chinese and Japanese astronomers documented a brilliant 'guest star' visible in broad daylight for 23 days, birthing the Crab Nebula.",
         "Song Imperial Astronomical Bureau observers systematically logged unusual celestial phenomena as omens for the court.",
         "On July 4, 1054 AD, a massive star collapsed 6,500 light-years away in Taurus, shining brighter than any planet before fading slowly over nearly two years.",
         "The expanding glowing filaments and central pulsar of the Crab Nebula remain one of astrophysics' most studied laboratories.",
         "SN_1054"),
        ("evt-1076-al-murabitun-ghana", "Sack of Kumbi Saleh & Almoravid Expansion", 1076, 15.7667, -7.9833, "Kumbi Saleh, Mauritania/Mali", "conflict", 8,
         "Almoravid forces pressured the trans-Saharan Ghana Empire, accelerating the spread of Islam across the West African Sahel.",
         "Founded among Sanhaja Amazigh nomads of the western Sahara, the Almoravid movement sought to control both ends of the gold-salt caravan trails.",
         "By 1076 AD, Almoravid influence disrupted Ghana's Soninke capital at Kumbi Saleh while simultaneously expanding north to build Marrakesh and conquer Al-Andalus.",
         "The shift cleared the path for successor Sahelian empires—Mali and Songhai—and deepened Islamic scholarship in West Africa.",
         "Ghana_Empire"),
        ("evt-1131-kilwa-sultanate", "Golden Age of the Kilwa Sultanate", 1200, -8.9667, 39.5122, "Kilwa Kisiwani, Tanzania", "exploration", 8,
         "Swahili port city Kilwa Kisiwani rose to dominate Indian Ocean gold and ivory trade along East Africa's coast.",
         "Connecting monsoon-driven dhows from Arabia, Persia, and India with Zimbabwean goldfields, Swahili city-states forged a cosmopolitan coastal culture.",
         "Minting its own copper and silver coins and building coral-stone palaces like Husuni Kubwa and the Great Mosque, Kilwa amazed traveler Ibn Battuta in 1331.",
         "Kilwa's architecture and Swahili maritime networks attest to East Africa's pivotal place in medieval global commerce.",
         "Kilwa_Sultanate"),
        ("evt-1170-nan-madol", "Construction of Nan Madol", 1180, 6.8453, 158.3347, "Pohnpei, Micronesia", "culture", 9,
         "The Saudeleur Dynasty engineered Nan Madol, a city of nearly one hundred artificial basalt islets off Pohnpei in the Pacific.",
         "Centralizing rule over Pohnpei's chiefs, the Saudeleur rulers mobilized island communities to build a ceremonial seat above a coral reef lagoon.",
         "Using massive prismatic basalt columns hauled by raft and levered into interlocking log-cabin walls, builders created canals, tombs, and seawalls dubbed the 'Venice of the Pacific.'",
         "Nan Madol stands as one of Oceania's greatest monumental engineering achievements and a UNESCO World Heritage Site.",
         "Nan_Madol"),
        ("evt-1235-sundiata-mali", "Battle of Kirina & Founding of Mali Empire", 1235, 11.9833, -8.3333, "Kirina, Mali", "politics", 9,
         "Sundiata Keita defeated Sosso king Soumaoro Kanté, establishing the Mali Empire and the oral Kouroukan Fouga charter.",
         "After the decline of Ghana, ruthless Sosso conqueror Soumaoro Kanté subjugated Mandinka states across the upper Niger valley.",
         "Returning from exile around 1235 AD, Sundiata rallied allied cavalry at Kirina, shattered Sosso forces, and convened clans at Kangaba to proclaim federal governance.",
         "Preserved by West African griots for eight centuries, Sundiata's empire became famed worldwide for Timbuktu's scholars and Mansa Musa's wealth.",
         "Mali_Empire"),
        ("evt-1260-ain-jalut", "Battle of Ain Jalut", 1260, 32.5500, 35.3500, "Jezreel Valley, Galilee", "conflict", 10,
         "Egyptian Mamluk forces led by Qutuz and Baibars defeated a Mongol army in Galilee, halting Mongol expansion toward Africa.",
         "Fresh from sacking Baghdad and Damascus, Mongol armies threatened Egypt before Hulagu withdrew most troops to Mongolia following Möngke Khan's death.",
         "Marching north with Mamluk heavy cavalry, Sultan Qutuz and general Baibars used feigned retreats at Ain Jalut ('Spring of Goliath') to lure Kitbuqa's Mongol force into an ambush on September 3, 1260.",
         "Ain Jalut broke the myth of Mongol invincibility and preserved Mamluk Egypt as the stronghold of Islamic scholarship.",
         "Battle_of_Ain_Jalut"),
        ("evt-1281-kamikaze-mongol", "Typhoon Destroys Mongol Fleet off Japan", 1281, 33.4833, 129.8333, "Imari Bay, Kyushu, Japan", "disaster", 9,
         "A massive typhoon ('kamikaze') shattered Kublai Khan's second invasion armada off Kyushu after samurai defenders held the stone seawalls.",
         "Having conquered Song China, Kublai Khan assembled two immense fleets carrying over 140,000 Chinese, Korean, and Mongol troops in 1281.",
         "Prevented from securing a beachhead for weeks by Kamakura samurai behind coastal walls and daring night boat raids, the crowded fleet was struck on August 15 by a ferocious typhoon.",
         "Japan remained independent, though financial strain from rewarding defensive service weakened the Kamakura shogunate.",
         "Mongol_invasions_of_Japan"),
        ("evt-1300-polynesian-nz", "Polynesian Settlement of Aotearoa (New Zealand)", 1300, -41.2865, 174.7762, "Aotearoa (New Zealand)", "exploration", 9,
         "Master Polynesian navigators completed the last major human settlement of a habitable landmass, reaching New Zealand in double-hulled waka canoes.",
         "Guided by star paths, ocean swells, and migratory birds, East Polynesian voyagers had settled Hawaii, Rapa Nui, and the Society Islands across the vast Pacific.",
         "Around 1280–1300 AD, coordinated fleets made landfall across Aotearoa, introducing kūmara sweet potatoes and developing distinct Māori iwi societies.",
         "New Zealand's settlement completed humanity's centuries-long maritime expansion across the Pacific Ocean.",
         "Māori_people"),
        ("evt-1337-hundred-years-war", "Outbreak of the Hundred Years' War", 1337, 48.8566, 2.3522, "Paris & Aquitaine, France", "conflict", 9,
         "King Philip VI confiscated Aquitaine from England's Edward III, igniting 116 years of dynastic warfare that forged English and French national identities.",
         "As Duke of Aquitaine, English kings owed feudal homage to French monarchs; disputes over Flanders wool trade and Edward III's claim to the French crown brought tensions to a head.",
         "Beginning in 1337, wars punctuated by truces and the Black Death witnessed longbow triumphs at Crécy and Agincourt before Joan of Arc and French artillery expelled English forces except Calais by 1453.",
         "The conflict ended England's continental ambitions and forged centralized royal states and national consciousness on both sides of the Channel.",
         "Hundred_Years'_War"),
        ("evt-1398-timur-delhi", "Timur's Sack of Delhi", 1398, 28.6139, 77.2090, "Delhi, India", "conflict", 8,
         "Central Asian conqueror Timur (Tamerlane) defeated the Delhi Sultanate and sacked Delhi, fracturing northern India's political landscape.",
         "Building an empire from Samarkand across Persia, Timur turned toward India in 1398 on the pretext of the Delhi sultans' tolerance toward Hindu subjects.",
         "Crossing the Indus, Timur neutralized Sultan Mahmud Shah's armored war elephants with flaming camels and caltrops before unleashing days of pillage in Delhi.",
         "Timur carried Indian artisans back to embellish Samarkand, leaving the weakened Delhi Sultanate fragmented until his descendant Babur returned in 1526.",
         "Timur"),
        ("evt-1420-forbidden-city", "Completion of Beijing's Forbidden City", 1420, 39.9163, 116.3972, "Beijing, Ming China", "culture", 10,
         "The Ming Yongle Emperor inaugurated the Forbidden City in Beijing, creating the world's largest imperial palace complex.",
         "After winning a civil war against his nephew, the Yongle Emperor shifted the Ming capital northward from Nanjing to his former power base at Beijing.",
         "Constructed from 1406 to 1420 by hundreds of thousands of artisans using golden nanmu timber and white marble, its 980 halls embodied cosmic Confucian symmetry.",
         "Serving twenty-four Ming and Qing emperors for nearly five centuries, the Palace Museum remains an unmatched monument of Chinese architecture.",
         "Forbidden_City"),
        ("evt-1464-songhai-sonni-ali", "Rise of the Songhai Empire under Sonni Ali", 1464, 16.2667, -0.0500, "Gao & Timbuktu, Mali", "politics", 9,
         "Sonni Ali transformed Gao into the dominant Songhai Empire, conquering Timbuktu and Djenné along the Niger Bend.",
         "As the Mali Empire weakened during the fifteenth century, Songhai rulers based at Gao along the Niger River asserted independence.",
         "Relying on a rapid river fleet and armored cavalry from 1464 onward, Sonni Ali captured Timbuktu in 1468 and besieged Djenné into submission, uniting the central Sudan.",
         "Under his successor Askia Muhammad, Songhai became West Africa's largest pre-colonial empire and a luminous hub of Islamic learning.",
         "Songhai_Empire"),
        ("evt-1501-safavid-iran", "Founding of the Safavid Dynasty in Iran", 1501, 38.0800, 46.2919, "Tabriz, Iran", "politics", 9,
         "Young charismatic leader Ismail I captured Tabriz, proclaimed himself Shah, and established Twelver Shi'a Islam as Iran's state religion.",
         "Following Timurid fragmentation, Iran was divided among Turkmen confederations while the Sufi Safavid order gained devoted Qizilbash tribal followers.",
         "Entering Tabriz in 1501 at age fourteen, Shah Ismail forged a unified Persian-ruled state stretching from the Euphrates to Khorasan.",
         "Safavid rule defined modern Iran's territorial borders, Shi'a identity, and luminous Isfahan architecture.",
         "Safavid_Iran"),
        ("evt-1565-manila-galleon", "Opening of the Manila Galleon Trade", 1565, 14.5995, 120.9842, "Manila, Philippines & Acapulco", "exploration", 9,
         "Andrés de Urdaneta charted the eastward Pacific return route from the Philippines to Mexico, launching 250 years of trans-Pacific silver-for-silk trade.",
         "While Magellan crossed the Pacific westward in 1521, fierce opposing winds prevented Spanish ships from sailing back eastward to the Americas for forty years.",
         "Sailing north to catch westerly currents above Japan in 1565, Urdaneta reached Acapulco, linking Spanish-founded Manila directly to Mexican and Peruvian silver mines.",
         "For the first time, regular maritime commerce connected the Americas, Asia, and Europe in one unbroken global circuit.",
         "Manila_galleon"),
        ("evt-1602-voc-founded", "Founding of the Dutch East India Company (VOC)", 1602, 52.3676, 4.9041, "Amsterdam, Dutch Republic", "exploration", 9,
         "The Dutch States-General chartered the VOC as the world's first multinational joint-stock corporation with traded shares and sovereign Asian trading rights.",
         "Competing Dutch merchant syndicates risked driving down profits and losing ships to Portuguese and Spanish rivals in the East Indies spice trade.",
         "Merged in 1602 with permanent capital traded on the Amsterdam Stock Exchange, the VOC deployed armed merchant fleets to monopolize nutmeg, cloves, and Asian trade via Batavia (Jakarta).",
         "The VOC pioneered modern corporate finance, stock markets, and corporate imperialism across Asia and southern Africa.",
         "Dutch_East_India_Company"),
        ("evt-1619-kepler-third-law", "Kepler's Harmony of the World", 1619, 48.3069, 14.2858, "Linz, Austria", "science", 9,
         "Johannes Kepler published his third law of planetary motion, revealing a precise mathematical harmony linking orbital periods to solar distance.",
         "Using Tycho Brahe's meticulous naked-eye observations of Mars, Kepler had already overturned circular orbits in 1609 by proving planets move in ellipses.",
         "In Harmonices Mundi (1619), Kepler demonstrated that the square of every planet's orbital period is proportional to the cube of its semi-major axis.",
         "Kepler's three laws gave Isaac Newton the exact empirical target needed to deduce universal gravitation.",
         "Johannes_Kepler"),
        ("evt-1644-qing-beijing", "Ming Collapse & Qing Entry into Beijing", 1644, 39.9042, 116.4074, "Beijing, China", "politics", 9,
         "Rebel armies toppled the Ming capital before Ming general Wu Sangui allied with Manchu Qing forces to enter Beijing.",
         "Famines, inflation, and simultaneous rebellions led by Li Zicheng crippled the late Ming state while unified Jurchen-Manchu banners grew powerful in Manchuria.",
         "As Li Zicheng stormed Beijing and the Chongzhen Emperor took his life in April 1644, border commander Wu Sangui opened Shanhai Pass to Manchu Prince Dorgon, who routed Li and enthroned the Shunzhi Emperor.",
         "Under the Manchu Qing dynasty, China doubled in territory to include Manchuria, Mongolia, Tibet, and Xinjiang.",
         "Transition_from_Ming_to_Qing"),
        ("evt-1707-act-of-union", "Acts of Union Form Great Britain", 1707, 51.4995, -0.1248, "London & Edinburgh", "politics", 8,
         "The Kingdoms of England and Scotland united their parliaments to create the Kingdom of Great Britain.",
         "Sharing a monarch since 1603 but retaining separate legislatures, England and Scotland clashed over succession and Scotland's disastrous Darien colonial losses.",
         "Ratified in early 1707 and effective May 1, the treaty dissolved both separate parliaments into a single British Parliament at Westminster while preserving Scots law and the Scottish church.",
         "A unified Britain quickly emerged as Europe's leading commercial, industrial, and maritime empire.",
         "Acts_of_Union_1707"),
        ("evt-1763-treaty-paris", "Treaty of Paris Ends the Seven Years' War", 1763, 48.8566, 2.3522, "Paris, France", "politics", 9,
         "Britain, France, and Spain signed peace ending the Seven Years' War, reshaping colonial empires across North America, the Caribbean, and India.",
         "Fought simultaneously in Europe, North America, West Africa, India, and the Philippines, the Seven Years' War was arguably the first truly global war.",
         "Under the 1763 peace, France ceded New France (Canada) and lands east of the Mississippi to Britain while Spanish Florida passed to Britain in exchange for Havana.",
         "Britain's massive war debt prompted colonial taxes that ignited the American Revolution, while French resentment spurred France's later intervention.",
         "Treaty_of_Paris_(1763)"),
        ("evt-1788-first-fleet-sydney", "Arrival of the First Fleet at Sydney", 1788, -33.8688, 151.2093, "Sydney Cove, Australia", "exploration", 9,
         "Captain Arthur Phillip anchored eleven British ships in Port Jackson, establishing Sydney as the first permanent European settlement in Australia.",
         "Losing American penal colonies after 1776, Britain sought a distant site for overflowing prisons and strategic Pacific harbors.",
         "After an eight-month voyage carrying convicts, marines, and supplies, Phillip moved from Botany Bay to deeper Sydney Cove on January 26, 1788, raising the Union Flag.",
         "European settlement triggered catastrophic disease and frontier dispossession for Aboriginal peoples who had inhabited the continent for over 60,000 years.",
         "First_Fleet"),
        ("evt-1804-haiti-independence", "Haitian Declaration of Independence", 1804, 19.4461, -72.6844, "Gonaïves, Haiti", "politics", 9,
         "Jean-Jacques Dessalines proclaimed Haiti's independence from France, establishing the first free Black republic and second independent nation in the Americas.",
         "After capturing Toussaint Louverture, Napoleon sent 30,000 troops under Leclerc to reimpose slavery in Saint-Domingue, sparking total resistance.",
         "Routing the French at the Battle of Vertières, Dessalines read the Act of Independence in Gonaïves on January 1, 1804, restoring the Indigenous Taíno name 'Hayti.'",
         "Despite crippling French indemnity demands and foreign isolation, Haiti stood as a beacon of anti-slavery freedom across the Atlantic world.",
         "Haitian_Declaration_of_Independence"),
        ("evt-1819-boyaca-colombia", "Battle of Boyacá & Liberation of New Granada", 1819, 5.4500, -73.4300, "Boyacá Bridge, Colombia", "conflict", 8,
         "Simón Bolívar's Patriot army crossed the frozen Andes and defeated Spanish royalists at Boyacá, liberating Colombia and birthing Gran Colombia.",
         "After years of setbacks in Venezuela's independence struggle, Simón Bolívar conceived a daring winter march up the flooded plains and high Pisba pass.",
         "Surprising General Barreiro's royalist force at the Boyacá Bridge on August 7, 1819, Bolívar captured most of the enemy army and marched unopposed into Bogotá.",
         "Boyacá turned the tide of South American independence, freeing Venezuela, Ecuador, and Peru within five years.",
         "Battle_of_Boyacá"),
        ("evt-1839-treaty-waitangi", "Signing of the Treaty of Waitangi", 1840, -35.2662, 174.0811, "Waitangi, Bay of Islands, New Zealand", "politics", 9,
         "British Crown representatives and Māori rangatira (chiefs) signed New Zealand's founding document in the Bay of Islands.",
         "Growing European whaling, timber trade, and musket warfare prompted both British intervention and Māori petitions for Crown regulation.",
         "On February 6, 1840, over forty chiefs—and later over 500 across the islands—signed Te Tiriti o Waitangi, though stark translation differences between English 'sovereignty' and Māori 'kāwanatanga' sparked lasting disputes.",
         "Waitangi remains New Zealand's foundational constitutional compact and central framework for Māori-Crown relations.",
         "Treaty_of_Waitangi"),
        ("evt-1865-appomattox", "Appomattox & End of the U.S. Civil War", 1865, 37.3775, -78.7964, "Appomattox Court House, Virginia", "conflict", 9,
         "Confederate General Robert E. Lee surrendered his Army of Northern Virginia to Ulysses S. Grant, sealing the Union victory and abolition of U.S. slavery.",
         "Following four years of devastating industrial war and Abraham Lincoln's Emancipation Proclamation, Grant's forces broke Lee's Petersburg defenses in April 1865.",
         "Cut off from supplies at Appomattox Court House on April 9, 1865, Lee met Grant in Wilmer McLean's parlor to sign generous surrender terms allowing Confederate soldiers to return home.",
         "The Union victory preserved the United States and enacted the 13th, 14th, and 15th Amendments abolishing slavery and enshrining birthright citizenship.",
         "Battle_of_Appomattox_Court_House"),
        ("evt-1871-german-unification", "Proclamation of the German Empire", 1871, 48.8049, 2.1204, "Versailles, France", "politics", 9,
         "Otto von Bismarck united German states under Prussian King Wilhelm I in the Hall of Mirrors at Versailles following victory over France.",
         "Through three calculated wars against Denmark, Austria, and France between 1864 and 1870, Prussian Chancellor Bismarck rallied southern German kingdoms behind Prussia.",
         "Surrounded by cheering German princes inside the captured Palace of Versailles on January 18, 1871, Wilhelm I was proclaimed German Emperor (Kaiser).",
         "A unified industrial Germany instantly reshaped Europe's balance of power, fueling alliances that culminated in World War I.",
         "Unification_of_Germany"),
        ("evt-1895-lumiere-cinema", "First Public Screening of Cinema", 1895, 48.8705, 2.3338, "Salon Indien du Grand Café, Paris", "culture", 9,
         "Auguste and Louis Lumière projected moving photographic films to a paying Paris audience, launching the global motion picture industry.",
         "Building on Edison's peep-show Kinetoscope and photographic roll film, the Lumière brothers invented the lightweight Cinématographe camera-projector.",
         "On December 28, 1895, thirty-three astonished spectators watched short documentaries including Workers Leaving the Lumière Factory and Arrival of a Train at La Ciotat.",
         "Cinema swiftly evolved into the twentieth century's defining visual art form and mass medium.",
         "Auguste_and_Louis_Lumière"),
        ("evt-1905-einstein-relativity", "Einstein's Annus Mirabilis Papers", 1905, 46.9480, 7.4474, "Bern, Switzerland", "science", 10,
         "Twenty-six-year-old patent clerk Albert Einstein published four groundbreaking papers on light quanta, Brownian motion, special relativity, and E=mc².",
         "Working evenings in Bern outside academia, Einstein wrestled with contradictions between Newtonian mechanics and Maxwell's constant speed of light.",
         "Between March and September 1905, Annalen der Physik printed his papers establishing photons, atomic reality, time dilation, and mass-energy equivalence.",
         "Einstein's miracle year overturned absolute space and time, launching quantum physics, nuclear science, and modern cosmology.",
         "Annus_mirabilis_papers"),
        ("evt-1922-tutankhamun-tomb", "Discovery of Tutankhamun's Tomb", 1922, 25.7402, 32.6014, "Valley of the Kings, Egypt", "culture", 9,
         "Howard Carter and Lord Carnarvon uncovered the nearly intact tomb of Pharaoh Tutankhamun, dazzling the world with golden artifacts.",
         "Most royal tombs in Egypt's Valley of the Kings had been plundered in antiquity; Carter spent seven frustrating seasons searching beneath ancient workers' huts.",
         "Breaking through sealed plaster on November 26, 1922 by candlelight, Carter whispered 'Yes, wonderful things' upon seeing gilded shrines, chariots, and the boy king's solid gold mask.",
         "The find fueled global 'Egyptomania' while accelerating Egyptian demands for antiquities sovereignty.",
         "Discovery_of_the_tomb_of_Tutankhamun"),
        ("evt-1949-prc-founded", "Proclamation of the People's Republic of China", 1949, 39.9087, 116.3975, "Tiananmen, Beijing, China", "politics", 10,
         "Mao Zedong proclaimed the founding of the People's Republic of China in Beijing following Communist victory in the Chinese Civil War.",
         "Resuming full-scale civil war after Japan's 1945 defeat, Mao's People's Liberation Army defeated Chiang Kai-shek's Nationalist forces, which retreated to Taiwan.",
         "Standing atop Tiananmen Gate on October 1, 1949 before huge crowds, Mao declared 'the Chinese people have stood up,' initiating sweeping land reform and socialist restructuring.",
         "The founding of the PRC transformed Cold War Asia and set the stage for China's late-twentieth-century rise as a global economic superpower.",
         "Proclamation_of_the_People's_Republic_of_China"),
        ("evt-1955-bandung-conference", "The Bandung Afro-Asian Conference", 1955, -6.9211, 107.6098, "Bandung, Indonesia", "politics", 9,
         "Leaders of twenty-nine newly independent Asian and African nations met in Bandung, laying the foundation for the Non-Aligned Movement.",
         "Emerging from European colonialism into a bipolar Cold War, leaders like Sukarno, Nehru, Nasser, and Zhou Enlai sought solidarity outside superpower blocs.",
         "Gathering in Bandung in April 1955, delegates representing over half of humanity condemned colonialism and racialism while adopting ten principles of peaceful coexistence.",
         "The 'Bandung Spirit' inspired African liberation struggles and forged the Non-Aligned Movement of 1961.",
         "Bandung_Conference"),
        ("evt-1960-year-of-africa", "The Year of Africa", 1960, 6.5244, 3.3792, "Lagos, Léopoldville & Across Africa", "politics", 9,
         "Seventeen African nations gained independence in a single watershed year, dismantling most of European colonial rule on the continent.",
         "Post-WWII nationalist movements, Pan-African solidarity, and exhausted European empires accelerated decolonization across West, Central, and East Africa.",
         "From Cameroon in January through Belgian Congo, Mali, Senegal, Somalia, and Nigeria in October 1960, new flags rose across the continent and joined the United Nations.",
         "The Year of Africa transformed global diplomacy, though Cold War interventions and colonial borders posed lasting challenges.",
         "Year_of_Africa"),
        ("evt-1979-iranian-revolution", "The Iranian Revolution", 1979, 35.6892, 51.3890, "Tehran, Iran", "politics", 9,
         "Mass strikes and popular protests ousted the Western-backed Shah, transforming Iran into an Islamic Republic under Ayatollah Khomeini.",
         "Rapid oil-fueled modernization, autocratic SAVAK repression, and deep social inequality alienated secular liberals, bazaar merchants, and Shi'a clerics alike.",
         "Following months of strikes and demonstrations, Shah Mohammad Reza Pahlavi fled in January 1979; Khomeini returned from Paris exile on February 1 to overwhelming crowds.",
         "The revolution reshaped Middle Eastern geopolitics, sparked the Iran-Iraq War, and established a new model of political Islam.",
         "Iranian_Revolution"),
        ("evt-1991-ussr-dissolution", "Dissolution of the Soviet Union", 1991, 55.7558, 37.6173, "Moscow, Russia", "politics", 10,
         "The Soviet hammer-and-sickle flag was lowered over the Kremlin for the last time, ending the USSR and producing fifteen independent republics.",
         "Economic stagnation, the Afghan war, Chernobyl, and Mikhail Gorbachev's glasnost and perestroika reforms unleashed nationalist movements across Soviet republics; a hardline August 1991 coup failed.",
         "After Russia, Ukraine, and Belarus signed the Belovezha Accords, Gorbachev resigned on December 25, 1991, and the USSR formally dissolved the next day.",
         "The Cold War ended peacefully in Europe, ushering in post-Soviet transitions across Eurasia and Eastern Europe.",
         "Dissolution_of_the_Soviet_Union"),
        ("evt-2010-arab-spring", "Outbreak of the Arab Spring", 2010, 35.0382, 9.4849, "Sidi Bouzid & Tunis, Tunisia", "politics", 9,
         "Protests sparked in Tunisia toppled long-standing autocrats and spread across the Middle East and North Africa in a wave of pro-democracy uprisings.",
         "Youth unemployment, corruption, food inflation, and decades of authoritarian rule converged with widespread social media mobilization.",
         "After street vendor Mohamed Bouazizi's self-immolation in December 2010, Tunisian demonstrations forced President Ben Ali out in January 2011, inspiring mass protests in Egypt, Libya, Yemen, and Syria.",
         "While Tunisia achieved early democratic reforms, counterrevolutions and civil wars in Syria, Libya, and Yemen reshaped the region for a decade.",
         "Arab_Spring"),
    ]

    events = []
    for row in raw + extra:
        events.append(make_event(*row))
    return events


# ---------------------------------------------------------------------------
# Part B: Live Wikidata SPARQL Harvest
# ---------------------------------------------------------------------------

def run_sparql(query, retries=2):
    """Execute a SPARQL query against Wikidata with fast retry backoff."""
    data = urllib.parse.urlencode({"query": query, "format": "json"}).encode("utf-8")
    for attempt in range(retries):
        req = urllib.request.Request(
            SPARQL_ENDPOINT,
            data=data,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/sparql-results+json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=22) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
                return payload.get("results", {}).get("bindings", [])
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError) as exc:
            wait = 1.5 * (attempt + 1)
            print(f"    [SPARQL retry {attempt+1}/{retries}] {exc} -> sleeping {wait:.1f}s", flush=True)
            time.sleep(wait)
    print("    [SPARQL skipped after retries]", flush=True)
    return []


def parse_coord(point_str):
    """Parse WKT 'Point(lng lat)' into (lat, lng) floats or None."""
    if not point_str:
        return None
    m = re.match(r"Point\(\s*([+-]?\d+(?:\.\d+)?)\s+([+-]?\d+(?:\.\d+)?)\s*\)", point_str.strip())
    if not m:
        return None
    lng = float(m.group(1))
    lat = float(m.group(2))
    if not (-85.0 <= lat <= 85.0 and -180.0 <= lng <= 180.0):
        return None
    if abs(lat) < 1e-4 and abs(lng) < 1e-4:
        return None
    return lat, lng


def parse_year(date_str):
    """Extract AD integer year in [1, 2026] from ISO dateTime; reject negative/BCE."""
    if not date_str:
        return None
    s = date_str.strip()
    if s.startswith("-"):
        return None
    m = re.match(r"^(\d{4})-", s)
    if not m:
        return None
    y = int(m.group(1))
    if 1 <= y <= 2026:
        return y
    return None


def map_sitelinks_to_significance(sitelinks):
    if sitelinks >= 110:
        return 10
    if sitelinks >= 75:
        return 9
    if sitelinks >= 50:
        return 8
    if sitelinks >= 35:
        return 7
    if sitelinks >= 24:
        return 6
    if sitelinks >= 16:
        return 5
    if sitelinks >= 10:
        return 4
    return 3


def normalize_title(title):
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    t = t.lower().strip()
    t = re.sub(r"^(the|a|an)\s+", "", t)
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def slugify_id(year, title):
    norm = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", norm.lower()).strip("-")
    slug = "-".join(slug.split("-")[:5]) or "event"
    return f"evt-{year:04d}-{slug}"


BAD_TITLE_PATTERNS = re.compile(
    r"(^Q\d+$|FIFA|UEFA|Olympic|Summer Olympics|Winter Olympics|Paralympic|"
    r"World Cup|Grand Prix|Eurovision|Super Bowl|season|episode|album|tour\b|"
    r"election\b|referendum\b|census|list of|timeline of|template:|category:|"
    r"solar eclipse of \d|lunar eclipse)",
    re.IGNORECASE,
)

BAD_DESC_PATTERNS = re.compile(
    r"(football|soccer|basketball|cricket|tennis|rugby|motorsport|racing|"
    r"song contest|television|video game|comic|manga|fictional|album by|"
    r"parliamentary election|presidential election|municipal election|"
    r"B\.?C\.?E?\.?\b)",
    re.IGNORECASE,
)


def infer_region(lat, lng):
    """Coarse continent/region bucket for geographic diversity balancing."""
    if lng < -30:
        return "americas"
    if -30 <= lng <= 60 and lat >= 35:
        return "europe"
    if -20 <= lng <= 55 and lat < 35:
        if lat >= 12 and lng >= 32:
            return "middle_east"
        return "africa"
    if 55 < lng <= 105 and lat >= 5:
        return "south_central_asia"
    if lng > 105 and lat >= 18:
        return "east_asia"
    if lng > 95 and lat < 18:
        if lat < -10 or lng > 140:
            return "oceania"
        return "southeast_asia"
    return "other"


def build_initial_text(title, year, location_name, category, desc):
    """Synthesize clean 1-2 sentence summary + solid 3-part deepDive from Wikidata metadata."""
    clean_desc = (desc or "").strip().rstrip(".")
    if clean_desc:
        # Capitalize first letter nicely without mangling acronyms
        first_char = clean_desc[0].upper() + clean_desc[1:]
        summary = f"{title} ({year} AD): {first_char}."
        if len(summary) < 85:
            summary += f" It took place at {location_name} and stands as a documented milestone of its era."
    else:
        cat_phrases = {
            "conflict": f"a major armed engagement recorded near {location_name}",
            "politics": f"a pivotal political and diplomatic turning point centered at {location_name}",
            "science": f"a landmark scientific or technological milestone associated with {location_name}",
            "culture": f"an enduring cultural and architectural landmark established at {location_name}",
            "exploration": f"a notable expedition or maritime achievement connected with {location_name}",
            "disaster": f"a severe natural or public catastrophe impacting {location_name}",
        }
        summary = f"{title} occurred in {year} AD, marking {cat_phrases[category]}."

    loc_phrase = location_name if location_name and location_name != "Unknown Region" else "its surrounding region"
    era_label = (
        "Late Antiquity" if year <= 500 else
        "the Early Middle Ages" if year <= 1000 else
        "the High Middle Ages" if year <= 1400 else
        "the Early Modern Era" if year <= 1700 else
        "the Industrial Era" if year <= 1900 else
        "the Modern Era"
    )

    templates = {
        "conflict": (
            f"Set during {era_label}, tensions around {loc_phrase} converged into open military confrontation by {year} AD. Rival political factions and regional powers mobilized armies and strategic strongholds to secure territorial control.",
            f"During {title}, opposing forces clashed in decisive operations near {loc_phrase}. {clean_desc + '.' if clean_desc else 'Commanders maneuvered across contested terrain and fortifications to break enemy resistance.'} The outcome shifted the immediate military balance across the theater.",
            f"In the aftermath of {year} AD, {title} reshaped alliances, border defenses, and dynastic authority in {loc_phrase}. Chroniclers and historians preserved the engagement as a defining episode of {era_label}."
        ),
        "politics": (
            f"Amid shifting diplomatic rivalries of {era_label}, states and rulers centered near {loc_phrase} faced acute pressures over sovereignty, succession, or treaty boundaries leading up to {year} AD.",
            f"At {title} in {year} AD, key political actors negotiated, enacted, or contested new terms of governance at {loc_phrase}. {clean_desc + '.' if clean_desc else 'Formal proclamations and political alignments altered existing constitutional or imperial arrangements.'}",
            f"The settlement or upheaval surrounding {title} set lasting legal and territorial precedents for {loc_phrase}. Its repercussions reverberated through regional diplomacy for generations."
        ),
        "science": (
            f"Driven by the intellectual curiosity and technical needs of {era_label}, researchers, astronomers, and engineers worked near {loc_phrase} to push back the boundaries of empirical knowledge before {year} AD.",
            f"In {year} AD, {title} marked a concrete breakthrough in observation, instrumentation, or discovery tied to {loc_phrase}. {clean_desc + '.' if clean_desc else 'Systematic experimentation and precise measurement yielded findings that challenged older assumptions.'}",
            f"The advances embodied in {title} diffused across scholarly networks, inspiring new instruments, theories, and practical applications well beyond {loc_phrase}."
        ),
        "culture": (
            f"Reflecting the religious devotion, civic ambition, and artistic patronage of {era_label}, communities and rulers at {loc_phrase} marshaled skilled artisans and scholars around {year} AD.",
            f"Marked by {title} in {year} AD, monumental craftsmanship and intellectual life flourished in {loc_phrase}. {clean_desc + '.' if clean_desc else 'Architects, scholars, and civic patrons created an enduring focal point of shared heritage.'}",
            f"Long after {year} AD, {title} endured as a touchstone of cultural identity and historical memory in {loc_phrase}, drawing scholars, pilgrims, and travelers across eras."
        ),
        "exploration": (
            f"Spurred by geographic curiosity, commerce, and state sponsorship during {era_label}, navigators and organizers prepared ambitious journeys or infrastructure projects linked to {loc_phrase}.",
            f"Launched or achieved in {year} AD, {title} overcame formidable distance, terrain, or maritime hazards starting from or reaching {loc_phrase}. {clean_desc + '.' if clean_desc else 'Crews charted unfamiliar routes, gathered observations, and linked distant regions.'}",
            f"By expanding geographic knowledge and connecting distant networks through {loc_phrase}, {title} transformed trade, cartography, and cross-cultural contact."
        ),
        "disaster": (
            f"During {era_label}, environmental hazards, geological instability, or epidemic vulnerabilities left populations around {loc_phrase} exposed to sudden catastrophe prior to {year} AD.",
            f"In {year} AD, {title} struck {loc_phrase} with devastating force. {clean_desc + '.' if clean_desc else 'Authorities and local communities scrambled to respond to widespread destruction and loss of life.'}",
            f"Recovery from {title} reshaped settlement patterns, public health or engineering practices, and historical memory across {loc_phrase} for decades afterward."
        ),
    }
    ctx, what, leg = templates[category]
    return summary, ctx, what, leg


def build_sparql_specs():
    """
    Targeted, fast SPARQL query specifications spanning all 6 time buckets and 6 categories.
    Splitting by category & time bucket keeps every query well under Wikidata's 60s limit.
    """
    buckets = [
        ("0001-0500", "0001-01-01", "0500-12-31", 7, 55),
        ("0501-1000", "0501-01-01", "1000-12-31", 7, 55),
        ("1001-1400", "1001-01-01", "1400-12-31", 10, 65),
        ("1401-1700", "1401-01-01", "1700-12-31", 14, 70),
        ("1701-1900", "1701-01-01", "1900-12-31", 18, 75),
        ("1901-2026", "1901-01-01", "2026-12-31", 25, 75),
    ]

    specs = []
    for bname, d1, d2, min_sl, lim in buckets:
        # 1. Conflict (battles, sieges, wars, naval battles, rebellions)
        specs.append((
            f"conflict-{bname}",
            "conflict",
            f"""
            SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {{
              VALUES ?type {{ wd:Q178561 wd:Q188055 wd:Q198 wd:Q1261499 wd:Q124757 wd:Q831663 }}
              ?item wdt:P31 ?type .
              {{ ?item wdt:P585 ?date }} UNION {{ ?item wdt:P580 ?date }}
              FILTER(?date >= "{d1}T00:00:00Z"^^xsd:dateTime && ?date <= "{d2}T23:59:59Z"^^xsd:dateTime)
              ?item wdt:P625 ?coord .
              ?item wikibase:sitelinks ?sitelinks .
              FILTER(?sitelinks >= {min_sl})
              ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
              OPTIONAL {{ ?item wdt:P276 ?loc . }}
              OPTIONAL {{ ?item wdt:P17 ?country . }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            ORDER BY DESC(?sitelinks)
            LIMIT {lim}
            """,
        ))

        # 2. Politics (treaties, peace treaties, revolutions, coronations, coups, civil wars, councils, conferences)
        pol_sl = max(6, min_sl - 3)
        specs.append((
            f"politics-{bname}",
            "politics",
            f"""
            SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {{
              VALUES ?type {{ wd:Q131569 wd:Q625298 wd:Q10931 wd:Q209480 wd:Q45382 wd:Q8465 wd:Q13427116 wd:Q1371288 wd:Q193399 wd:Q1068757 }}
              ?item wdt:P31 ?type .
              {{ ?item wdt:P585 ?date }} UNION {{ ?item wdt:P580 ?date }}
              FILTER(?date >= "{d1}T00:00:00Z"^^xsd:dateTime && ?date <= "{d2}T23:59:59Z"^^xsd:dateTime)
              ?item wdt:P625 ?coord .
              ?item wikibase:sitelinks ?sitelinks .
              FILTER(?sitelinks >= {pol_sl})
              ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
              OPTIONAL {{ ?item wdt:P276 ?loc . }}
              OPTIONAL {{ ?item wdt:P17 ?country . }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            ORDER BY DESC(?sitelinks)
            LIMIT {lim}
            """,
        ))

        # 3. Disaster (earthquakes, volcanic eruptions, pandemics, epidemics, famines, fires, floods, cyclones)
        dis_sl = max(6, min_sl - 3)
        specs.append((
            f"disaster-{bname}",
            "disaster",
            f"""
            SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {{
              VALUES ?type {{ wd:Q7944 wd:Q7692360 wd:Q12184 wd:Q44512 wd:Q168247 wd:Q168983 wd:Q8068 wd:Q8092 wd:Q8065 }}
              ?item wdt:P31 ?type .
              {{ ?item wdt:P585 ?date }} UNION {{ ?item wdt:P580 ?date }}
              FILTER(?date >= "{d1}T00:00:00Z"^^xsd:dateTime && ?date <= "{d2}T23:59:59Z"^^xsd:dateTime)
              ?item wdt:P625 ?coord .
              ?item wikibase:sitelinks ?sitelinks .
              FILTER(?sitelinks >= {dis_sl})
              ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
              OPTIONAL {{ ?item wdt:P276 ?loc . }}
              OPTIONAL {{ ?item wdt:P17 ?country . }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            ORDER BY DESC(?sitelinks)
            LIMIT {lim}
            """,
        ))

    # 4. Science & Technology across eras (observatories, labs, accelerators, nuclear tests, space launches)
    specs.append((
        "science-observatories-labs",
        "science",
        """
        SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {
          VALUES ?type { wd:Q1254933 wd:Q483242 wd:Q132050 wd:Q2095549 wd:Q117467246 wd:Q3363860 }
          ?item wdt:P31 ?type .
          { ?item wdt:P585 ?date } UNION { ?item wdt:P571 ?date }
          FILTER(?date >= "0001-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "2026-12-31T23:59:59Z"^^xsd:dateTime)
          ?item wdt:P625 ?coord .
          ?item wikibase:sitelinks ?sitelinks .
          FILTER(?sitelinks >= 20)
          ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
          OPTIONAL { ?item wdt:P276 ?loc . }
          OPTIONAL { ?item wdt:P17 ?country . }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }
        ORDER BY DESC(?sitelinks)
        LIMIT 90
        """,
    ))

    specs.append((
        "science-spaceflight",
        "science",
        """
        SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {
          VALUES ?type { wd:Q752783 wd:Q2133344 wd:Q26529 wd:Q40218 }
          ?item wdt:P31 ?type .
          { ?item wdt:P619 ?date } UNION { ?item wdt:P585 ?date }
          FILTER(?date >= "1957-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "2026-12-31T23:59:59Z"^^xsd:dateTime)
          ?item wdt:P1427 ?loc .
          ?loc wdt:P625 ?coord .
          ?item wikibase:sitelinks ?sitelinks .
          FILTER(?sitelinks >= 22)
          ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
          OPTIONAL { ?item wdt:P17 ?country . }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }
        ORDER BY DESC(?sitelinks)
        LIMIT 90
        """,
    ))

    # 5. Exploration (expeditions, polar expeditions, scientific expeditions, shipwrecks, historic canals)
    specs.append((
        "exploration-expeditions",
        "exploration",
        """
        SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {
          VALUES ?type { wd:Q2401485 wd:Q366301 wd:Q1303249 wd:Q15726008 wd:Q852190 }
          ?item wdt:P31 ?type .
          { ?item wdt:P585 ?date } UNION { ?item wdt:P580 ?date }
          FILTER(?date >= "0001-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "2026-12-31T23:59:59Z"^^xsd:dateTime)
          { ?item wdt:P625 ?coord } UNION { ?item wdt:P1427/wdt:P625 ?coord } UNION { ?item wdt:P1444/wdt:P625 ?coord }
          ?item wikibase:sitelinks ?sitelinks .
          FILTER(?sitelinks >= 10)
          ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
          OPTIONAL { ?item wdt:P1444 ?loc . }
          OPTIONAL { ?item wdt:P17 ?country . }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }
        ORDER BY DESC(?sitelinks)
        LIMIT 120
        """,
    ))

    specs.append((
        "exploration-canals-trade-routes",
        "exploration",
        """
        SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {
          VALUES ?type { wd:Q12284 wd:Q1574938 wd:Q405155 wd:Q44782 }
          ?item wdt:P31 ?type .
          { ?item wdt:P571 ?date } UNION { ?item wdt:P1619 ?date }
          FILTER(?date >= "0001-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "2026-12-31T23:59:59Z"^^xsd:dateTime)
          ?item wdt:P625 ?coord .
          ?item wikibase:sitelinks ?sitelinks .
          FILTER(?sitelinks >= 32)
          ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
          OPTIONAL { ?item wdt:P17 ?country . }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }
        ORDER BY DESC(?sitelinks)
        LIMIT 80
        """,
    ))

    # 6. Culture (World's fairs, ancient temples, archaeological sites, historic universities, monuments, palaces, libraries)
    for cname, types, min_sl, y1, y2, lim in [
        ("culture-fairs-ancient", "wd:Q172754 wd:Q44539 wd:Q839954", 30, "0001-01-01", "1950-12-31", 90),
        ("culture-universities-libraries", "wd:Q3918 wd:Q7075 wd:Q33506", 45, "0800-01-01", "1950-12-31", 80),
        ("culture-monuments-palaces", "wd:Q4989906 wd:Q16560 wd:Q2977", 45, "0001-01-01", "1950-12-31", 90),
    ]:
        specs.append((
            cname,
            "culture",
            f"""
            SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {{
              VALUES ?type {{ {types} }}
              ?item wdt:P31 ?type .
              {{ ?item wdt:P571 ?date }} UNION {{ ?item wdt:P585 ?date }}
              FILTER(?date >= "{y1}T00:00:00Z"^^xsd:dateTime && ?date <= "{y2}T23:59:59Z"^^xsd:dateTime)
              ?item wdt:P625 ?coord .
              ?item wikibase:sitelinks ?sitelinks .
              FILTER(?sitelinks >= {min_sl})
              ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
              OPTIONAL {{ ?item wdt:P276 ?loc . }}
              OPTIONAL {{ ?item wdt:P17 ?country . }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            ORDER BY DESC(?sitelinks)
            LIMIT {lim}
            """,
        ))

    # 6b. Early medieval/ancient politics via venue P276 coordinates
    specs.append((
        "politics-early-p276",
        "politics",
        """
        SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?locLabel ?countryLabel WHERE {
          VALUES ?type { wd:Q131569 wd:Q209480 wd:Q10931 wd:Q193399 wd:Q1068757 wd:Q625298 }
          ?item wdt:P31 ?type .
          { ?item wdt:P585 ?date } UNION { ?item wdt:P580 ?date }
          FILTER(?date >= "0001-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "1400-12-31T23:59:59Z"^^xsd:dateTime)
          ?item wdt:P276 ?loc .
          ?loc wdt:P625 ?coord .
          ?item wikibase:sitelinks ?sitelinks .
          FILTER(?sitelinks >= 10)
          ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
          OPTIONAL { ?item wdt:P17 ?country . }
          SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
        }
        ORDER BY DESC(?sitelinks)
        LIMIT 50
        """,
    ))

    # 7. Fast regional boost queries (Asia, Africa, Americas, Oceania)
    regional_countries = [
        ("asia-boost", "wd:Q148 wd:Q668 wd:Q17 wd:Q252 wd:Q794 wd:Q43 wd:Q884 wd:Q881", "wd:Q178561 wd:Q188055 wd:Q7944 wd:Q7692360 wd:Q44539", 15, 70),
        ("africa-boost", "wd:Q79 wd:Q115 wd:Q1028 wd:Q912 wd:Q1033 wd:Q258 wd:Q924 wd:Q954", "wd:Q178561 wd:Q188055 wd:Q7944 wd:Q839954 wd:Q10931", 8, 60),
        ("americas-oceania-boost", "wd:Q96 wd:Q419 wd:Q155 wd:Q414 wd:Q739 wd:Q408 wd:Q664 wd:Q16", "wd:Q178561 wd:Q188055 wd:Q7944 wd:Q7692360 wd:Q839954 wd:Q10931", 10, 70),
    ]
    for rname, countries, types, min_sl, lim in regional_countries:
        specs.append((
            rname,
            "auto",
            f"""
            SELECT ?item ?itemLabel ?itemDescription ?date ?coord ?sitelinks ?article ?type ?locLabel ?countryLabel WHERE {{
              VALUES ?country {{ {countries} }}
              VALUES ?type {{ {types} }}
              ?item wdt:P31 ?type ; wdt:P17 ?country .
              {{ ?item wdt:P585 ?date }} UNION {{ ?item wdt:P580 ?date }}
              FILTER(?date >= "0001-01-01T00:00:00Z"^^xsd:dateTime && ?date <= "2026-12-31T23:59:59Z"^^xsd:dateTime)
              ?item wdt:P625 ?coord .
              ?item wikibase:sitelinks ?sitelinks .
              FILTER(?sitelinks >= {min_sl})
              ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> .
              OPTIONAL {{ ?item wdt:P276 ?loc . }}
              SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
            }}
            ORDER BY DESC(?sitelinks)
            LIMIT {lim}
            """,
        ))

    return specs


TYPE_TO_CATEGORY = {
    "Q178561": "conflict", "Q188055": "conflict", "Q198": "conflict",
    "Q1261499": "conflict", "Q124757": "conflict", "Q831663": "conflict",
    "Q131569": "politics", "Q625298": "politics", "Q10931": "politics",
    "Q209480": "politics", "Q45382": "politics", "Q8465": "politics",
    "Q13427116": "politics", "Q1371288": "politics", "Q193399": "politics", "Q1068757": "politics",
    "Q7944": "disaster", "Q7692360": "disaster", "Q12184": "disaster",
    "Q44512": "disaster", "Q168247": "disaster", "Q168983": "disaster",
    "Q8068": "disaster", "Q8092": "disaster", "Q8065": "disaster",
    "Q2401485": "exploration", "Q366301": "exploration", "Q1303249": "exploration",
    "Q15726008": "exploration", "Q852190": "exploration", "Q12284": "exploration",
    "Q1574938": "exploration", "Q405155": "exploration", "Q44782": "exploration",
    "Q1254933": "science", "Q483242": "science", "Q132050": "science",
    "Q2095549": "science", "Q117467246": "science", "Q3363860": "science",
    "Q752783": "science", "Q2133344": "science", "Q26529": "science", "Q40218": "science",
    "Q172754": "culture", "Q44539": "culture", "Q839954": "culture",
    "Q3918": "culture", "Q7075": "culture", "Q33506": "culture",
    "Q4989906": "culture", "Q16560": "culture", "Q2977": "culture",
}


def harvest_wikidata():
    specs = build_sparql_specs()
    harvested = []
    print(f"Running {len(specs)} Wikidata SPARQL queries...", flush=True)

    for idx, (name, cat_hint, query) in enumerate(specs, 1):
        print(f"  [{idx}/{len(specs)}] {name} ...", end=" ", flush=True)
        rows = run_sparql(query)
        kept = 0
        for row in rows:
            title = row.get("itemLabel", {}).get("value", "").strip()
            if not title or BAD_TITLE_PATTERNS.search(title):
                continue

            desc = row.get("itemDescription", {}).get("value", "").strip()
            if desc and BAD_DESC_PATTERNS.search(desc):
                continue

            year = parse_year(row.get("date", {}).get("value", ""))
            if year is None:
                continue

            coord = parse_coord(row.get("coord", {}).get("value", ""))
            if coord is None:
                continue
            lat, lng = coord

            article_url = row.get("article", {}).get("value", "")
            if "/wiki/" not in article_url:
                continue
            wiki_title = urllib.parse.unquote(article_url.split("/wiki/", 1)[1]).replace(" ", "_")

            if cat_hint == "auto":
                qid = row.get("type", {}).get("value", "").split("/")[-1]
                category = TYPE_TO_CATEGORY.get(qid)
                if not category:
                    continue
            else:
                category = cat_hint

            sitelinks = int(float(row.get("sitelinks", {}).get("value", "0")))
            sig = map_sitelinks_to_significance(sitelinks)

            loc_label = row.get("locLabel", {}).get("value", "").strip()
            country_label = row.get("countryLabel", {}).get("value", "").strip()
            if loc_label and country_label and loc_label.lower() != country_label.lower():
                location_name = f"{loc_label}, {country_label}"
            elif loc_label:
                location_name = loc_label
            elif country_label:
                location_name = country_label
            else:
                location_name = title

            summary, ctx, what, leg = build_initial_text(title, year, location_name, category, desc)
            ev = make_event(
                eid=slugify_id(year, title),
                title=title,
                year=year,
                lat=lat,
                lng=lng,
                location_name=location_name,
                category=category,
                significance=sig,
                summary=summary,
                context=ctx,
                what_happened=what,
                legacy=leg,
                wiki_title=wiki_title,
            )
            ev["_sitelinks"] = sitelinks
            ev["_curated"] = False
            harvested.append(ev)
            kept += 1

        print(f"raw={len(rows)} valid={kept}", flush=True)
        time.sleep(0.35)

    return harvested


def deduplicate_and_balance(curated, harvested):
    """
    Merge Part A (priority) + Part B, deduplicate by wikiTitle & normalized title+year,
    then select up to TARGET_IDEAL events while balancing centuries, categories, and continents.
    """
    seen_wiki = set()
    seen_norm_year = set()
    seen_ids = set()

    merged_curated = []
    for ev in curated:
        ev["_curated"] = True
        ev["_sitelinks"] = 999
        wkey = ev["wikiTitle"].lower()
        nkey = (normalize_title(ev["title"]), ev["year"])
        seen_wiki.add(wkey)
        seen_norm_year.add(nkey)
        seen_ids.add(ev["id"])
        merged_curated.append(ev)

    # Sort harvested by sitelinks desc, then earlier year (keeps start date when P580 & P585 both exist)
    harvested.sort(key=lambda e: (-e["_sitelinks"], e["year"]))

    candidates = []
    for ev in harvested:
        wkey = ev["wikiTitle"].lower()
        ntitle = normalize_title(ev["title"])
        if not ntitle:
            continue
        # Check same wikiTitle or same normalized title within +/- 2 years
        if wkey in seen_wiki:
            continue
        if any((ntitle, ev["year"] + dy) in seen_norm_year for dy in (-2, -1, 0, 1, 2)):
            continue
        seen_wiki.add(wkey)
        seen_norm_year.add((ntitle, ev["year"]))
        candidates.append(ev)

    print(f"\nCurated count: {len(merged_curated)}, Deduplicated Wikidata candidates: {len(candidates)}", flush=True)

    # Score candidates to ensure balanced global, temporal, and category distribution
    if len(merged_curated) + len(candidates) <= TARGET_MAX:
        selected = merged_curated + candidates
    else:
        slots_left = TARGET_IDEAL - len(merged_curated)
        century_counts = Counter((e["year"] - 1) // 100 + 1 for e in merged_curated)
        cat_counts = Counter(e["category"] for e in merged_curated)
        region_counts = Counter(infer_region(e["lat"], e["lng"]) for e in merged_curated)

        selected_extra = []
        pool = list(candidates)
        while pool and len(selected_extra) < slots_left:
            best_idx = 0
            best_score = -1e9
            for i, ev in enumerate(pool):
                cent = (ev["year"] - 1) // 100 + 1
                cat = ev["category"]
                reg = infer_region(ev["lat"], ev["lng"])
                base = math.log2(max(ev["_sitelinks"], 2)) * 2.0
                # Encourage underrepresented centuries, categories, and non-European regions
                cent_bonus = 18.0 / (1.0 + century_counts[cent])
                cat_bonus = 24.0 / (1.0 + cat_counts[cat] * 0.25)
                reg_bonus = 16.0 / (1.0 + region_counts[reg] * 0.2)
                score = base + cent_bonus + cat_bonus + reg_bonus
                if score > best_score:
                    best_score = score
                    best_idx = i
            chosen = pool.pop(best_idx)
            selected_extra.append(chosen)
            century_counts[(chosen["year"] - 1) // 100 + 1] += 1
            cat_counts[chosen["category"]] += 1
            region_counts[infer_region(chosen["lat"], chosen["lng"])] += 1

        selected = merged_curated + selected_extra

    # Ensure unique IDs & strip private helper keys
    used_ids = set()
    final_events = []
    for ev in selected:
        ev.pop("_sitelinks", None)
        ev.pop("_curated", None)
        base_id = ev["id"]
        uid = base_id
        suffix = 2
        while uid in used_ids:
            uid = f"{base_id}-{suffix}"
            suffix += 1
        ev["id"] = uid
        used_ids.add(uid)
        final_events.append(ev)

    final_events.sort(key=lambda e: (e["year"], -e["significance"], e["title"]))
    return final_events


def validate_dataset(events):
    assert TARGET_MIN <= len(events) <= TARGET_MAX, f"Count {len(events)} outside [{TARGET_MIN}, {TARGET_MAX}]"
    ids = set()
    for ev in events:
        assert ev["id"] not in ids, f"Duplicate id: {ev['id']}"
        ids.add(ev["id"])
        assert isinstance(ev["year"], int) and 1 <= ev["year"] <= 2026, f"Bad year: {ev}"
        assert ev["dateDisplay"] == f"{ev['year']} AD"
        assert -85.0 <= ev["lat"] <= 85.0, f"Bad lat: {ev}"
        assert -180.0 <= ev["lng"] <= 180.0, f"Bad lng: {ev}"
        assert ev["category"] in ALLOWED_CATEGORIES, f"Bad category: {ev}"
        assert 1 <= ev["significance"] <= 10
        assert ev["summary"] and len(ev["summary"]) > 20
        dd = ev["deepDive"]
        assert dd["context"] and dd["whatHappened"] and dd["legacy"]
        assert ev["wikiTitle"] and ev["wikiUrl"].startswith("https://en.wikipedia.org/wiki/")


def print_stats(events):
    print("\n================ DATASET VERIFICATION ================")
    print(f"Total events: {len(events)}")

    by_cat = Counter(e["category"] for e in events)
    print("\nBy category:")
    for cat in sorted(ALLOWED_CATEGORIES):
        print(f"  {cat:12s}: {by_cat[cat]}")

    by_cent = Counter((e["year"] - 1) // 100 + 1 for e in events)
    print("\nBy century (1st to 21st):")
    for c in range(1, 22):
        suffix = "st" if c in (1, 21) else "nd" if c == 2 else "rd" if c == 3 else "th"
        print(f"  {c:2d}{suffix:2s} ({(c-1)*100+1:4d}-{min(c*100,2026):4d}): {by_cent[c]}")

    by_reg = Counter(infer_region(e["lat"], e["lng"]) for e in events)
    print("\nBy region:")
    for reg, cnt in by_reg.most_common():
        print(f"  {reg:20s}: {cnt}")

    bad_years = [e for e in events if not (1 <= e["year"] <= 2026)]
    bad_coords = [e for e in events if not (-85 <= e["lat"] <= 85 and -180 <= e["lng"] <= 180)]
    print(f"\nMalformed years: {len(bad_years)} | Malformed coordinates: {len(bad_coords)}")
    print("======================================================\n")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    curated = get_curated_milestones()
    print(f"Loaded {len(curated)} Part A curated milestones.", flush=True)

    harvested = harvest_wikidata()
    events = deduplicate_and_balance(curated, harvested)

    validate_dataset(events)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(events, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(events)} events to {OUTPUT_PATH}")
    print_stats(events)


if __name__ == "__main__":
    main()
