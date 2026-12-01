import json
import os

events = [
    # --- 801 - 900 AD (8 events) ---
    {
        "id": "evt-810-house-of-wisdom",
        "title": "Establishment of the House of Wisdom",
        "year": 810,
        "dateDisplay": "c. 810 AD",
        "lat": 33.3152,
        "lng": 44.3661,
        "locationName": "Baghdad, Abbasid Caliphate",
        "category": "science",
        "significance": 9,
        "summary": "Caliph al-Ma'mun founded the Grand House of Wisdom in Baghdad, sparking the Islamic Golden Age through massive translation and scientific inquiry.",
        "deepDive": {
            "context": "At the height of the early Abbasid Caliphate, Baghdad emerged as a glittering cosmopolitan metropolis connecting East and West. Intellectuals sought to gather all global knowledge under one roof, translating Greek, Persian, and Sanskrit texts into Arabic.",
            "whatHappened": "Scholars like al-Khwarizmi worked in the academy, pioneering algebra, astronomy, and optics. The institution fostered rigorous peer review, observational science, and unprecedented cross-cultural dialogue.",
            "legacy": "Preserved and vastly expanded ancient scientific knowledge, directly laying the intellectual foundations for the European Renaissance and modern mathematics."
        },
        "wikiTitle": "House_of_Wisdom",
        "wikiUrl": "https://en.wikipedia.org/wiki/House_of_Wisdom"
    },
    {
        "id": "evt-813-charlemagne-coronation",
        "title": "Coronation of Louis the Pious & Carolingian Renaissance",
        "year": 813,
        "dateDisplay": "813 AD",
        "lat": 48.5734,
        "lng": 7.7521,
        "locationName": "Aachen, Carolingian Empire",
        "category": "politics",
        "significance": 8,
        "summary": "Charlemagne crowned his son Louis the Pious, solidifying the Carolingian Renaissance and standardizing education across Western Europe.",
        "deepDive": {
            "context": "Following Charlemagne's imperial coronation in Rome, the Frankish realm sought enduring administrative and cultural unity across fractured European lands. Monasteries became hubs for copying classical manuscripts in standardized Carolingian minuscule.",
            "whatHappened": "Louis was associated in imperial rule at Aachen without papal intervention, emphasizing Frankish sovereignty. Scholars like Alcuin of York reformed schools, ensuring every monastery and cathedral maintained a scriptorium and school.",
            "legacy": "Saved countless ancient Roman texts from oblivion and created a unified script that eventually inspired modern lowercase typography."
        },
        "wikiTitle": "Carolingian_Renaissance",
        "wikiUrl": "https://en.wikipedia.org/wiki/Carolingian_Renaissance"
    },
    {
        "id": "evt-843-treaty-of-verdun",
        "title": "Treaty of Verdun",
        "year": 843,
        "dateDisplay": "August 843 AD",
        "lat": 49.1597,
        "lng": 5.3853,
        "locationName": "Verdun, West/Middle/East Francia",
        "category": "politics",
        "significance": 9,
        "summary": "Charlemagne's grandsons divided the Carolingian Empire into three kingdoms, laying the geopolitical foundations of modern France and Germany.",
        "deepDive": {
            "context": "After the death of Louis the Pious, bitter civil wars broke out among his three sons over the inheritance of the vast Frankish Empire. The fratricidal conflict threatened to destabilize all of Western Christendom.",
            "whatHappened": "Lothair I, Charles the Bald, and Louis the German signed the Treaty of Verdun, partitioning the empire along linguistic and geographic lines. Lothair kept the central strip and imperial title, while Charles took West Francia and Louis took East Francia.",
            "legacy": "Permanently fractured the universal Western empire and established linguistic and territorial borders that roughly prefigured modern European nation-states."
        },
        "wikiTitle": "Treaty_of_Verdun",
        "wikiUrl": "https://en.wikipedia.org/wiki/Treaty_of_Verdun"
    },
    {
        "id": "evt-868-diamond-sutra",
        "title": "Printing of the Diamond Sutra",
        "year": 868,
        "dateDisplay": "May 11, 868 AD",
        "lat": 40.1130,
        "lng": 94.6560,
        "locationName": "Dunhuang, Tang Dynasty China",
        "category": "science",
        "significance": 9,
        "summary": "Chinese artisans printed the Diamond Sutra using woodblock printing, creating the world's earliest complete dated printed book.",
        "deepDive": {
            "context": "During the prosperous Tang Dynasty, Buddhist devotion combined with advanced papermaking and carving techniques in northwest China. Monks sought ways to mass-produce sacred texts for widespread spiritual dissemination.",
            "whatHappened": "Commissioned by Wang Jie in honor of his parents, the scroll was meticulously carved onto wooden blocks and inked on mulberry paper. It was sealed inside the Mogao Caves until its rediscovery in 1900.",
            "legacy": "Revolutionized the dissemination of human knowledge centuries before Gutenberg, proving the viability of mass printing for literacy and culture."
        },
        "wikiTitle": "Diamond_Sutra",
        "wikiUrl": "https://en.wikipedia.org/wiki/Diamond_Sutra"
    },
    {
        "id": "evt-874-settlement-of-iceland",
        "title": "Norse Settlement of Iceland",
        "year": 874,
        "dateDisplay": "c. 874 AD",
        "lat": 64.1466,
        "lng": -21.9426,
        "locationName": "Reykjavík, Iceland",
        "category": "exploration",
        "significance": 8,
        "summary": "Ingólfr Arnarson established the first permanent Norse settlement in Iceland, initiating the Icelandic Age of Settlement.",
        "deepDive": {
            "context": "Driven by political consolidation in Norway under King Harald Fairhair and the adventurous spirit of the Viking Age, Norse chieftains looked west across the turbulent North Atlantic.",
            "whatHappened": "Arnarson cast his high-seat pillars overboard according to custom and settled where they washed ashore, naming the place Reykjavík. Soon, hundreds of Norse families followed, establishing farms and the Althing parliament.",
            "legacy": "Created a unique island republic that preserved ancient Norse sagas, poetry, and democratic assembly traditions for posterity."
        },
        "wikiTitle": "Settlement_of_Iceland",
        "wikiUrl": "https://en.wikipedia.org/wiki/Settlement_of_Iceland"
    },
    {
        "id": "evt-893-first-bulgarian-empire-golden-age",
        "title": "Council of Preslav & Cyrillic Development",
        "year": 893,
        "dateDisplay": "893 AD",
        "lat": 43.1492,
        "lng": 26.8167,
        "locationName": "Preslav, First Bulgarian Empire",
        "category": "culture",
        "significance": 8,
        "summary": "Tsar Simeon I convened the Council of Preslav, making Old Church Slavonic the official state and liturgical language and fostering the Cyrillic script.",
        "deepDive": {
            "context": "The First Bulgarian Empire sought cultural independence from Byzantine Greek and Frankish Latin dominance. Tsar Simeon envisioned Preslav as a radiant cultural capital rivalling Constantinople.",
            "whatHappened": "The council expelled Greek clergy and replaced Greek with Slavic in churches and courts. Scholars at the Preslav Literary School refined the early Cyrillic alphabet to accurately represent Slavic phonetics.",
            "legacy": "Spurred the spread of literacy and Orthodox Christianity across Eastern Europe and Russia, shaping Slavic identity to this day."
        },
        "wikiTitle": "Preslav_Literary_School",
        "wikiUrl": "https://en.wikipedia.org/wiki/Preslav_Literary_School"
    },
    {
        "id": "evt-870-great-heathen-army",
        "title": "Great Heathen Army Conquers East Anglia",
        "year": 870,
        "dateDisplay": "870 AD",
        "lat": 52.2405,
        "lng": 0.7243,
        "locationName": "Suffolk, Anglo-Saxon England",
        "category": "conflict",
        "significance": 8,
        "summary": "Viking forces captured King Edmund of East Anglia, subjugating northern and eastern England and establishing the Danelaw.",
        "deepDive": {
            "context": "Viking raiding parties evolved into a massive coalition of Norse warriors seeking land and conquest rather than mere plunder, landing on British shores under legendary commanders like Ivar the Boneless.",
            "whatHappened": "After defeating Northumbria and Mercia, the Viking army executed King Edmund with arrows when he refused to renounce Christ or share power with pagans. This broke Anglo-Saxon resistance across eastern Britain.",
            "legacy": "Led to the creation of the Danelaw, permanently infusing English language, law, and culture with Norse elements."
        },
        "wikiTitle": "Great_Heathen_Army",
        "wikiUrl": "https://en.wikipedia.org/wiki/Great_Heathen_Army"
    },
    {
        "id": "evt-820-al-khwarizmi-algebra",
        "title": "Al-Khwarizmi Publishes Compendious Book on Calculation",
        "year": 820,
        "dateDisplay": "c. 820 AD",
        "lat": 33.3152,
        "lng": 44.3661,
        "locationName": "Baghdad, Abbasid Caliphate",
        "category": "science",
        "significance": 9,
        "summary": "Persian mathematician al-Khwarizmi published his landmark treatise on 'al-jabr', founding modern algebra and introducing Hindu-Arabic numerals.",
        "deepDive": {
            "context": "Working in Baghdad's House of Wisdom, scholars needed systematic methods to solve practical problems in commerce, inheritance, and surveying without relying solely on geometry.",
            "whatHappened": "Al-Khwarizmi formulated systematic rules for completing and balancing equations, using Arabic terms that gave us the word 'algebra'. His name was also latinized to give us 'algorithm'.",
            "legacy": "Provided the foundational mathematical language used in all modern engineering, physics, and computer science."
        },
        "wikiTitle": "Al-Khwarizmi",
        "wikiUrl": "https://en.wikipedia.org/wiki/Al-Khwarizmi"
    },

    # --- 901 - 1000 AD (7 events) ---
    {
        "id": "evt-911-normandy-cession",
        "title": "Cession of Normandy to Rollo",
        "year": 911,
        "dateDisplay": "911 AD",
        "lat": 49.4432,
        "lng": 1.0999,
        "locationName": "Saint-Clair-sur-Epte, France",
        "category": "politics",
        "significance": 8,
        "summary": "King Charles the Simple granted lands around Rouen to Viking leader Rollo, creating the Duchy of Normandy.",
        "deepDive": {
            "context": "Decades of destructive Viking raids up the Seine River exhausted West Frankish defenses, forcing King Charles to seek a diplomatic solution to protect his realm.",
            "whatHappened": "Under the Treaty of Saint-Clair-sur-Epte, Rollo converted to Christianity and swore fealty to the king in exchange for ancestral lands in northern France. The Norse settlers rapidly intermarried and adopted French customs.",
            "legacy": "Forged the formidable Norman warrior culture that would conquer England in 1066 and influence Mediterranean politics for centuries."
        },
        "wikiTitle": "Rollo",
        "wikiUrl": "https://en.wikipedia.org/wiki/Rollo"
    },
    {
        "id": "evt-929-cordoba-caliphate",
        "title": "Establishment of the Caliphate of Córdoba",
        "year": 929,
        "dateDisplay": "January 929 AD",
        "lat": 37.8882,
        "lng": -4.7794,
        "locationName": "Córdoba, Al-Andalus",
        "category": "politics",
        "significance": 9,
        "summary": "Emir Abd al-Rahman III proclaimed himself Caliph of Córdoba, establishing Islamic Spain as an independent superpower rivalling Baghdad.",
        "deepDive": {
            "context": "Al-Andalus was suffering from internal rebellions and challenges from Fatimid expansion in North Africa. Abd al-Rahman III crushed domestic dissent and consolidated absolute imperial authority.",
            "whatHappened": "By taking the title of Caliph, Abd al-Rahman asserted spiritual and political equality with the Abbasids and Fatimids. Córdoba flourished into the most advanced city in Western Europe, featuring paved streets, streetlights, and vast libraries.",
            "legacy": "Cemented Al-Andalus as a beacon of philosophy, medicine, poetry, and religious tolerance in medieval Europe."
        },
        "wikiTitle": "Caliphate_of_Córdoba",
        "wikiUrl": "https://en.wikipedia.org/wiki/Caliphate_of_Córdoba"
    },
    {
        "id": "evt-960-song-dynasty-founding",
        "title": "Founding of the Song Dynasty",
        "year": 960,
        "dateDisplay": "February 4, 960 AD",
        "lat": 34.7466,
        "lng": 113.6253,
        "locationName": "Kaifeng, China",
        "category": "politics",
        "significance": 9,
        "summary": "General Zhao Kuangyin seized the throne as Emperor Taizu, reuniting central China and initiating the economically revolutionary Song Dynasty.",
        "deepDive": {
            "context": "Following the chaotic Five Dynasties and Ten Kingdoms period marked by ruthless warlordism, China was fractured and war-torn. Emperor Taizu prioritized civilian bureaucracy over military dominance.",
            "whatHappened": "Through swift military campaigns and astute political maneuvering, Zhao Kuangyin subjugated rival states. He instituted rigorous civil service examinations, empowering scholar-officials and curbing military coups.",
            "legacy": "Triggered China's medieval economic revolution, characterized by paper money, gunpowder warfare, movable-type printing, and maritime compass navigation."
        },
        "wikiTitle": "Emperor_Taizu_of_Song",
        "wikiUrl": "https://en.wikipedia.org/wiki/Emperor_Taizu_of_Song"
    },
    {
        "id": "evt-962-holy-roman-empire",
        "title": "Coronation of Otto I as Holy Roman Emperor",
        "year": 962,
        "dateDisplay": "February 2, 962 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome, Holy Roman Empire",
        "category": "politics",
        "significance": 9,
        "summary": "Pope John XII crowned King Otto I as Holy Roman Emperor, reviving imperial governance in Central Europe.",
        "deepDive": {
            "context": "East Francia faced relentless Magyar incursions and internal ducal strife. Otto I decisively defeated the Magyars at the Battle of Lechfeld (955) and intervened in Italian papal politics.",
            "whatHappened": "In exchange for protecting the Papacy from hostile Italian factions, Otto was anointed Emperor in Rome. This united the German kingdoms and northern Italy under a revived Roman imperial umbrella.",
            "legacy": "Established the Holy Roman Empire, a complex confederation that dominated Central European politics for over eight centuries until 1806."
        },
        "wikiTitle": "Otto_I,_Holy_Roman_Emperor",
        "wikiUrl": "https://en.wikipedia.org/wiki/Otto_I,_Holy_Roman_Emperor"
    },
    {
        "id": "evt-985-greenland-settlement",
        "title": "Norse Settlement of Greenland",
        "year": 985,
        "dateDisplay": "c. 985 AD",
        "lat": 61.1667,
        "lng": -45.4333,
        "locationName": "Brattahlíð, Greenland",
        "category": "exploration",
        "significance": 8,
        "summary": "Erik the Red led an expedition of Icelandic Norsemen to colonize the harsh southwestern coast of Greenland.",
        "deepDive": {
            "context": "Exiled from Iceland for manslaughter, Erik the Red explored the icy western fjords of the massive Arctic island. He named it 'Greenland' to entice prospective settlers despite its frigid climate.",
            "whatHappened": "Fleets of ships sailed from Iceland, establishing two main settlements (the Eastern and Western Settlements). Farmers raised sheep and cattle and traded walrus ivory with European merchants.",
            "legacy": "Extended Viking presence deep into the North Atlantic and served as the staging ground for Leif Erikson's voyage to North America."
        },
        "wikiTitle": "Erik_the_Red",
        "wikiUrl": "https://en.wikipedia.org/wiki/Erik_the_Red"
    },
    {
        "id": "evt-988-christianization-of-kievan-rus",
        "title": "Christianization of Kievan Rus",
        "year": 988,
        "dateDisplay": "988 AD",
        "lat": 50.4501,
        "lng": 30.5234,
        "locationName": "Kyiv, Kievan Rus",
        "category": "culture",
        "significance": 9,
        "summary": "Grand Prince Vladimir the Great converted to Orthodox Christianity and baptized the citizens of Kyiv in the Dnieper River.",
        "deepDive": {
            "context": "Kievan Rus was a sprawling confederation of East Slavic tribes practicing diverse pagan religions. Vladimir sought a unifying monotheistic faith that would legitimize his rule and forge diplomatic ties with Byzantine emperors.",
            "whatHappened": "According to chronicles, emissaries reported back from Constantinople's Hagia Sophia that they 'knew not whether we were in heaven or on earth.' Vladimir married a Byzantine princess and ordered mass baptisms in Kyiv.",
            "legacy": "Aligned Eastern Slavic civilization with Byzantine culture, law, architecture, and literacy, shaping the heritage of Russia, Ukraine, and Belarus."
        },
        "wikiTitle": "Christianization_of_Kievan_Rus",
        "wikiUrl": "https://en.wikipedia.org/wiki/Christianization_of_Kievan_Rus"
    },
    {
        "id": "evt-975-al-azhar-university",
        "title": "Foundation of Al-Azhar Mosque and University",
        "year": 975,
        "dateDisplay": "975 AD",
        "lat": 30.0444,
        "lng": 31.2619,
        "locationName": "Cairo, Fatimid Caliphate",
        "category": "culture",
        "significance": 8,
        "summary": "The Fatimid Caliphate founded Al-Azhar Mosque in Cairo, which evolved into one of the world's premier centers of Islamic learning.",
        "deepDive": {
            "context": "Following the Fatimid conquest of Egypt and the founding of Cairo as their imperial capital, the dynasty needed a spiritual and educational anchor for Ismaili Shia scholarship.",
            "whatHappened": "Constructed by commander Jawhar al-Siqilli, Al-Azhar quickly expanded beyond prayers into a university hosting scholars teaching grammar, logic, rhetoric, and astronomy.",
            "legacy": "Became the intellectual heart of the Islamic world, continuing to issue authoritative religious guidance and education over a millennium later."
        },
        "wikiTitle": "Al-Azhar_University",
        "wikiUrl": "https://en.wikipedia.org/wiki/Al-Azhar_University"
    },

    # --- 1001 - 1100 AD (7 events) ---
    {
        "id": "evt-1000-vinland",
        "title": "Leif Erikson Lands in Vinland",
        "year": 1000,
        "dateDisplay": "c. 1000 AD",
        "lat": 51.5958,
        "lng": -55.5342,
        "locationName": "L'Anse aux Meadows, Newfoundland",
        "category": "exploration",
        "significance": 9,
        "summary": "Norse explorer Leif Erikson established a settlement at L'Anse aux Meadows, marking the first documented European landfall in North America.",
        "deepDive": {
            "context": "Hearing tales from Bjarni Herjólfsson of unknown lands west of Greenland, Leif Erikson purchased a ship and sailed south with 35 men to explore timber-rich coasts.",
            "whatHappened": "They explored Helluland and Markland before making camp at Vinland (Newfoundland), where they built timber longhouses, gathered grapes, and encountered native 'Skraelings'.",
            "legacy": "Proved transatlantic contact centuries before Columbus, commemorated today by the archaeological treasures of L'Anse aux Meadows."
        },
        "wikiTitle": "L%27Anse_aux_Meadows",
        "wikiUrl": "https://en.wikipedia.org/wiki/L%27Anse_aux_Meadows"
    },
    {
        "id": "evt-1054-great-schism",
        "title": "The Great Schism",
        "year": 1054,
        "dateDisplay": "July 16, 1054 AD",
        "lat": 41.9028,
        "lng": 12.4964,
        "locationName": "Rome and Constantinople",
        "category": "culture",
        "significance": 10,
        "summary": "Mutual excommunications between Rome and Constantinople shattered Christian unity, permanently dividing Western Catholicism and Eastern Orthodoxy.",
        "deepDive": {
            "context": "Centuries of theological disputes (such as the Filioque clause), linguistic barriers (Latin versus Greek), and rivalry over papal supremacy strained relations between the Western and Eastern churches.",
            "whatHappened": "Cardinal Humbert marched into Constantinople's Hagia Sophia and slammed a papal bull of excommunication on the altar. Patriarch Michael I Cerularius retaliated by excommunicating the papal legates.",
            "legacy": "Created a profound cultural and religious rift across Europe that persists to this day, heavily influencing geopolitical alignments."
        },
        "wikiTitle": "East%E2%80%93West_Schism",
        "wikiUrl": "https://en.wikipedia.org/wiki/East%E2%80%93West_Schism"
    },
    {
        "id": "evt-1066-battle-of-hastings",
        "title": "Normans Conquer England at the Battle of Hastings",
        "year": 1066,
        "dateDisplay": "October 14, 1066 AD",
        "lat": 50.9142,
        "lng": 0.4883,
        "locationName": "Hastings, England",
        "category": "conflict",
        "significance": 10,
        "summary": "William, Duke of Normandy, defeated King Harold Godwinson at the Battle of Hastings, conquering England and altering European history.",
        "deepDive": {
            "context": "Upon the death of Anglo-Saxon King Edward the Confessor, three rival claimants vied for the English crown. William of Normandy assembled a massive invasion fleet across the English Channel.",
            "whatHappened": "In a ferocious all-day battle, the exhausted Anglo-Saxon shield wall was broken by Norman cavalry feints. King Harold was killed in the fray, leaving William victorious.",
            "legacy": "Ended Anglo-Saxon rule, introduced continental feudalism, compiled the Domesday Book, and fused Old English with Norman French to create modern English."
        },
        "wikiTitle": "Battle_of_Hastings",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Hastings"
    },
    {
        "id": "evt-1088-university-of-boloigna",
        "title": "Foundation of the University of Bologna",
        "year": 1088,
        "dateDisplay": "1088 AD",
        "lat": 44.4949,
        "lng": 11.3426,
        "locationName": "Bologna, Italy",
        "category": "science",
        "significance": 9,
        "summary": "The University of Bologna was founded, establishing the institutional model for higher education and degree-granting in Western civilization.",
        "deepDive": {
            "context": "In medieval northern Italy, a burgeoning revival of Roman civil law inspired students to band together to hire scholars and study legal codes systematically.",
            "whatHappened": "Students formed 'universitates' (guilds) to protect their rights against local authorities and negotiate fair tuition with masters like Irnerius. The institution soon expanded to medicine and theology.",
            "legacy": "Invented the modern university system, academic degrees, and institutional research frameworks emulated worldwide."
        },
        "wikiTitle": "University_of_Bologna",
        "wikiUrl": "https://en.wikipedia.org/wiki/University_of_Bologna"
    },
    {
        "id": "evt-1095-first-crusade",
        "title": "Pope Urban II Proclaims the First Crusade",
        "year": 1095,
        "dateDisplay": "November 27, 1095 AD",
        "lat": 45.3857,
        "lng": 4.8911,
        "locationName": "Clermont, France",
        "category": "conflict",
        "significance": 10,
        "summary": "Pope Urban II called for a holy war to liberate Jerusalem from Muslim rule, launching the turbulent Crusades era.",
        "deepDive": {
            "context": "Byzantine Emperor Alexios I Komnenos appealed to the Pope for mercenary aid against Seljuk Turkish advances in Anatolia. Urban saw an opportunity to heal the Great Schism and channel European knightly violence outward.",
            "whatHappened": "At the Council of Clermont, Urban preached a stirring sermon promising spiritual remission of sins for all who fought to reclaim the Holy Land. Thousands cried 'Deus vult!' and sewed crosses onto their tunics.",
            "legacy": "Sparked two centuries of bloody religious warfare, fostering deep-seated East-West hostility while catalyzing Mediterranean trade and cultural exchange."
        },
        "wikiTitle": "First_Crusade",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Crusade"
    },
    {
        "id": "evt-1077-walk-to-canossa",
        "title": "The Walk to Canossa",
        "year": 1077,
        "dateDisplay": "January 1077 AD",
        "lat": 44.5583,
        "lng": 10.3047,
        "locationName": "Canossa Castle, Italy",
        "category": "politics",
        "significance": 8,
        "summary": "Holy Roman Emperor Henry IV stood barefoot in the snow outside Canossa Castle to beg forgiveness from Pope Gregory VII during the Investiture Controversy.",
        "deepDive": {
            "context": "A fierce ideological struggle erupted between Church and State over who held the divine right to appoint bishops—the Pope or the Emperor.",
            "whatHappened": "When Pope Gregory VII excommunicated Emperor Henry IV and released his subjects from fealty, rebellious German princes forced Henry to seek absolution. Henry stood penitent in the winter cold for three days until the Pope lifted the ban.",
            "legacy": "A dramatic turning point in European history that established the moral supremacy of the papacy over secular monarchs in religious matters."
        },
        "wikiTitle": "Walk_to_Canossa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Walk_to_Canossa"
    },
    {
        "id": "evt-1086-domesday-book",
        "title": "Completion of the Domesday Book",
        "year": 1086,
        "dateDisplay": "1086 AD",
        "lat": 51.7520,
        "lng": -1.2577,
        "locationName": "Winchester, England",
        "category": "politics",
        "significance": 8,
        "summary": "King William I ordered a comprehensive survey of English landholdings and wealth, compiled in the famous Domesday Book.",
        "deepDive": {
            "context": "Following the Norman Conquest, King William needed an exhaustive accounting of his new realm's taxable resources, livestock, and land ownership to secure royal revenue.",
            "whatHappened": "Royal commissioners traveled across every shire, interrogating local juries about property values before and after 1066. The resulting manuscript was so thorough that contemporaries called it 'Domesday' (Day of Judgment) because its records were unappealable.",
            "legacy": "Provides historians with the most complete statistical portrait of any medieval kingdom, preserving ancient place names and economic structures."
        },
        "wikiTitle": "Domesday_Book",
        "wikiUrl": "https://en.wikipedia.org/wiki/Domesday_Book"
    },

    # --- 1101 - 1200 AD (7 events) ---
    {
        "id": "evt-1113-angkor-wat",
        "title": "Construction of Angkor Wat Begins",
        "year": 1113,
        "dateDisplay": "c. 1113 AD",
        "lat": 13.4125,
        "lng": 103.8670,
        "locationName": "Angkor, Khmer Empire",
        "category": "culture",
        "significance": 9,
        "summary": "King Suryavarman II initiated the construction of Angkor Wat, the largest religious monument in the world and architectural masterpiece of the Khmer Empire.",
        "deepDive": {
            "context": "At the height of its power, the Khmer Empire dominated mainland Southeast Asia from the Mekong River to the Bay of Bengal, fueled by sophisticated hydraulic rice agriculture.",
            "whatHappened": "Tens of thousands of artisans, sculptors, and laborers carved millions of sandstone blocks to construct a majestic temple complex dedicated to Vishnu, featuring intricate bas-reliefs of Hindu epics.",
            "legacy": "Stands as an enduring testament to Southeast Asian architectural brilliance and remains a national symbol of Cambodia."
        },
        "wikiTitle": "Angkor_Wat",
        "wikiUrl": "https://en.wikipedia.org/wiki/Angkor_Wat"
    },
    {
        "id": "evt-1170-thomas-becket",
        "title": "Assassination of Thomas Becket",
        "year": 1170,
        "dateDisplay": "December 29, 1170 AD",
        "lat": 51.2797,
        "lng": 1.0828,
        "locationName": "Canterbury Cathedral, England",
        "category": "conflict",
        "significance": 8,
        "summary": "Archbishop Thomas Becket was murdered inside Canterbury Cathedral by knights of King Henry II, sparking international outrage.",
        "deepDive": {
            "context": "King Henry II appointed his close friend Thomas Becket as Archbishop of Canterbury, expecting him to subordinate church courts to royal authority. Instead, Becket fiercely defended church privileges.",
            "whatHappened": "Exasperated by Becket's defiance, Henry famously exclaimed, 'Will no one rid me of this turbulent priest?' Four knights interpreted this literally, storming Canterbury Cathedral and hacking Becket to death before the altar.",
            "legacy": "Turned Becket into a martyr and saint overnight, forcing Henry II to perform penance and abandon his efforts to control church courts."
        },
        "wikiTitle": "Thomas_Becket",
        "wikiUrl": "https://en.wikipedia.org/wiki/Thomas_Becket"
    },
    {
        "id": "evt-1187-battle-of-cattin",
        "title": "Saladin Captures Jerusalem at the Battle of Hattin",
        "year": 1187,
        "dateDisplay": "July 4, 1187 AD",
        "lat": 32.7844,
        "lng": 35.4544,
        "locationName": "Hattin, Kingdom of Jerusalem",
        "category": "conflict",
        "significance": 10,
        "summary": "Sultan Saladin annihilated the Crusader army at the Horns of Hattin and recaptured Jerusalem, ending 88 years of Crusader rule.",
        "deepDive": {
            "context": "Ayyubid Sultan Saladin successfully united Muslim Syria and Egypt into a formidable coalition dedicated to driving Frankish Crusaders out of the Levant.",
            "whatHappened": "Saladin lured the thirsty Crusader army into a waterless trap at Hattin. Surrounded and exhausted, the Christian forces were routed, leading shortly thereafter to the surrender of Jerusalem.",
            "legacy": "Prompted the Third Crusade and reshaped the geopolitical balance of the medieval Middle East."
        },
        "wikiTitle": "Battle_of_Hattin",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Hattin"
    },
    {
        "id": "evt-1192-kamakura-shogunate",
        "title": "Establishment of the Kamakura Shogunate",
        "year": 1192,
        "dateDisplay": "1192 AD",
        "lat": 35.3192,
        "lng": 139.5500,
        "locationName": "Kamakura, Japan",
        "category": "politics",
        "significance": 9,
        "summary": "Minamoto no Yoritomo was appointed Seii Tai-shogun, inaugurating nearly seven centuries of samurai military government in Japan.",
        "deepDive": {
            "context": "Following the Genpei War, the warrior Minamoto clan vanquished their rivals the Taira, shattering the civilian dominance of the imperial court in Kyoto.",
            "whatHappened": "Yoritomo established a military bakufu (tent government) in Kamakura, exercising actual governance while leaving the Emperor as a figurehead in Kyoto. This formalized feudal bushido values.",
            "legacy": "Began Japan's feudal era, shifting power decisively from court aristocrats to samurai warlords."
        },
        "wikiTitle": "Kamakura_Shogunate",
        "wikiUrl": "https://en.wikipedia.org/wiki/Kamakura_Shogunate"
    },
    {
        "id": "evt-1150-great-zimbabwe",
        "title": "Rise of Great Zimbabwe",
        "year": 1150,
        "dateDisplay": "c. 1150 AD",
        "lat": -20.2667,
        "lng": 30.9333,
        "locationName": "Great Zimbabwe, Kingdom of Mapungubwe/Zimbabwe",
        "category": "culture",
        "significance": 8,
        "summary": "Construction began on the monumental stone city of Great Zimbabwe, center of a vast African trading empire.",
        "deepDive": {
            "context": "The Shona people harnessed rich local cattle pastures, gold deposits, and ivory networks to build a sophisticated civilization connecting the African interior to Indian Ocean trade ports.",
            "whatHappened": "Master masons built enormous dry-stone walls without mortar, enclosing royal palaces and ceremonial enclosures that housed thousands of inhabitants at its peak.",
            "legacy": "Stands as Sub-Saharan Africa's greatest pre-colonial architectural marvel, giving the modern nation of Zimbabwe its name."
        },
        "wikiTitle": "Great_Zimbabwe",
        "wikiUrl": "https://en.wikipedia.org/wiki/Great_Zimbabwe"
    },
    {
        "id": "evt-1125-li-qingzhao",
        "title": "Li Qingzhao Masters Song Dynasty Poetry",
        "year": 1125,
        "dateDisplay": "c. 1125 AD",
        "lat": 36.6512,
        "lng": 117.1201,
        "locationName": "Jinan, Song Dynasty China",
        "category": "culture",
        "significance": 8,
        "summary": "Li Qingzhao, widely regarded as China's greatest female poet, composed groundbreaking ci poetry during the cultural peak of the Song Dynasty.",
        "deepDive": {
            "context": "The Song era cultivated refined artistic expression, calligraphy, and lyric poetry, allowing educated elites to excel in literary salons.",
            "whatHappened": "Li Qingzhao mastered the delicate ci poetry form, capturing deep emotion, nature, and the trauma of fleeing southward during the Jurchen invasion.",
            "legacy": "Cemented female literary genius in classical Chinese history and set an unmatched benchmark for lyrical verse."
        },
        "wikiTitle": "Li_Qingzhao",
        "wikiUrl": "https://en.wikipedia.org/wiki/Li_Qingzhao"
    },
    {
        "id": "evt-1180-paris-university",
        "title": "Charter of the University of Paris",
        "year": 1180,
        "dateDisplay": "c. 1180 AD",
        "lat": 48.8566,
        "lng": 2.3522,
        "locationName": "Paris, France",
        "category": "science",
        "significance": 8,
        "summary": "The University of Paris (Sorbonne) received its royal charter, becoming the intellectual epicenter of medieval European scholasticism.",
        "deepDive": {
            "context": "Cathedral schools in Paris attracted brilliant thinkers like Peter Abelard, drawing thousands of students eager to debate theology and philosophy.",
            "whatHappened": "Scholars organized into faculties, developing rigorous methods of scholastic debate that reconciled Christian theology with newly rediscovered Aristotelian philosophy.",
            "legacy": "Trained generations of European statesmen, popes, and philosophers, serving as the architectural template for Oxford and Cambridge."
        },
        "wikiTitle": "University_of_Paris",
        "wikiUrl": "https://en.wikipedia.org/wiki/University_of_Paris"
    },

    # --- 1201 - 1300 AD (7 events) ---
    {
        "id": "evt-1206-mongol-empire",
        "title": "Genghis Khan Proclaimed Great Khan",
        "year": 1206,
        "dateDisplay": "Spring 1206 AD",
        "lat": 47.1972,
        "lng": 111.9622,
        "locationName": "Onon River, Mongol Empire",
        "category": "politics",
        "significance": 10,
        "summary": "Temüjin was elected Genghis Khan at a great kurultai, uniting the nomadic tribes and launching the Mongol conquest of Eurasia.",
        "deepDive": {
            "context": "Centuries of brutal tribal warfare kept the Mongolian steppes fractured. Temüjin outmaneuvered rival chieftains through brilliant meritocratic alliances and psychological warfare.",
            "whatHappened": "At the kurultai along the Onon River, he was proclaimed 'Universal Ruler', instituted the Yassa legal code, and organized invincible horse-archer tumemens.",
            "legacy": "Created the largest contiguous land empire in human history, connecting East and West through the Pax Mongolica and revolutionizing global trade."
        },
        "wikiTitle": "Genghis_Khan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Genghis_Khan"
    },
    {
        "id": "evt-1215-magna-carta",
        "title": "Signing of the Magna Carta",
        "year": 1215,
        "dateDisplay": "June 15, 1215 AD",
        "lat": 51.4393,
        "lng": -0.5562,
        "locationName": "Runnymede, England",
        "category": "politics",
        "significance": 10,
        "summary": "King John was forced by rebellious barons to seal the Magna Carta at Runnymede, establishing the foundational principle that royal power is limited by law.",
        "deepDive": {
            "context": "King John's disastrous military campaigns in France and exorbitant taxation drove English barons to the brink of armed rebellion.",
            "whatHappened": "Cornered by rebel forces, John affixed his seal to the 'Great Charter', guaranteeing feudal rights, habeas corpus protection, and the principle that no freeman could be imprisoned without lawful judgment.",
            "legacy": "Became the bedrock of constitutional democracy, human rights, and legal systems across the modern democratic world."
        },
        "wikiTitle": "Magna_Carta",
        "wikiUrl": "https://en.wikipedia.org/wiki/Magna_Carta"
    },
    {
        "id": "evt-1258-baghdad-siege",
        "title": "Mongol Sack of Baghdad",
        "year": 1258,
        "dateDisplay": "February 10, 1258 AD",
        "lat": 33.3152,
        "lng": 44.3661,
        "locationName": "Baghdad, Abbasid Caliphate",
        "category": "conflict",
        "significance": 10,
        "summary": "Mongol armies under Hulagu Khan captured and sacked Baghdad, executing the last Abbasid caliph and ending the Islamic Golden Age.",
        "deepDive": {
            "context": "As the Mongol Empire swept westward, Caliph al-Musta'sim refused demands for submission, confident that divine wrath would protect the seat of Islam.",
            "whatHappened": "Hulagu's forces breached Baghdad's walls after a brutal siege. The city was pillaged, mosques and libraries destroyed, and the Tigris river famously ran black with ink from lost manuscripts and red with blood.",
            "legacy": "Ended the Abbasid Caliphate, permanently shifted Islamic cultural centers to Cairo and Delhi, and reoriented Eurasian trade."
        },
        "wikiTitle": "Siege_of_Baghdad_(1258)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Siege_of_Baghdad_(1258)"
    },
    {
        "id": "evt-1271-marco-polo",
        "title": "Marco Polo Sets Out for Asia",
        "year": 1271,
        "dateDisplay": "1271 AD",
        "lat": 45.4408,
        "lng": 12.3155,
        "locationName": "Venice, Italy",
        "category": "exploration",
        "significance": 9,
        "summary": "Young Venetian merchant Marco Polo departed on his legendary epic journey to the court of Kublai Khan in China.",
        "deepDive": {
            "context": "Encouraged by his father and uncle who had previously visited China, Marco embarked across mountain ranges and deserts along the Silk Road during the safety of the Pax Mongolica.",
            "whatHappened": "Traveling for over three years, the Polos reached Khanbaliq (Beijing). Marco entered the service of Kublai Khan, traveling extensively across China as an imperial envoy.",
            "legacy": "His published travel memoirs opened European eyes to the wonders of Asian civilization, inspiring future explorers like Christopher Columbus."
        },
        "wikiTitle": "Marco_Polo",
        "wikiUrl": "https://en.wikipedia.org/wiki/Marco_Polo"
    },
    {
        "id": "evt-1274-kamikaze-storms",
        "title": "Kamikaze Storms Repel Mongol Invasion of Japan",
        "year": 1274,
        "dateDisplay": "November 1274 AD",
        "lat": 33.9750,
        "lng": 130.9333,
        "locationName": "Hakata Bay, Japan",
        "category": "conflict",
        "significance": 9,
        "summary": "A miraculous typhoon ('kamikaze') destroyed Kublai Khan's invasion fleet at Hakata Bay, saving Japan from Mongol conquest.",
        "deepDive": {
            "context": "Having conquered China and Korea, Kublai Khan demanded Japanese submission. When samurai warlords rebuffed his envoys, he assembled a massive invasion armada.",
            "whatHappened": "Samurai forces fought fiercely on the beaches of Hakata Bay against Mongol gunpowder bombs. Before the battle concluded, a ferocious autumn typhoon struck the anchorage, smashing hundreds of ships against the rocky shore.",
            "legacy": "Preserved Japanese independence and gave birth to the enduring national myth of the divine 'kamikaze' wind."
        },
        "wikiTitle": "Mongol_invasions_of_Japan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Mongol_invasions_of_Japan"
    },
    {
        "id": "evt-1299-ottoman-empire",
        "title": "Founding of the Ottoman Empire",
        "year": 1299,
        "dateDisplay": "c. 1299 AD",
        "lat": 40.1828,
        "lng": 29.0665,
        "locationName": "Söğüt, Anatolia",
        "category": "politics",
        "significance": 9,
        "summary": "Turkish tribal leader Osman I declared independence from the Seljuk Sultanate, establishing the dynasty that would rule the Ottoman Empire.",
        "deepDive": {
            "context": "Following the collapse of centralized Seljuk authority in Anatolia, numerous Turkic ghazi principalities vied for supremacy on the Byzantine frontier.",
            "whatHappened": "Osman I skillfully consolidated small border fiefdoms around Söğüt through diplomacy and raids against crumbling Byzantine outposts, laying the foundation for an imperial dynasty.",
            "legacy": "Created one of history's most powerful transcontinental empires, spanning three continents for over six centuries."
        },
        "wikiTitle": "Osman_I",
        "wikiUrl": "https://en.wikipedia.org/wiki/Osman_I"
    },
    {
        "id": "evt-1240-mali-empire",
        "title": "Battle of Kirina & Rise of the Mali Empire",
        "year": 1240,
        "dateDisplay": "c. 1240 AD",
        "lat": 12.6392,
        "lng": -8.0029,
        "locationName": "Kirina, Mali Empire",
        "category": "politics",
        "significance": 8,
        "summary": "Sundiata Keita defeated the Sosso Empire at the Battle of Kirina, founding the legendary Mali Empire and its golden trade routes.",
        "deepDive": {
            "context": "West Africa's gold and salt trade was destabilized following the fall of ancient Ghana, leaving local populations subject to harsh Sosso warlords.",
            "whatHappened": "Exiled prince Sundiata Keita rallied allied clans and defeated King Soumaoro Kanté at Kirina, establishing a centralized imperial constitution known as the Kurukan Fuga.",
            "legacy": "Secured West Africa's economic dominance and paved the way for the legendary reigns of Mansa Musa and Timbuktu's golden age."
        },
        "wikiTitle": "Sundiata_Keita",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sundiata_Keita"
    },

    # --- 1301 - 1400 AD (7 events) ---
    {
        "id": "evt-1324-mansa-musa-pilgrimage",
        "title": "Mansa Musa's Pilgrimage to Mecca",
        "year": 1324,
        "dateDisplay": "1324 AD",
        "lat": 21.4225,
        "lng": 39.8262,
        "locationName": "Mecca and Cairo",
        "category": "exploration",
        "significance": 10,
        "summary": "Mansa Musa, Emperor of Mali, embarked on a lavish pilgrimage to Mecca, distributing so much gold along the way that he accidentally crashed the Cairo gold market.",
        "deepDive": {
            "context": "The Mali Empire controlled vast trans-Saharan gold fields, making its monarchs fabulously wealthy. Mansa Musa sought to showcase Mali's grandeur on the international stage.",
            "whatHappened": "Traveling with a caravan of tens of thousands of soldiers, heralds, and camels laden with hundreds of pounds of gold, Musa spent and gifted lavishly in Cairo, Medina, and Mecca.",
            "legacy": "Put West Africa firmly on medieval European and Islamic maps, inspiring Catalan cartographers to depict Mali with gold crowns."
        },
        "wikiTitle": "Mansa_Musa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Mansa_Musa"
    },
    {
        "id": "evt-1347-black-death",
        "title": "Outbreak of the Black Death in Europe",
        "year": 1347,
        "dateDisplay": "October 1347 AD",
        "lat": 44.4056,
        "lng": 8.9463,
        "locationName": "Messina and Genoa, Europe",
        "category": "disaster",
        "significance": 10,
        "summary": "Genovese trading ships brought the bubonic plague from Caffa to Sicily, unleashing the Black Death pandemic that killed up to 60% of Europe's population.",
        "deepDive": {
            "context": "The pandemic originated in Asia and traveled along Mongol trade routes, striking Genoese trading outposts in the Crimea before boarding merchant galleys bound for the Mediterranean.",
            "whatHappened": "Carried by fleas on rats, Yersinia pestis ravaged cities and countryside alike with terrifying speed. Swollen lymph nodes, high fever, and black boils led to death within days, overwhelming burial grounds.",
            "legacy": "Decimated European demographics, shattered feudal labor systems, triggered peasant revolts, and accelerated social mobility."
        },
        "wikiTitle": "Black_Death",
        "wikiUrl": "https://en.wikipedia.org/wiki/Black_Death"
    },
    {
        "id": "evt-1325-tenochtitlan",
        "title": "Founding of Tenochtitlan",
        "year": 1325,
        "dateDisplay": "1325 AD",
        "lat": 19.4326,
        "lng": -99.1332,
        "locationName": "Lake Texcoco, Aztec Empire",
        "category": "politics",
        "significance": 9,
        "summary": "The Mexica people spotted an eagle perched on a cactus eating a snake on a swampy island in Lake Texcoco, founding their capital city Tenochtitlan.",
        "deepDive": {
            "context": "Exiled and marginalized across the Valley of Mexico, the wandering Mexica tribe followed prophecy to find their permanent home in an inhospitable marsh.",
            "whatHappened": "Engineering artificial floating gardens (chinampas) and massive causeways, the Mexica transformed the swamp into a magnificent island metropolis of grand pyramids and canals.",
            "legacy": "Grew into the heart of the mighty Aztec Empire, dominating Mesoamerica until the Spanish conquest in 1521."
        },
        "wikiTitle": "Tenochtitlan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Tenochtitlan"
    },
    {
        "id": "evt-1368-ming-dynasty",
        "title": "Founding of the Ming Dynasty",
        "year": 1368,
        "dateDisplay": "January 23, 1368 AD",
        "lat": 32.0603,
        "lng": 118.7969,
        "locationName": "Nanjing, China",
        "category": "politics",
        "significance": 9,
        "summary": "Zhu Yuanzhang captured Khanbaliq, expelled the Mongol Yuan Dynasty, and founded the glorious Ming Dynasty.",
        "deepDive": {
            "context": "Decades of peasant uprisings, famines, and corrupt Mongol governance led to the collapse of the Yuan Dynasty across China.",
            "whatHappened": "Rebel leader Zhu Yuanzhang, a former Buddhist monk and peasant, proclaimed himself the Hongwu Emperor in Nanjing, restoring Han Chinese imperial rule.",
            "legacy": "Presided over a golden age of art, porcelain production, monumental Great Wall construction, and global maritime expeditions."
        },
        "wikiTitle": "Hongwu_Emperor",
        "wikiUrl": "https://en.wikipedia.org/wiki/Hongwu_Emperor"
    },
    {
        "id": "evt-1378-great-schism-papacy",
        "title": "Western Schism of the Papacy",
        "year": 1378,
        "dateDisplay": "1378 AD",
        "lat": 43.9493,
        "lng": 4.8055,
        "locationName": "Rome and Avignon",
        "category": "culture",
        "significance": 8,
        "summary": "The election of rival popes in Rome and Avignon split Western Christendom, deeply eroding papal authority for decades.",
        "deepDive": {
            "context": "Following the return of the papacy from Avignon to Rome, fractious cardinals elected an Italian pope but quickly regretted it, electing a rival French pope.",
            "whatHappened": "Two—and later three—simultaneous popes excommunicated each other, dividing European monarchies along political loyalties and sowing widespread cynicism.",
            "legacy": "Weakened the moral authority of the medieval church, directly paving the way for the Protestant Reformation."
        },
        "wikiTitle": "Western_Schism",
        "wikiUrl": "https://en.wikipedia.org/wiki/Western_Schism"
    },
    {
        "id": "evt-1389-battle-of-kosovo",
        "title": "Battle of Kosovo",
        "year": 1389,
        "dateDisplay": "June 15, 1389 AD",
        "lat": 42.6026,
        "lng": 21.1350,
        "locationName": "Kosovo Field, Balkans",
        "category": "conflict",
        "significance": 9,
        "summary": "Ottoman forces under Sultan Murad I clashed with a Balkan coalition led by Prince Lazar at the legendary Battle of Kosovo.",
        "deepDive": {
            "context": "As the Ottoman Empire expanded rapidly into the Balkans, Serbian principalities formed a desperate alliance to halt Turkish conquest.",
            "whatHappened": "In a bitterly contested battle where both Sultan Murad I and Prince Lazar were killed, the Serbian nobility was decimated, leading to eventual Ottoman suzerainty.",
            "legacy": "Became the cornerstone of Serbian national identity and folklore, memorialized for centuries in epic poetry."
        },
        "wikiTitle": "Battle_of_Kosovo",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Kosovo"
    },
    {
        "id": "evt-1336-timur-empire",
        "title": "Rise of Timur (Tamerlane)",
        "year": 1336,
        "dateDisplay": "April 9, 1336 AD",
        "lat": 39.6542,
        "lng": 66.9597,
        "locationName": "Samarkand, Timurid Empire",
        "category": "conflict",
        "significance": 9,
        "summary": "Turco-Mongol conqueror Timur began forging the devastating Timurid Empire from his dazzling capital in Samarkand.",
        "deepDive": {
            "context": "Following the fracturing of the Mongol Chagatai Khanate, Central Asia lacked a unifying warlord until the rise of Timur.",
            "whatHappened": "Displaying ruthless military genius, Timur swept across Persia, India, Syria, and Anatolia, erecting pyramids of skulls while patronizing magnificent Islamic architecture in Samarkand.",
            "legacy": "Created a brilliant cultural renaissance in Persian art and architecture while drastically redrawing the geopolitical map of Eurasia."
        },
        "wikiTitle": "Timur",
        "wikiUrl": "https://en.wikipedia.org/wiki/Timur"
    },

    # --- 1401 - 1500 AD (7 events) ---
    {
        "id": "evt-1405-zheng-he",
        "title": "Zheng He Sets Sail on Treasure Voyages",
        "year": 1405,
        "dateDisplay": "July 11, 1405 AD",
        "lat": 31.0529,
        "lng": 118.9221,
        "locationName": "Nanjing and Indian Ocean",
        "category": "exploration",
        "significance": 10,
        "summary": "Admiral Zheng He commanded the first of seven magnificent treasure fleet expeditions across the Indian Ocean to East Africa.",
        "deepDive": {
            "context": "The Ming Dynasty's Yongle Emperor sought to project imperial Chinese prestige, secure tribute, and dominate maritime trade across Asian waters.",
            "whatHappened": "Zheng He led armadas of hundreds of colossal 'treasure ships' accompanied by tens of thousands of sailors, visiting Calicut, Hormuz, and Malindi, returning with exotic flora, fauna, and envoys.",
            "legacy": "Demonstrated unrivaled early 15th-century Chinese shipbuilding and navigational supremacy long before European expansion."
        },
        "wikiTitle": "Zheng_He",
        "wikiUrl": "https://en.wikipedia.org/wiki/Zheng_He"
    },
    {
        "id": "evt-1440-gutenberg-press",
        "title": "Johannes Gutenberg Invents Movable-Type Printing Press",
        "year": 1440,
        "dateDisplay": "c. 1440 AD",
        "lat": 49.9929,
        "lng": 8.2473,
        "locationName": "Mainz, Holy Roman Empire",
        "category": "science",
        "significance": 10,
        "summary": "Johannes Gutenberg perfected the mechanical movable-type printing press in Mainz, revolutionizing human communication and spreading literacy.",
        "deepDive": {
            "context": "In medieval Europe, books were painstakingly copied by hand in monastery scriptoria, making them rare luxuries restricted to elites and clergy.",
            "whatHappened": "Gutenberg combined oil-based printing ink, adjustable metal letter molds, and a modified wine press to produce books at unprecedented speed, beginning with his famous 42-line Bible.",
            "legacy": "Sparked the Information Revolution, democratizing access to knowledge and fueling the Renaissance, Reformation, and Scientific Revolution."
        },
        "wikiTitle": "Johannes_Gutenberg",
        "wikiUrl": "https://en.wikipedia.org/wiki/Johannes_Gutenberg"
    },
    {
        "id": "evt-1453-constantinople",
        "title": "Fall of Constantinople",
        "year": 1453,
        "dateDisplay": "May 29, 1453 AD",
        "lat": 41.0082,
        "lng": 28.9784,
        "locationName": "Constantinople (Istanbul)",
        "category": "conflict",
        "significance": 10,
        "summary": "Ottoman forces under Sultan Mehmed II breached the ancient walls of Constantinople after a 53-day siege, ending the Byzantine Empire and reshaping Eurasian trade.",
        "deepDive": {
            "context": "The Byzantine Empire had shrunk to a mere shadow of its former self, surrounded by the expanding Ottoman Empire. Sultan Mehmed II was determined to capture the legendary city and make it his imperial capital.",
            "whatHappened": "Employing massive siege cannons designed by urban metallurgists and hauling warships overland into the Golden Horn, Ottoman forces overwhelmed the desperate defenders. Emperor Constantine XI died fighting heroically on the walls.",
            "legacy": "Ended the 1,123-year Byzantine Empire, cut off European overland trade routes to Asia, and spurred Portuguese and Spanish voyages of discovery."
        },
        "wikiTitle": "Fall_of_Constantinople",
        "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_Constantinople"
    },
    {
        "id": "evt-1492-columbus",
        "title": "Christopher Columbus Reaches the Americas",
        "year": 1492,
        "dateDisplay": "October 12, 1492 AD",
        "lat": 24.0833,
        "lng": -74.5167,
        "locationName": "San Salvador, Bahamas",
        "category": "exploration",
        "significance": 10,
        "summary": "Genovese explorer Christopher Columbus made landfall in the Bahamas under the Spanish flag, permanently connecting the Old and New Worlds.",
        "deepDive": {
            "context": "Desperate to find a direct western sea route to the lucrative spice markets of Asia, Columbus secured funding from Spanish monarchs Ferdinand and Isabella after years of lobbying.",
            "whatHappened": "After a harrowing voyage across the Atlantic aboard the Niña, Pinta, and Santa María, lookouts spotted land in the Bahamas. Columbus believed he had reached the East Indies.",
            "legacy": "Initiated the Columbian Exchange—a massive global transfer of plants, animals, cultures, and diseases that fundamentally transformed human history."
        },
        "wikiTitle": "Voyages_of_Christopher_Columbus",
        "wikiUrl": "https://en.wikipedia.org/wiki/Voyages_of_Christopher_Columbus"
    },
    {
        "id": "evt-1494-treaty-of-tordesillas",
        "title": "Treaty of Tordesillas",
        "year": 1494,
        "dateDisplay": "June 7, 1494 AD",
        "lat": 41.3833,
        "lng": -4.7000,
        "locationName": "Tordesillas, Spain",
        "category": "politics",
        "significance": 8,
        "summary": "Spain and Portugal signed the Treaty of Tordesillas, dividing the non-Christian world along a meridian 370 leagues west of the Cape Verde islands.",
        "deepDive": {
            "context": "Following Columbus's voyage, Spain and Portugal competed fiercely for maritime supremacy and colonial territories across the Atlantic.",
            "whatHappened": "Mediated by Pope Alexander VI, the two Iberian kingdoms drew an imaginary line of demarcation. Lands to the west went to Spain (giving them most of the Americas), while lands to the east went to Portugal (granting them Brazil and African/Asian sea routes).",
            "legacy": "Shaped the linguistic, cultural, and political map of South America, making Brazil Portuguese-speaking while the rest of Hispanic America adopted Spanish."
        },
        "wikiTitle": "Treaty_of_Tordesillas",
        "wikiUrl": "https://en.wikipedia.org/wiki/Treaty_of_Tordesillas"
    },
    {
        "id": "evt-1498-vasco-da-gama",
        "title": "Vasco da Gama Reaches India by Sea",
        "year": 1498,
        "dateDisplay": "May 20, 1498 AD",
        "lat": 11.2588,
        "lng": 75.7804,
        "locationName": "Calicut, India",
        "category": "exploration",
        "significance": 9,
        "summary": "Portuguese explorer Vasco da Gama arrived in Calicut, India, opening the first direct all-sea route from Europe to Asia.",
        "deepDive": {
            "context": "For decades, Portuguese mariners under Prince Henry the Navigator systematically charted the west coast of Africa, seeking a maritime route around the continent to bypass Ottoman trade monopolies.",
            "whatHappened": "Rounding the Cape of Good Hope, da Gama navigated the Indian Ocean with the aid of pilot Ahmad ibn Mājid, successfully anchoring off the coast of Kerala.",
            "legacy": "Broke Muslim-Venetian dominance over the spice trade and inaugurated Portuguese imperial hegemony across the Indian Ocean."
        },
        "wikiTitle": "Vasco_da_Gama",
        "wikiUrl": "https://en.wikipedia.org/wiki/Vasco_da_Gama"
    },
    {
        "id": "evt-1420-forbidden-city",
        "title": "Completion of the Forbidden City",
        "year": 1420,
        "dateDisplay": "1420 AD",
        "lat": 39.9163,
        "lng": 116.3972,
        "locationName": "Beijing, Ming Dynasty China",
        "category": "culture",
        "significance": 9,
        "summary": "The Yongle Emperor completed the magnificent Forbidden City in Beijing, establishing the imperial palace complex for Chinese emperors.",
        "deepDive": {
            "context": "Moving the Ming capital northward from Nanjing to Beijing, the Yongle Emperor sought to project imperial majesty and guard China's northern frontier against Mongol threats.",
            "whatHappened": "Over a million laborers constructed 980 surviving buildings featuring golden glazed tile roofs, marble courtyards, and thousands of ornate chambers.",
            "legacy": "Served as the political heart of Chinese imperial power for five centuries and remains one of the world's greatest architectural landmarks."
        },
        "wikiTitle": "Forbidden_City",
        "wikiUrl": "https://en.wikipedia.org/wiki/Forbidden_City"
    },

    # --- 1501 - 1600 AD (7 events) ---
    {
        "id": "evt-1517-protestant-reformation",
        "title": "Martin Luther Posts the Ninety-Five Theses",
        "year": 1517,
        "dateDisplay": "October 31, 1517 AD",
        "lat": 51.8657,
        "lng": 12.6424,
        "locationName": "Wittenberg, Germany",
        "category": "culture",
        "significance": 10,
        "summary": "German monk Martin Luther nailed his Ninety-Five Theses to the door of Wittenberg Castle church, sparking the Protestant Reformation.",
        "deepDive": {
            "context": "Outraged by the aggressive sale of indulgences by church friars to fund St. Peter's Basilica in Rome, Luther sought academic debate on theological corruption.",
            "whatHappened": "His academic propositions were rapidly translated, printed, and distributed across Europe thanks to Gutenberg's press. Luther refused to recant at the Diet of Worms, splitting Western Christianity forever.",
            "legacy": "Shattered religious unity across Europe, triggered bloody wars of religion, and gave rise to Protestantism, individualism, and modern public education."
        },
        "wikiTitle": "Martin_Luther",
        "wikiUrl": "https://en.wikipedia.org/wiki/Martin_Luther"
    },
    {
        "id": "evt-1519-magellan-circumnavigation",
        "title": "Magellan Expedition Begins First Circumnavigation",
        "year": 1519,
        "dateDisplay": "September 20, 1519 AD",
        "lat": 36.4674,
        "lng": -6.2088,
        "locationName": "Sanlúcar de Barrameda, Spain",
        "category": "exploration",
        "significance": 10,
        "summary": "Ferdinand Magellan set sail with five ships to find a western route to the Moluccas, leading to the first circumnavigation of the globe.",
        "deepDive": {
            "context": "Commissioned by Spanish King Charles V, Portuguese explorer Magellan sought a strait through the American continent to reach the Spice Islands.",
            "whatHappened": "After discovering the treacherous Strait of Magellan and crossing a vast, surprisingly calm ocean he named the 'Pacific', Magellan was killed in the Philippines. Survivor Juan Sebastián Elcano completed the voyage back to Spain with just one ship.",
            "legacy": "Proved definitively that the Earth is a spherical globe and connected all the world's oceans into a single global trade network."
        },
        "wikiTitle": "Ferdinand_Magellan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Ferdinand_Magellan"
    },
    {
        "id": "evt-1521-fall-of-tenochtitlan",
        "title": "Spanish Conquest of the Aztec Empire",
        "year": 1521,
        "dateDisplay": "August 13, 1521 AD",
        "lat": 19.4326,
        "lng": -99.1332,
        "locationName": "Tenochtitlan, Mexico",
        "category": "conflict",
        "significance": 10,
        "summary": "Hernán Cortés and indigenous allies captured Tenochtitlan after a grueling siege, destroying the Aztec Empire and establishing Spanish colonial rule.",
        "deepDive": {
            "context": "Arriving on the Mexican coast with a small band of conquistadors, Cortés forged alliances with Tlaxcalans and other city-states chafing under Aztec tribute demands.",
            "whatHappened": "Following the devastating impact of smallpox and a ferocious naval and land siege of the island capital, Aztec resistance crumbled under Cuauhtémoc's surrender.",
            "legacy": "Birth of modern mestizo Mexico and establishment of the Spanish Viceroyalty of New Spain, reshaping global silver and trade flows."
        },
        "wikiTitle": "Fall_of_Tenochtitlan",
        "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_Tenochtitlan"
    },
    {
        "id": "evt-1543-copernicus-revolution",
        "title": "Copernicus Publishes Heliocentric Theory",
        "year": 1543,
        "dateDisplay": "May 1543 AD",
        "lat": 54.3520,
        "lng": 18.6466,
        "locationName": "Frombork, Poland",
        "category": "science",
        "significance": 10,
        "summary": "Nicolaus Copernicus published 'De revolutionibus orbium coelestium', proposing that the Earth revolves around the Sun and initiating the Scientific Revolution.",
        "deepDive": {
            "context": "For over a millennium, European astronomy relied on the Ptolemaic geocentric model, which placed the stationary Earth at the center of the universe.",
            "whatHappened": "Polish astronomer Copernicus applied rigorous mathematical modeling to demonstrate that planetary orbits are far simpler if the Sun is placed at the center of the solar system.",
            "legacy": "Dethroned humanity from the physical center of the cosmos, inspiring Kepler, Galileo, and Newton to construct modern physics."
        },
        "wikiTitle": "Nicolaus_Copernicus",
        "wikiUrl": "https://en.wikipedia.org/wiki/Nicolaus_Copernicus"
    },
    {
        "id": "evt-1588-spanish-armada",
        "title": "Defeat of the Spanish Armada",
        "year": 1588,
        "dateDisplay": "August 8, 1588 AD",
        "lat": 51.0543,
        "lng": 1.3431,
        "locationName": "English Channel",
        "category": "conflict",
        "significance": 9,
        "summary": "The English navy decisively defeated Philip II's Spanish Armada, preserving English independence and Protestantism.",
        "deepDive": {
            "context": "Tensions between Catholic Spain and Protestant England boiled over due to English privateering against Spanish treasure fleets and support for Dutch rebels.",
            "whatHappened": "King Philip II sent an invincible fleet of 130 ships to escort an invasion army across the Channel. English fire ships, superior maneuverability, and fierce Atlantic gales battered the Armada, forcing a disastrous retreat around Scotland.",
            "legacy": "Marked the rise of English naval supremacy and the decline of Spanish hegemony on the seas."
        },
        "wikiTitle": "Spanish_Armada",
        "wikiUrl": "https://en.wikipedia.org/wiki/Spanish_Armada"
    },
    {
        "id": "evt-1503-mona-lisa",
        "title": "Leonardo da Vinci Paints the Mona Lisa",
        "year": 1503,
        "dateDisplay": "c. 1503 AD",
        "lat": 43.7696,
        "lng": 11.2558,
        "locationName": "Florence, Italy",
        "category": "culture",
        "significance": 9,
        "summary": "Leonardo da Vinci began painting the Mona Lisa in Florence, creating the world's most famous masterpiece of High Renaissance art.",
        "deepDive": {
            "context": "The Italian High Renaissance flourished under the patronage of merchant princes and popes in Florence, Rome, and Venice, celebrating humanism and empirical observation.",
            "whatHappened": "Leonardo utilized sfumato (smoky blending), subtle psychological portraiture, and atmospheric perspective to capture Lisa Gherardini's enigmatic expression.",
            "legacy": "Became an eternal cultural icon of artistic genius, inspiring countless movements in modern art and popular culture."
        },
        "wikiTitle": "Mona_Lisa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Mona_Lisa"
    },
    {
        "id": "evt-1592-turtle-ships",
        "title": "Admiral Yi Sun-sin Deploys Turtle Ships",
        "year": 1592,
        "dateDisplay": "1592 AD",
        "lat": 34.7650,
        "lng": 127.6631,
        "locationName": "Korean Coast (Imjin War)",
        "category": "conflict",
        "significance": 9,
        "summary": "Korean Admiral Yi Sun-sin successfully deployed armored 'turtle ships' (Geobukseon) to devastate Japanese invasion fleets during the Imjin War.",
        "deepDive": {
            "context": "Toyotomi Hideyoshi launched massive invasions of Korea with the ultimate goal of conquering Ming China, overwhelming Korean land defenses.",
            "whatHappened": "Naval genius Yi Sun-sin utilized iron-plated, dragon-headed turtle ships equipped with cannon fire to achieve legendary victories like the Battle of Hansan Island without losing a single ship.",
            "legacy": "Cut off Japanese supply lines by sea, saving Korea from conquest and cementing Admiral Yi's status as one of history's greatest naval commanders."
        },
        "wikiTitle": "Turtle_ship",
        "wikiUrl": "https://en.wikipedia.org/wiki/Turtle_ship"
    },

    # --- 1601 - 1700 AD (7 events) ---
    {
        "id": "evt-1600-east-india-company",
        "title": "Founding of the British East India Company",
        "year": 1600,
        "dateDisplay": "December 31, 1600 AD",
        "lat": 51.5074,
        "lng": -0.1278,
        "locationName": "London, England",
        "category": "politics",
        "significance": 9,
        "summary": "Queen Elizabeth I granted a royal charter to the English East India Company, launching corporate globalization and British imperial expansion in Asia.",
        "deepDive": {
            "context": "Portuguese and Dutch merchants held lucrative monopolies over the Asian spice trade, prompting English merchants to petition the Crown for their own joint-stock enterprise.",
            "whatHappened": "Granted a monopoly on trade east of the Cape of Good Hope, the company evolved from a commercial trading syndicate into a territorial colonial power governing millions across India.",
            "legacy": "Pioneered the modern joint-stock corporation model and laid the institutional bedrock for the British Empire in Asia."
        },
        "wikiTitle": "East_India_Company",
        "wikiUrl": "https://en.wikipedia.org/wiki/East_India_Company"
    },
    {
        "id": "evt-1632-taj-mahal",
        "title": "Construction of the Taj Mahal Begins",
        "year": 1632,
        "dateDisplay": "1632 AD",
        "lat": 27.1751,
        "lng": 78.0421,
        "locationName": "Agra, Mughal Empire",
        "category": "culture",
        "significance": 10,
        "summary": "Mughal Emperor Shah Jahan began construction of the Taj Mahal in Agra as a breathtaking white marble mausoleum for his beloved wife Mumtaz Mahal.",
        "deepDive": {
            "context": "At the height of its wealth and cultural splendor, the Mughal Empire patronized Indo-Islamic architecture, blending Persian, Islamic, and Indian artistic traditions.",
            "whatHappened": "Tens of thousands of artisans and master architects labored for over two decades to construct the symmetrical white marble monument adorned with precious stone inlay work.",
            "legacy": "Recognized globally as one of the Seven Wonders of the World and the ultimate architectural masterpiece of love and devotion."
        },
        "wikiTitle": "Taj_Mahal",
        "wikiUrl": "https://en.wikipedia.org/wiki/Taj_Mahal"
    },
    {
        "id": "evt-1648-peace-of-westphalia",
        "title": "Peace of Westphalia",
        "year": 1648,
        "dateDisplay": "October 24, 1648 AD",
        "lat": 51.9607,
        "lng": 7.6261,
        "locationName": "Münster and Osnabrück, Germany",
        "category": "politics",
        "significance": 10,
        "summary": "The Peace of Westphalia ended the devastating Thirty Years' War and established the foundational principle of national sovereignty in international law.",
        "deepDive": {
            "context": "The Thirty Years' War devastated Central Europe with religious violence, famine, and mercenary atrocities, destroying up to a third of the German population.",
            "whatHappened": "Delegates negotiated comprehensive peace treaties that recognized state sovereignty, religious self-determination (cuius regio, eius religio), and the diplomatic balance of power.",
            "legacy": "Created the modern nation-state system and international law framework that governs global geopolitics today."
        },
        "wikiTitle": "Peace_of_Westphalia",
        "wikiUrl": "https://en.wikipedia.org/wiki/Peace_of_Westphalia"
    },
    {
        "id": "evt-1687-newton-principia",
        "title": "Isaac Newton Publishes Principia Mathematica",
        "year": 1687,
        "dateDisplay": "July 5, 1687 AD",
        "lat": 52.2053,
        "lng": 0.1218,
        "locationName": "Cambridge, England",
        "category": "science",
        "significance": 10,
        "summary": "Sir Isaac Newton published 'Philosophiæ Naturalis Principia Mathematica', formulating the laws of motion and universal gravitation.",
        "deepDive": {
            "context": "Building on the astronomical discoveries of Copernicus, Kepler, and Galileo, 17th-century natural philosophers sought a unified mathematical framework for terrestrial and celestial mechanics.",
            "whatHappened": "Encouraged by Edmond Halley, Newton wrote the Principia, establishing his three laws of motion and the law of universal gravitation, explaining everything from falling apples to planetary orbits.",
            "legacy": "Represented the crowning achievement of the Scientific Revolution, providing the foundational mechanical model of the universe until Einstein's relativity."
        },
        "wikiTitle": "Philosophi%C3%A6_Naturalis_Principia_Mathematica",
        "wikiUrl": "https://en.wikipedia.org/wiki/Philosophi%C3%A6_Naturalis_Principia_Mathematica"
    },
    {
        "id": "evt-1603-edo-period",
        "title": "Establishment of the Tokugawa Shogunate",
        "year": 1603,
        "dateDisplay": "March 24, 1603 AD",
        "lat": 35.6762,
        "lng": 139.6503,
        "locationName": "Edo (Tokyo), Japan",
        "category": "politics",
        "significance": 9,
        "summary": "Tokugawa Ieyasu was appointed Shogun, establishing the Edo period of peace, isolation, and vibrant urban culture in Japan.",
        "deepDive": {
            "context": "Following centuries of bloody civil wars during the Sengoku period, Tokugawa Ieyasu triumphed at the Battle of Sekigahara in 1600 to unify the realm.",
            "whatHappened": "Ieyasu established his military shogunate in Edo (Tokyo), instituting strict laws to control samurai daimyos and eventually closing Japan to foreign influence (sakoku).",
            "legacy": "Brought over 250 years of uninterrupted internal peace, allowing kabuki theater, haiku poetry, and ukiyo-e woodblock art to flourish."
        },
        "wikiTitle": "Edo_period",
        "wikiUrl": "https://en.wikipedia.org/wiki/Edo_period"
    },
    {
        "id": "evt-1680-pueblo-revolt",
        "title": "The Pueblo Revolt",
        "year": 1680,
        "dateDisplay": "August 10, 1680 AD",
        "lat": 35.6870,
        "lng": -105.9378,
        "locationName": "Santa Fe, New Mexico",
        "category": "conflict",
        "significance": 8,
        "summary": "Pueblo Indian leader Popé successfully organized a coordinated uprising that drove Spanish colonizers out of New Mexico for over a decade.",
        "deepDive": {
            "context": "Spanish colonial authorities brutally suppressed indigenous religious practices, forcing forced labor and Christian conversion upon Pueblo communities.",
            "whatHappened": "Orchestrated by leader Popé using knotted cords to coordinate timing, Pueblo warriors attacked Spanish missions across the Rio Grande valley, besieging Santa Fe and forcing Spanish survivors to retreat south.",
            "legacy": "Remains the most successful indigenous rebellion against European colonization in North American history, securing permanent cultural autonomy for Pueblo peoples."
        },
        "wikiTitle": "Pueblo_Revolt",
        "wikiUrl": "https://en.wikipedia.org/wiki/Pueblo_Revolt"
    },
    {
        "id": "evt-1666-great-fire-of-london",
        "title": "The Great Fire of London",
        "year": 1666,
        "dateDisplay": "September 2–6, 1666 AD",
        "lat": 51.5155,
        "lng": -0.0922,
        "locationName": "London, England",
        "category": "disaster",
        "significance": 8,
        "summary": "A massive fire swept through the medieval timber heart of London, destroying 13,000 homes and St. Paul's Cathedral but clearing the way for modern urban rebuilding.",
        "deepDive": {
            "context": "London's medieval streets were narrow, tightly packed with wooden timber houses, and dry from a prolonged summer drought.",
            "whatHappened": "Starting in a baker's shop on Pudding Lane, the inferno raged for four days before fierce winds died down and firefighters created effective firebreaks with gunpowder.",
            "legacy": "Prompted Sir Christopher Wren to design a magnificent new St. Paul's Cathedral and revolutionized modern fire insurance and urban architecture."
        },
        "wikiTitle": "Great_Fire_of_London",
        "wikiUrl": "https://en.wikipedia.org/wiki/Great_Fire_of_London"
    },

    # --- 1701 - 1750 AD (7 events) ---
    {
        "id": "evt-1707-act-of-union",
        "title": "Acts of Union Create Great Britain",
        "year": 1707,
        "dateDisplay": "May 1, 1707 AD",
        "lat": 55.9533,
        "lng": -3.1883,
        "locationName": "Edinburgh and London",
        "category": "politics",
        "significance": 9,
        "summary": "The Kingdoms of England and Scotland were politically united by the Acts of Union into a single sovereign state named Great Britain.",
        "deepDive": {
            "context": "Financial ruin from the disastrous Darien scheme and dynastic succession questions prompted Scottish and English parliaments to negotiate a union.",
            "whatHappened": "Parliaments in Westminster and Edinburgh dissolved themselves and merged into a single Parliament of Great Britain, sharing free trade and Protestant succession.",
            "legacy": "Created a unified British economic and military powerhouse that would forge the largest empire in world history during the 18th and 19th centuries."
        },
        "wikiTitle": "Acts_of_Union_1707",
        "wikiUrl": "https://en.wikipedia.org/wiki/Acts_of_Union_1707"
    },
    {
        "id": "evt-1735-linnaeus-systema-naturae",
        "title": "Carl Linnaeus Publishes Systema Naturae",
        "year": 1735,
        "dateDisplay": "1735 AD",
        "lat": 59.8585,
        "lng": 17.6389,
        "locationName": "Uppsala, Sweden",
        "category": "science",
        "significance": 9,
        "summary": "Swedish botanist Carl Linnaeus published 'Systema Naturae', pioneering binomial nomenclature and modern biological taxonomy.",
        "deepDive": {
            "context": "By the 18th century, naturalists struggled with chaotic, lengthy Latin descriptions for every newly discovered plant and animal species.",
            "whatHappened": "Linnaeus introduced a elegant two-part naming convention (genus and species) in Latin, systematically classifying plants, animals, and minerals into a hierarchical framework.",
            "legacy": "Established the universal naming standard used in all modern biological sciences, ecology, and evolutionary study."
        },
        "wikiTitle": "Systema_Naturae",
        "wikiUrl": "https://en.wikipedia.org/wiki/Systema_Naturae"
    },
    {
        "id": "evt-1750-industrial-revolution-dawn",
        "title": "Dawn of the Industrial Revolution",
        "year": 1750,
        "dateDisplay": "c. 1750 AD",
        "lat": 52.5727,
        "lng": -2.0731,
        "locationName": "Coalbrookdale, England",
        "category": "science",
        "significance": 10,
        "summary": "Innovations in coke smelting and steam power in Britain marked the nascent beginning of the Industrial Revolution.",
        "deepDive": {
            "context": "Britain possessed abundant coal and iron ore reserves, stable patent laws, and overseas colonial markets hungry for manufactured goods.",
            "whatHappened": "Abraham Darby's coke-smelted iron and early steam engines began replacing muscle and water power, shifting production from cottage industries to mechanized factories.",
            "legacy": "Fundamentally transformed human society, urbanization, global energy consumption, and economic output, launching the modern industrial age."
        },
        "wikiTitle": "Industrial_Revolution",
        "wikiUrl": "https://en.wikipedia.org/wiki/Industrial_Revolution"
    },
    {
        "id": "evt-1720-south-sea-bubble",
        "title": "The South Sea Bubble Burst",
        "year": 1720,
        "dateDisplay": "September 1720 AD",
        "lat": 51.5128,
        "lng": -0.0918,
        "locationName": "London, England",
        "category": "disaster",
        "significance": 8,
        "summary": "Stock shares of the South Sea Company collapsed in a massive financial crash, ruining thousands of investors and prompting strict financial regulations.",
        "deepDive": {
            "context": "Frenzied speculation gripped London as joint-stock companies promised astronomical returns on colonial trade monopolies, driving share prices to absurd heights.",
            "whatHappened": "When insider selling triggered panic, the bubble burst overnight. Shares plummeted from over £1,000 to baseline, bankrupting investors including physicist Isaac Newton.",
            "legacy": "Led to the passage of the Bubble Act and permanently altered British financial caution and corporate law."
        },
        "wikiTitle": "South_Sea_Company",
        "wikiUrl": "https://en.wikipedia.org/wiki/South_Sea_Company"
    },
    {
        "id": "evt-1740-frederick-the-great",
        "title": "Accession of Frederick the Great",
        "year": 1740,
        "dateDisplay": "May 31, 1740 AD",
        "lat": 52.4000,
        "lng": 13.0500,
        "locationName": "Potsdam, Prussia",
        "category": "politics",
        "significance": 9,
        "summary": "Frederick II ('the Great') ascended the Prussian throne, transforming Prussia into a formidable European military power and enlightened despotate.",
        "deepDive": {
            "context": "Prussia was a militarized northern European state with a disciplined army but limited territorial clout compared to France, Austria, and Russia.",
            "whatHappened": "Frederick immediately launched the War of the Austrian Succession, seizing Silesia. He combined military brilliance with enlightened reforms, religious tolerance, and patronage of Voltaire.",
            "legacy": "Established Prussia as a great European power and redefined enlightened absolutism across 18th-century Europe."
        },
        "wikiTitle": "Frederick_the_Great",
        "wikiUrl": "https://en.wikipedia.org/wiki/Frederick_the_Great"
    },
    {
        "id": "evt-1730-first-great-awakening",
        "title": "The First Great Awakening",
        "year": 1730,
        "dateDisplay": "c. 1730s AD",
        "lat": 41.3083,
        "lng": -72.9279,
        "locationName": "New England, British America",
        "category": "culture",
        "significance": 8,
        "summary": "A wave of emotional evangelical revivals swept across British North America, revitalizing religious fervor and challenging traditional church authority.",
        "deepDive": {
            "context": "Rationalist Enlightenment philosophy and formalistic church rituals left many American colonists feeling spiritually detached.",
            "whatHappened": "Preachers like Jonathan Edwards and George Whitefield delivered impassioned, dramatic sermons emphasizing personal salvation, emotional conversion, and spiritual equality.",
            "legacy": "Democratized religion, fostered inter-colonial unity, and laid cultural groundwork for independent thought leading to the American Revolution."
        },
        "wikiTitle": "First_Great_Awakening",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Great_Awakening"
    },
    {
        "id": "evt-1742-handels-messiah",
        "title": "Premiere of Handel's Messiah",
        "year": 1742,
        "dateDisplay": "April 13, 1742 AD",
        "lat": 53.3498,
        "lng": -6.2603,
        "locationName": "Dublin, Ireland",
        "category": "culture",
        "significance": 8,
        "summary": "George Frideric Handel's enduring oratorio 'Messiah' premiered in Dublin, becoming one of the most beloved choral works in Western music history.",
        "deepDive": {
            "context": "German-born composer Handel sought fresh artistic inspiration after facing financial troubles and changing Italian opera tastes in London.",
            "whatHappened": "Collaborating with librettist Charles Jennens, Handel composed the sacred oratorio in just 24 days. Its Dublin premiere raised funds to free debtors from prison.",
            "legacy": "Became an immortal masterpiece of classical music, famous worldwide for its stirring 'Hallelujah' chorus."
        },
        "wikiTitle": "Messiah_(Handel)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Messiah_(Handel)"
    }
]

# Validation
allowed_categories = {"conflict", "politics", "science", "culture", "exploration", "disaster"}
centuries = [
    (801, 900), (901, 1000), (1001, 1100), (1101, 1200), (1201, 1300),
    (1301, 1400), (1401, 1500), (1501, 1600), (1601, 1700), (1701, 1750)
]

print(f"Total events: {len(events)}")
assert len(events) >= 60, f"Expected at least 60 events, got {len(events)}"

century_counts = {c: 0 for c in centuries}
category_counts = {cat: 0 for cat in allowed_categories}

for evt in events:
    assert 801 <= evt["year"] <= 1750, f"Year {evt['year']} out of range 801..1750"
    assert -85 <= evt["lat"] <= 85, f"Lat {evt['lat']} out of range"
    assert -180 <= evt["lng"] <= 180, f"Lng {evt['lng']} out of range"
    assert evt["category"] in allowed_categories, f"Invalid category {evt['category']}"
    
    # Check deepDive fields
    dd = evt["deepDive"]
    for field in ["context", "whatHappened", "legacy"]:
        assert field in dd and isinstance(dd[field], str) and len(dd[field].strip()
        ) > 10, f"Missing or invalid {field} in event {evt['id']}"

    # Category count
    category_counts[evt["category"]] += 1

    # Century count
    for start, end in centuries:
        if start <= evt["year"] <= end:
            century_counts[(start, end)] += 1
            break

print("\nCategory counts:")
for cat, count in category_counts.items():
    print(f"  - {cat}: {count}")

print("\nCentury counts:")
for c, count in century_counts.items():
    print(f"  - {c[0]}..{c[1]}: {count}")
    assert count >= 5, f"Century {c} has only {count} events (must be >= 5)"

output_path = "/home/antigravity/chronocodex/public/data/enriched_medieval.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(events, f, indent=2, ensure_ascii=False)

print(f"\nSuccessfully wrote {len(events)} events to {output_path}")
