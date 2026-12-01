import json
import os

events = [
    # --- Era 1751–1800 ---
    {
        "id": "evt-1755-lisbon-earthquake",
        "title": "Great Lisbon Earthquake",
        "year": 1755,
        "dateDisplay": "Nov 1, 1755 AD",
        "lat": 38.7223,
        "lng": -9.1393,
        "locationName": "Lisbon, Portugal",
        "category": "disaster",
        "significance": 9,
        "summary": "A colossal earthquake, tsunami, and firestorm devastated Lisbon, shaking the European Enlightenment and inspiring deep philosophical debates on the problem of evil.",
        "deepDive": {
            "context": "Lisbon was one of Europe's wealthiest and most devoutly Catholic capitals, serving as the glittering center of the Portuguese colonial empire. On All Saints' Day, while churches were packed with worshippers candles in hand, tectonic forces unleashed unprecedented devastation.",
            "whatHappened": "Three massive tremors struck in rapid succession, collapsing major architectural marvels and burying thousands in rubble. A towering tsunami surged up the Tagus River estuary minutes later, followed by raging fires that consumed the city for nearly a week.",
            "legacy": "The catastrophe profoundly shocked European intellectuals, prompting Voltaire to write 'Candide' and challenging traditional theological views on divine providence. It also birthed modern seismology as Prime Minister Marquês de Pombal systematically surveyed the disaster's effects."
        },
        "wikiTitle": "1755_Lisbon_earthquake",
        "wikiUrl": "https://en.wikipedia.org/wiki/1755_Lisbon_earthquake"
    },
    {
        "id": "evt-1763-treaty-of-paris",
        "title": "Treaty of Paris (End of Seven Years' War)",
        "year": 1763,
        "dateDisplay": "Feb 10, 1763 AD",
        "lat": 48.8566,
        "lng": 2.3522,
        "locationName": "Paris, France",
        "category": "politics",
        "significance": 9,
        "summary": "The Treaty of Paris ended the global Seven Years' War, cementing British imperial dominance in North America and India while humbling France.",
        "deepDive": {
            "context": "Fought across multiple continents and oceans, the Seven Years' War was the first true global conflict between major European empires. Britain's massive financial and naval investments eventually turned the tide against France and Spain.",
            "whatHappened": "Signed in Paris, the treaty stripped France of its North American possessions east of the Mississippi and Canada while transferring Florida to Britain, leaving Great Britain as the undisputed preeminent global colonial power.",
            "legacy": "While victorious, Britain's massive war debt led directly to colonial taxation policies that sparked the American Revolution just a decade later."
        },
        "wikiTitle": "Treaty_of_Paris_(1763)",
        "wikiUrl": "https://en.wikipedia.org/wiki/Treaty_of_Paris_(1763)"
    },
    {
        "id": "evt-1769-watt-steam-engine",
        "title": "Watt's Separate Condenser Patent",
        "year": 1769,
        "dateDisplay": "Jan 5, 1769 AD",
        "lat": 55.8642,
        "lng": -4.2518,
        "locationName": "Glasgow, Scotland",
        "category": "science",
        "significance": 10,
        "summary": "James Watt patented his separate condenser design for the steam engine, eliminating massive energy waste and sparking the Industrial Revolution.",
        "deepDive": {
            "context": "Mid-18th-century British industry relied on early Newcomen steam engines to pump water out of coal mines, but these engines were notoriously inefficient and consumed enormous amounts of coal. While repairing a Newcomen model at the University of Glasgow, Scottish instrument maker James Watt had a revolutionary epiphany.",
            "whatHappened": "Watt realized that keeping the main cylinder hot while adding a separate cooling condenser would prevent immense thermal losses. Backed by industrialist Matthew Boulton, he successfully patented and manufactured engines that converted thermal energy into reliable rotary motion.",
            "legacy": "This invention unchained manufacturing, textile production, and transportation from animal and water power, inaugurating the fossil-fuel-driven Industrial Age that permanently transformed human society and global ecology."
        },
        "wikiTitle": "James_Watt",
        "wikiUrl": "https://en.wikipedia.org/wiki/James_Watt"
    },
    {
        "id": "evt-1776-us-declaration",
        "title": "United States Declaration of Independence",
        "year": 1776,
        "dateDisplay": "Jul 4, 1776 AD",
        "lat": 39.9526,
        "lng": -75.1652,
        "locationName": "Philadelphia, Pennsylvania",
        "category": "politics",
        "significance": 10,
        "summary": "The Continental Congress formally adopted the Declaration of Independence, asserting natural human rights and defying British imperial rule.",
        "deepDive": {
            "context": "Years of escalating taxation without representation, military skirmishes, and blocked petitions pushed thirteen British North American colonies past the point of reconciliation. Influenced by Enlightenment thinkers like John Locke, colonial leaders concluded that tyranny justified revolution.",
            "whatHappened": "Drafted primarily by Thomas Jefferson and edited by Congress, the document articulated universal principles of liberty, equality, and government by consent of the governed. Delegates bravely affixed their signatures, committing their lives and fortunes to a perilous republican experiment.",
            "legacy": "The Declaration birthed a new sovereign republic destined to become a global superpower and inspired generations of democratic and anti-colonial liberation movements worldwide."
        },
        "wikiTitle": "United_States_Declaration_of_Independence",
        "wikiUrl": "https://en.wikipedia.org/wiki/United_States_Declaration_of_Independence"
    },
    {
        "id": "evt-1779-cook-death",
        "title": "Death of Captain James Cook",
        "year": 1779,
        "dateDisplay": "Feb 14, 1779 AD",
        "lat": 19.4647,
        "lng": -155.9357,
        "locationName": "Kealakekua Bay, Hawaii",
        "category": "exploration",
        "significance": 8,
        "summary": "British navigator Captain James Cook was killed in a skirmish in Hawaii during his third Pacific voyage, ending an era of groundbreaking cartographic exploration.",
        "deepDive": {
            "context": "Captain Cook had mapped vast expanses of the Pacific Ocean, Australia's eastern coast, and New Zealand with unprecedented accuracy during his previous expeditions. On his final voyage searching for the Northwest Passage, his ships arrived at Kealakekua Bay during the sacred Makahiki festival.",
            "whatHappened": "After departing, damage to a mast forced HMS Resolution to return, creating severe cultural and resource tensions with the Native Hawaiians. During a dispute over a stolen cutter, a violent confrontation erupted on the shore, resulting in Cook's death.",
            "legacy": "Cook's voyages permanently filled in the world map for Europeans, opened the Pacific to commercial whaling and colonization, and initiated complex cross-cultural encounters across Oceania."
        },
        "wikiTitle": "James_Cook",
        "wikiUrl": "https://en.wikipedia.org/wiki/James_Cook"
    },
    {
        "id": "evt-1789-french-revolution",
        "title": "Storming of the Bastille",
        "year": 1789,
        "dateDisplay": "Jul 14, 1789 AD",
        "lat": 48.8530,
        "lng": 2.3692,
        "locationName": "Paris, France",
        "category": "conflict",
        "significance": 10,
        "summary": "Parisian revolutionaries stormed the Bastille fortress, shattering absolute monarchy in France and sparking the French Revolution.",
        "deepDive": {
            "context": "France was teetering on bankruptcy, crushed by famine, feudal inequality, and an out-of-touch royal court at Versailles. When King Louis XVI massed troops around Paris, popular panic and outrage boiled over into open insurrection.",
            "whatHappened": "An armed crowd marched on the medieval Bastille fortress—a hated symbol of royal tyranny and a repository of gunpowder. After a fierce battle, the guards surrendered, the fortress was dismantled brick by brick, and the governor's head was paraded through the streets.",
            "legacy": "July 14 became the ultimate symbol of the overthrow of the ancien régime, establishing human rights principles that reshaped European political structures for centuries."
        },
        "wikiTitle": "Storming_of_the_Bastille",
        "wikiUrl": "https://en.wikipedia.org/wiki/Storming_of_the_Bastille"
    },
    {
        "id": "evt-1791-haitian-revolution",
        "title": "Haitian Revolution Begins (Bois Caiman)",
        "year": 1791,
        "dateDisplay": "Aug 22, 1791 AD",
        "lat": 19.6806,
        "lng": -72.2035,
        "locationName": "Saint-Domingue (Haiti)",
        "category": "conflict",
        "significance": 10,
        "summary": "Enslaved Africans in Saint-Domingue launched a massive uprising that ultimately birthed the world's first free Black republic.",
        "deepDive": {
            "context": "Saint-Domingue was France's most profitable colony, fueled by the brutal enslavement of hundreds of thousands of African laborers working under horrific plantation conditions. Inspired by the rhetoric of the French Revolution, enslaved leaders organized clandestine resistance networks.",
            "whatHappened": "Following a historic Vodou ceremony at Bois Caiman led by Dutty Boukman, coordinated uprisings erupted across the northern plains. Plantations were burned, and enslaved people successfully fought off French, British, and Spanish imperial forces under brilliant generals like Toussaint Louverture.",
            "legacy": "The revolution shattered the myth of white supremacy and chattel slavery in the Americas, leading directly to the establishment of Haiti in 1804."
        },
        "wikiTitle": "Haitian_Revolution",
        "wikiUrl": "https://en.wikipedia.org/wiki/Haitian_Revolution"
    },
    {
        "id": "evt-1796-jenner-vaccine",
        "title": "Edward Jenner's Smallpox Vaccine",
        "year": 1796,
        "dateDisplay": "May 14, 1796 AD",
        "lat": 51.7454,
        "lng": -2.3555,
        "locationName": "Gloucestershire, England",
        "category": "science",
        "significance": 10,
        "summary": "English physician Edward Jenner successfully tested the world's first smallpox vaccine using cowpox pus, founding modern immunology.",
        "deepDive": {
            "context": "Smallpox was one of history's deadliest scourges, killing millions and disfiguring survivors across the globe with zero effective medical cures. Country folklore held that milkmaids who contracted mild cowpox were immune to smallpox.",
            "whatHappened": "Jenner inoculated local boy James Phipps with matter extracted from a cowpox sore on dairymaid Sarah Nelmes, then later exposed him to smallpox. Phipps remained completely healthy, proving that safe inoculation could prevent lethal viral infections.",
            "legacy": "Jenner's discovery saved hundreds of millions of lives over the centuries and ultimately led to the complete eradication of smallpox by 1980."
        },
        "wikiTitle": "Edward_Jenner",
        "wikiUrl": "https://en.wikipedia.org/wiki/Edward_Jenner"
    },
    {
        "id": "evt-1798-voltaic-pile-precursor",
        "title": "Discovery of the Rosetta Stone",
        "year": 1799,
        "dateDisplay": "Jul 15, 1799 AD",
        "lat": 31.4,
        "lng": 29.6,
        "locationName": "Rashid (Rosetta), Egypt",
        "category": "culture",
        "significance": 9,
        "summary": "French soldiers uncovered the Rosetta Stone during Napoleon's Egyptian campaign, providing the key to deciphering ancient Egyptian hieroglyphs.",
        "deepDive": {
            "context": "During Napoleon's military expedition to Egypt, French engineering troops stumbled upon a slab of granodiorite inscribed with three versions of a decree issued in Memphis in 196 BC.",
            "whatHappened": "Because the text appeared in Ancient Greek, Demotic script, and Hieroglyphic script, scholars realized it offered a direct translation bridge. Jean-François Champollion successfully deciphered the hieroglyphs in 1822.",
            "legacy": "Unlocking the Rosetta Stone resurrected the lost voice and history of ancient Egyptian civilization, giving birth to modern Egyptology."
        },
        "wikiTitle": "Rosetta_Stone",
        "wikiUrl": "https://en.wikipedia.org/wiki/Rosetta_Stone"
    },

    # --- Era 1801–1850 ---
    {
        "id": "evt-1803-louisiana-purchase",
        "title": "Louisiana Purchase",
        "year": 1803,
        "dateDisplay": "Apr 30, 1803 AD",
        "lat": 38.6270,
        "lng": -90.1994,
        "locationName": "St. Louis, Missouri, USA",
        "category": "politics",
        "significance": 9,
        "summary": "The United States purchased 828,000 square miles of territory from France for $15 million, instantly doubling the nation's landmass.",
        "deepDive": {
            "context": "Needing funds for his European military campaigns and having lost control of Haiti, Napoleon Bonaparte decided to abandon his ambitions for a North American empire.",
            "whatHappened": "US envoys negotiating for New Orleans unexpectedly secured the entire French colonial territory stretching from the Mississippi River to the Rocky Mountains for a bargain price.",
            "legacy": "The purchase accelerated American westward expansion, fueled debates over slavery's expansion, and displaced countless Native American nations."
        },
        "wikiTitle": "Louisiana_Purchase",
        "wikiUrl": "https://en.wikipedia.org/wiki/Louisiana_Purchase"
    },
    {
        "id": "evt-1804-napoleon-emperor",
        "title": "Napoleon Crowned Emperor of France",
        "year": 1804,
        "dateDisplay": "Dec 2, 1804 AD",
        "lat": 48.8566,
        "lng": 2.3522,
        "locationName": "Paris, France",
        "category": "politics",
        "significance": 9,
        "summary": "Napoleon Bonaparte crowned himself Emperor of the French at Notre-Dame, consolidating revolutionary military gains into an aggressive new European empire.",
        "deepDive": {
            "context": "Rising through military genius during the revolutionary wars, Napoleon stabilized France's chaotic government and instituted the landmark Napoleonic Code. Seeking absolute dynastic security, he orchestrated a transition from republic to empire.",
            "whatHappened": "In a lavish ceremony attended by Pope Pius VII at Notre-Dame Cathedral, Napoleon famously took the crown from the Pope's hands and placed it on his own head, symbolizing that his power derived from his own conquests and the French people.",
            "legacy": "Napoleon's empire swept across Europe, spreading civil legal codes and dismantling feudalism while igniting fierce nationalist resistance that redrew the continent's map."
        },
        "wikiTitle": "Napoleon",
        "wikiUrl": "https://en.wikipedia.org/wiki/Napoleon"
    },
    {
        "id": "evt-1815-battle-waterloo",
        "title": "Battle of Waterloo",
        "year": 1815,
        "dateDisplay": "Jun 18, 1815 AD",
        "lat": 50.6806,
        "lng": 4.4128,
        "locationName": "Waterloo, Belgium",
        "category": "conflict",
        "significance": 10,
        "summary": "British and Prussian forces under Wellington and Blücher decisively defeated Napoleon at Waterloo, ending the Napoleonic Wars and reshaping Europe.",
        "deepDive": {
            "context": "After escaping his exile on Elba, Napoleon returned to power for the turbulent 'Hundred Days', mobilizing a desperate final army to split coalition forces in Belgium. The allied British, Dutch, and German troops prepared to make their stand near the village of Waterloo.",
            "whatHappened": "In torrential rain and ferocious mud, Wellington's infantry withstood punishing artillery and cavalry charges. The arrival of Gebhard Leberecht von Blücher's Prussian army on Napoleon's right flank broke the French lines, turning a desperate struggle into a rout.",
            "legacy": "Waterloo ended over two decades of revolutionary and Napoleonic conflict, ushering in the Pax Britannica and the conservative Congress of Europe order."
        },
        "wikiTitle": "Battle_of_Waterloo",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Waterloo"
    },
    {
        "id": "evt-1821-latin-america-independence",
        "title": "Mexican War of Independence Concludes",
        "year": 1821,
        "dateDisplay": "Sep 27, 1821 AD",
        "lat": 19.4326,
        "lng": -99.1332,
        "locationName": "Mexico City, Mexico",
        "category": "politics",
        "significance": 9,
        "summary": "The Army of the Three Guarantees entered Mexico City, successfully securing independence from the Spanish Empire after an eleven-year struggle.",
        "deepDive": {
            "context": "Sparked by Miguel Hidalgo's 'Grito de Dolores' in 1810, Mexico's independence movement united diverse social classes against centuries of Spanish colonial exploitation and caste discrimination. After years of brutal guerrilla warfare, political shifts in Spain created an opening for victory.",
            "whatHappened": "Royalist military commander Agustín de Iturbide allied with insurgent leader Vicente Guerrero under the Plan of Iguala. Together, they marched triumphantly into Mexico City, peacefully ending Spanish colonial rule across New Spain.",
            "legacy": "This victory completed a sweeping wave of Latin American independence movements led by figures like Simón Bolívar and José de San Martín, freeing South and Central America from Iberian dominion."
        },
        "wikiTitle": "Mexican_War_of_Independence",
        "wikiUrl": "https://en.wikipedia.org/wiki/Mexican_War_of_Independence"
    },
    {
        "id": "evt-1825-stockton-darlington-railway",
        "title": "Stockton and Darlington Railway Opens",
        "year": 1825,
        "dateDisplay": "Sep 27, 1825 AD",
        "lat": 54.5290,
        "lng": -1.5540,
        "locationName": "County Durham, England",
        "category": "science",
        "significance": 9,
        "summary": "The world's first public railway to use steam locomotives opened in England, inaugurating the global railway age.",
        "deepDive": {
            "context": "The Industrial Revolution urgently required efficient ways to transport heavy coal, iron, and manufactured goods across land faster than horse-drawn carts and canals. Ingenious engineers realized that pairing steam power with iron rails offered limitless potential.",
            "whatHappened": "George Stephenson's locomotive 'Locomotion No. 1' hauled a heavily loaded train of coal and passengers along the 26-mile Stockton and Darlington line before cheering crowds, proving the economic and technical viability of steam railways.",
            "legacy": "Railways rapidly connected continents, revolutionized commerce, shortened travel times from weeks to hours, and reshaped human geography forever."
        },
        "wikiTitle": "Stockton_and_Darlington_Railway",
        "wikiUrl": "https://en.wikipedia.org/wiki/Stockton_and_Darlington_Railway"
    },
    {
        "id": "evt-1833-slavery-abolition-act",
        "title": "Slavery Abolition Act Passed in Britain",
        "year": 1833,
        "dateDisplay": "Aug 28, 1833 AD",
        "lat": 51.5074,
        "lng": -0.1278,
        "locationName": "London, United Kingdom",
        "category": "politics",
        "significance": 9,
        "summary": "The British Parliament passed the Slavery Abolition Act, outlawing chattel slavery throughout most of the British Empire.",
        "deepDive": {
            "context": "Decades of relentless moral agitation by abolitionists like Thomas Clarkson, William Wilberforce, and enslaved rebels like Sam Sharpe exposed the unspeakable horrors of plantation slavery across Caribbean colonies.",
            "whatHappened": "Responding to mounting public pressure and slave rebellions, Parliament enacted legislation abolishing slavery across most British territories, providing financial compensation to former slave owners while transitioning enslaved people through a forced 'apprenticeship' period.",
            "legacy": "While deeply flawed and paternalistic in its implementation, the Act marked a massive geopolitical turning point against global human trafficking, pressuring other empires to follow suit."
        },
        "wikiTitle": "Slavery_Abolition_Act_1833",
        "wikiUrl": "https://en.wikipedia.org/wiki/Slavery_Abolition_Act_1833"
    },
    {
        "id": "evt-1837-telegraph-patented",
        "title": "Electric Telegraph Patented",
        "year": 1837,
        "dateDisplay": "Jun 10, 1837 AD",
        "lat": 51.5074,
        "lng": -0.1278,
        "locationName": "London, United Kingdom",
        "category": "science",
        "significance": 9,
        "summary": "William Fothergill Cooke and Charles Wheatstone patented the first commercial electric telegraph, revolutionizing long-distance telecommunications.",
        "deepDive": {
            "context": "As railways expanded rapidly across Victorian Britain, coordinating train timetables and preventing collisions required instantaneous communication faster than mounted riders or optical semaphore towers.",
            "whatHappened": "Cooke and Wheatstone successfully developed and patented an electrical needle telegraph system, which was soon deployed along Great Western Railway lines to transmit operational signals.",
            "legacy": "The electric telegraph severed communication from physical transportation, laying the groundwork for submarine cables, telephones, and the modern internet."
        },
        "wikiTitle": "Electrical_telegraph",
        "wikiUrl": "https://en.wikipedia.org/wiki/Electrical_telegraph"
    },
    {
        "id": "evt-1839-opium-war-begins",
        "title": "First Opium War Begins",
        "year": 1839,
        "dateDisplay": "Mar 18, 1839 AD",
        "lat": 22.3193,
        "lng": 114.1694,
        "locationName": "Canton (Guangzhou), China",
        "category": "conflict",
        "significance": 9,
        "summary": "Tensions over British opium smuggling into China erupted into the First Opium War, exposing Qing dynasty vulnerabilities and starting China's 'Century of Humiliation'.",
        "deepDive": {
            "context": "British merchants eager to balance their massive tea imports flooded Qing China with addictive Indian opium, triggering a severe public health and silver-drain crisis. Chinese Imperial Commissioner Lin Zexu cracked down hard, seizing and destroying thousands of chests of British opium.",
            "whatHappened": "Outraged by property loss and emboldened by industrial military superiority, the British Empire dispatched gunboats to blockade Chinese ports and bombard coastal forts, overwhelming Qing defenses with advanced naval artillery.",
            "legacy": "The war ended with the unequal Treaty of Nanking, ceding Hong Kong to Britain and opening treaty ports that crippled Chinese sovereignty for a century."
        },
        "wikiTitle": "First_Opium_War",
        "wikiUrl": "https://en.wikipedia.org/wiki/First_Opium_War"
    },
    {
        "id": "evt-1848-communist-manifesto",
        "title": "Publication of The Communist Manifesto",
        "year": 1848,
        "dateDisplay": "Feb 21, 1848 AD",
        "lat": 51.5074,
        "lng": -0.1278,
        "locationName": "London, United Kingdom",
        "category": "culture",
        "significance": 10,
        "summary": "Karl Marx and Friedrich Engels published The Communist Manifesto amidst Europe's revolutionary year, igniting modern socialist and labor movements.",
        "deepDive": {
            "context": "Amidst the brutal labor exploitation of early industrial capitalism and the widespread poverty of the European working class, radical thinkers sought deep structural explanations for economic inequality.",
            "whatHappened": "Commissioned by the Communist League, Marx and Engels penned a fiery pamphlet arguing that all human history is driven by class struggle between the bourgeoisie and the proletariat, famously concluding with the rallying cry: 'Workers of all countries, unite!'",
            "legacy": "The Manifesto became one of the most influential political texts in human history, inspiring 20th-century revolutions, trade unionism, and global ideological divisions."
        },
        "wikiTitle": "The_Communist_Manifesto",
        "wikiUrl": "https://en.wikipedia.org/wiki/The_Communist_Manifesto"
    },
    {
        "id": "evt-1850-taiping-rebellion",
        "title": "Taiping Rebellion Begins",
        "year": 1850,
        "dateDisplay": "Jan 11, 1850 AD",
        "lat": 23.3500,
        "lng": 110.4833,
        "locationName": "Jintian, Guangxi, China",
        "category": "conflict",
        "significance": 9,
        "summary": "Hong Xiuquan launched the Taiping Rebellion against the Qing dynasty, creating a millenarian Christian state that resulted in one of history's deadliest civil wars.",
        "deepDive": {
            "context": "Qing China was buckling under foreign imperialism, rampant corruption, overpopulation, and economic misery following the Opium War. Hakka visionary Hong Xiuquan, after failing imperial examinations and experiencing religious visions, concluded he was the younger brother of Jesus Christ.",
            "whatHappened": "Hong established the Heavenly Kingdom of Great Peace, preaching radical social doctrines including common property, gender equality, and the abolition of foot binding. His zealous army captured Nanjing and threatened Beijing before western-backed Qing forces crushed the rebellion.",
            "legacy": "The catastrophic conflict claimed an estimated 20 to 30 million lives, permanently weakening the Qing dynasty and devastating the heartland of China."
        },
        "wikiTitle": "Taiping_Rebellion",
        "wikiUrl": "https://en.wikipedia.org/wiki/Taiping_Rebellion"
    },

    # --- Era 1851–1900 ---
    {
        "id": "evt-1859-origin-of-species",
        "title": "Publication of On the Origin of Species",
        "year": 1859,
        "dateDisplay": "Nov 24, 1859 AD",
        "lat": 51.5074,
        "lng": -0.1278,
        "locationName": "London, United Kingdom",
        "category": "science",
        "significance": 10,
        "summary": "Charles Darwin published On the Origin of Species, establishing the theory of evolution by natural selection and revolutionizing biology.",
        "deepDive": {
            "context": "Drawing upon decades of meticulous observations gathered during his voyage on HMS Beagle and experiments with pigeon breeding, naturalist Charles Darwin formulated a revolutionary mechanism explaining the diversity of life on Earth.",
            "whatHappened": "Faced with pressure from fellow naturalist Alfred Russel Wallace's independent discovery, Darwin published his masterwork arguing that populations evolve over generations through differential reproductive success driven by natural selection.",
            "legacy": "Darwin's theory fundamentally dismantled teleological views of creation, uniting all biological sciences and deeply impacting philosophy, theology, and human self-understanding."
        },
        "wikiTitle": "On_the_Origin_of_Species",
        "wikiUrl": "https://en.wikipedia.org/wiki/On_the_Origin_of_Species"
    },
    {
        "id": "evt-1861-american-civil-war",
        "title": "American Civil War Begins (Fort Sumter)",
        "year": 1861,
        "dateDisplay": "Apr 12, 1861 AD",
        "lat": 32.7522,
        "lng": -79.8747,
        "locationName": "Charleston Harbor, South Carolina",
        "category": "conflict",
        "significance": 10,
        "summary": "Confederate batteries opened fire on Fort Sumter, sparking the American Civil War over the preservation of the Union and the abolition of chattel slavery.",
        "deepDive": {
            "context": "Decades of escalating sectional conflict over the expansion of slavery into western territories culminated in the election of Abraham Lincoln, prompting eleven Southern states to secede and form the Confederacy.",
            "whatHappened": "When President Lincoln attempted to resupply federal troops stationed at Fort Sumter in Charleston harbor, Confederate forces under General P.G.T. Beauregard bombarded the island fortress until its garrison surrendered.",
            "legacy": "The grueling four-year war preserved the United States, ended chattel slavery via the 13th Amendment, and modernized industrial warfare at a cost of over 600,000 American lives."
        },
        "wikiTitle": "American_Civil_War",
        "wikiUrl": "https://en.wikipedia.org/wiki/American_Civil_War"
    },
    {
        "id": "evt-1865-lincoln-assassination",
        "title": "Assassination of Abraham Lincoln",
        "year": 1865,
        "dateDisplay": "Apr 15, 1865 AD",
        "lat": 38.8951,
        "lng": -77.0364,
        "locationName": "Washington, D.C., USA",
        "category": "conflict",
        "significance": 9,
        "summary": "President Abraham Lincoln was assassinated by John Wilkes Booth just days after the American Civil War ended, plunging the nation into mourning and political crisis.",
        "deepDive": {
            "context": "As the American Civil War drew to a triumphant close for the Union, President Lincoln laid out compassionate plans for national reconciliation and civil rights for newly freed Black Americans.",
            "whatHappened": "Confederate sympathizer and actor John Wilkes Booth shot Lincoln at Ford's Theatre in Washington, escaping briefly before being tracked down and killed in a barn standoff.",
            "legacy": "Lincoln's untimely death derailed moderate Reconstruction policies, leaving a fractured nation to struggle through bitter political battles over civil rights and southern integration for decades."
        },
        "wikiTitle": "Assassination_of_Abraham_Lincoln",
        "wikiUrl": "https://en.wikipedia.org/wiki/Assassination_of_Abraham_Lincoln"
    },
    {
        "id": "evt-1868-meiji-restoration",
        "title": "Meiji Restoration in Japan",
        "year": 1868,
        "dateDisplay": "Jan 3, 1868 AD",
        "lat": 35.6762,
        "lng": 139.6503,
        "locationName": "Tokyo (Edo), Japan",
        "category": "politics",
        "significance": 10,
        "summary": "Samurai loyalists overthrew the Tokugawa shogunate, restoring imperial rule under Emperor Meiji and launching Japan's meteoric modernization.",
        "deepDive": {
            "context": "For over two centuries, Tokugawa Japan maintained strict isolationist feudal policies until US Commodore Matthew Perry's gunboats forced open its ports in 1853, exposing Japan to Western imperialism.",
            "whatHappened": "Reform-minded samurai rallied around the young Emperor Meiji, overthrowing the shogunate and enacting sweeping westernizing reforms: abolishing feudalism, establishing universal education, building modern railways, and creating a formidable industrialized military.",
            "legacy": "Japan transformed within decades from a feudal agrarian society into a premier global industrial and military power capable of defeating Western empires."
        },
        "wikiTitle": "Meiji_Restoration",
        "wikiUrl": "https://en.wikipedia.org/wiki/Meiji_Restoration"
    },
    {
        "id": "evt-1869-suez-canal",
        "title": "Opening of the Suez Canal",
        "year": 1869,
        "dateDisplay": "Nov 17, 1869 AD",
        "lat": 30.5852,
        "lng": 32.2654,
        "locationName": "Port Said, Egypt",
        "category": "exploration",
        "significance": 9,
        "summary": "The Suez Canal opened to international navigation, connecting the Mediterranean and Red Seas and slashing maritime transit times between Europe and Asia.",
        "deepDive": {
            "context": "Conceived by French diplomat Ferdinand de Lesseps and built using forced Egyptian labor under harrowing conditions, the canal project aimed to bypass the treacherous, lengthy circumnavigation of the African continent.",
            "whatHappened": "An imperial flotilla led by the French royal yacht l'Aigle triumphantly traversed the entire 100-mile waterway from Port Said to Suez, officially opening global trade routes.",
            "legacy": "The canal radically accelerated global commerce and imperialism, becoming a vital geopolitical chokepoint that triggered numerous military interventions, including the 1956 Suez Crisis."
        },
        "wikiTitle": "Suez_Canal",
        "wikiUrl": "https://en.wikipedia.org/wiki/Suez_Canal"
    },
    {
        "id": "evt-1876-telephone-patented",
        "title": "Alexander Graham Bell Patented the Telephone",
        "year": 1876,
        "dateDisplay": "Mar 7, 1876 AD",
        "lat": 42.3601,
        "lng": -71.0589,
        "locationName": "Boston, Massachusetts, USA",
        "category": "science",
        "significance": 9,
        "summary": "Alexander Graham Bell received the patent for the electric telephone, enabling vocal communication across vast distances.",
        "deepDive": {
            "context": "Building on his work with telegraph systems for the deaf, Scottish-born inventor Alexander Graham Bell experimented with transmitting vocal sounds as fluctuating electrical currents.",
            "whatHappened": "Bell successfully transmitted his famous command—'Mr. Watson, come here, I want to see you'—over electrical wires, proving that human speech could be instantly conveyed electronically.",
            "legacy": "The telephone revolutionized personal communication, global commerce, and military command, shrinking interpersonal distances worldwide."
        },
        "wikiTitle": "Invention_of_the_telephone",
        "wikiUrl": "https://en.wikipedia.org/wiki/Invention_of_the_telephone"
    },
    {
        "id": "evt-1879-germ-theory-koch-pasteur",
        "title": "Triumph of Germ Theory",
        "year": 1879,
        "dateDisplay": "Jan 1, 1879 AD",
        "lat": 48.8566,
        "lng": 2.3522,
        "locationName": "Paris, France",
        "category": "science",
        "significance": 10,
        "summary": "Louis Pasteur and Robert Koch definitively established germ theory, proving that specific microscopic organisms cause infectious diseases.",
        "deepDive": {
            "context": "For millennia, humanity blamed plagues and infections on miasma, bad air, or bodily humors. Surgical wards were butcheries where wound infections killed half of all patients.",
            "whatHappened": "Through meticulous laboratory experiments with anthrax, silkworms, and fermentation, Pasteur and Koch isolated specific bacteria as the direct pathogens responsible for infectious diseases, introducing antiseptic surgical practices and pasteurization.",
            "legacy": "Germ theory saved hundreds of millions of lives through sterile surgery, clean water sanitation, vaccination, and antibiotics, doubling human life expectancy."
        },
        "wikiTitle": "Germ_theory_of_disease",
        "wikiUrl": "https://en.wikipedia.org/wiki/Germ_theory_of_disease"
    },
    {
        "id": "evt-1885-berlin-conference",
        "title": "Berlin Conference (Scramble for Africa)",
        "year": 1885,
        "dateDisplay": "Feb 26, 1885 AD",
        "lat": 52.5200,
        "lng": 13.4050,
        "locationName": "Berlin, Germany",
        "category": "politics",
        "significance": 9,
        "summary": "European powers concluded the Berlin Conference, establishing arbitrary rules for the imperialist partition and colonization of Africa.",
        "deepDive": {
            "context": "Eager to secure African raw materials, rubber, minerals, and markets without triggering direct European wars, German Chancellor Otto von Bismarck convened European colonial powers in Berlin.",
            "whatHappened": "Delegates drew lines across maps of Africa with zero regard for ethnic, linguistic, or kingdom boundaries, declaring that any European nation exercising 'effective occupation' could claim colonial territory.",
            "legacy": "The conference ignited the brutal 'Scramble for Africa', resulting in widespread atrocities (such as in the Congo Free State) and leaving a legacy of artificial borders and ethnic conflicts persisting today."
        },
        "wikiTitle": "Berlin_Conference",
        "wikiUrl": "https://en.wikipedia.org/wiki/Berlin_Conference"
    },
    {
        "id": "evt-1896-battle-adwa",
        "title": "Battle of Adwa",
        "year": 1896,
        "dateDisplay": "Mar 1, 1896 AD",
        "lat": 14.1667,
        "lng": 38.9000,
        "locationName": "Adwa, Ethiopia",
        "category": "conflict",
        "significance": 9,
        "summary": "Ethiopian forces under Emperor Menelik II decisively defeated the invading Italian army at Adwa, preserving African sovereignty against European colonization.",
        "deepDive": {
            "context": "During the height of the Scramble for Africa, Italy sought to conquer the ancient Christian kingdom of Ethiopia to establish an East African colony, relying on superior modern artillery and rifles.",
            "whatHappened": "Emperor Menelik II mobilized a massive, well-equipped national army of over 100,000 troops. At Adwa, Ethiopian forces outmaneuvered and overwhelmed the Italian invaders, capturing thousands of prisoners and forcing Rome to recognize Ethiopian independence.",
            "legacy": "Adwa sent shockwaves across the colonial world, serving as a powerful beacon of anti-colonial resistance and inspiring pan-African movements globally."
        },
        "wikiTitle": "Battle_of_Adwa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Battle_of_Adwa"
    },
    {
        "id": "evt-1900-boxer-rebellion",
        "title": "Boxer Rebellion in China",
        "year": 1900,
        "dateDisplay": "Nov 7, 1900 AD",
        "lat": 39.9042,
        "lng": 116.4074,
        "locationName": "Beijing, China",
        "category": "conflict",
        "significance": 9,
        "summary": "The anti-foreign Boxer uprising in China led to a multinational military intervention, further weakening the Qing dynasty.",
        "deepDive": {
            "context": "Resentment against foreign imperialism, Christian missionary activities, and economic exploitation boiled over among rural peasants in northern China known as the 'Boxers'.",
            "whatHappened": "Boxer militias besieged foreign legations in Beijing, prompting an eight-nation alliance (including US, British, Russian, Japanese, and German troops) to launch a military expedition to relieve the siege and sack Beijing.",
            "legacy": "China was forced to pay crippling indemnities under the Boxer Protocol, accelerating the collapse of the imperial system and paving the way for the 1911 revolution."
        },
        "wikiTitle": "Boxer_Rebellion",
        "wikiUrl": "https://en.wikipedia.org/wiki/Boxer_Rebellion"
    },

    # --- Era 1901–1945 ---
    {
        "id": "evt-1903-wright-brothers-flight",
        "title": "Wright Brothers' First Powered Flight",
        "year": 1903,
        "dateDisplay": "Dec 17, 1903 AD",
        "lat": 36.0221,
        "lng": -75.6706,
        "locationName": "Kitty Hawk, North Carolina",
        "category": "science",
        "significance": 10,
        "summary": "Orville and Wilbur Wright successfully achieved the world's first controlled, sustained powered heavier-than-air flight, inaugurating the aviation age.",
        "deepDive": {
            "context": "For centuries, inventors dreamed of human flight, attempting dangerous gliders and flapping machines. Through rigorous wind-tunnel testing and innovative three-axis wing warping control systems, Ohio bicycle mechanics Wilbur and Orville Wright solved the physics of flight.",
            "whatHappened": "On the windy dunes of Kitty Hawk, Orville piloted the Wright Flyer for 12 seconds over 120 feet on the first controlled flight, with subsequent flights extending further that same day.",
            "legacy": "Aviation shrank the globe, revolutionized warfare, commercialized global travel, and eventually enabled humanity to venture into outer space."
        },
        "wikiTitle": "Wright_brothers",
        "wikiUrl": "https://en.wikipedia.org/wiki/Wright_brothers"
    },
    {
        "id": "evt-1911-xinhai-revolution",
        "title": "Xinhai Revolution in China",
        "year": 1911,
        "dateDisplay": "Oct 10, 1911 AD",
        "lat": 30.5928,
        "lng": 114.3055,
        "locationName": "Wuhan, China",
        "category": "politics",
        "significance": 10,
        "summary": "The Wuchang Uprising sparked the Xinhai Revolution, successfully overthrowing China's 2,000-year imperial dynastic system and establishing the Republic of China.",
        "deepDive": {
            "context": "Decades of foreign humiliations, devastating internal rebellions like the Taiping, and disastrous Qing court reforms left China ripe for radical republican overthrow.",
            "whatHappened": "Revolutionary soldiers in Wuchang successfully mutinied against Qing authorities, triggering a domino effect of provincial defections led by Sun Yat-sen's alliance. The child emperor Puyi abdicated early the next year.",
            "legacy": "The revolution ended millennia of imperial dynasties in China, though it ushered in decades of warlordism, civil war, and Japanese invasion before the communist victory in 1949."
        },
        "wikiTitle": "Xinhai_Revolution",
        "wikiUrl": "https://en.wikipedia.org/wiki/Xinhai_Revolution"
    },
    {
        "id": "evt-1914-assassination-archduke",
        "title": "Assassination of Archduke Franz Ferdinand",
        "year": 1914,
        "dateDisplay": "Jun 28, 1914 AD",
        "lat": 43.8563,
        "lng": 18.4131,
        "locationName": "Sarajevo, Bosnia",
        "category": "conflict",
        "significance": 10,
        "summary": "Gavril Princip assassinated Archduke Franz Ferdinand in Sarajevo, triggering the July Crisis and plunging the world into World War I.",
        "deepDive": {
            "context": "Tensions simmered across Europe due to militarism, secret alliances, imperial rivalries, and nationalist unrest in the Balkans, known as the 'powder keg of Europe'.",
            "whatHappened": "Serbian nationalist militant Gavril Princip shot Archduke Franz Ferdinand, heir to the Austro-Hungarian throne, and his wife during a royal visit in Sarajevo. Austria-Hungary issued an ultimatum, activating a chain reaction of mutual defense pacts among European powers.",
            "legacy": "World War I destroyed four major empires (Austro-Hungarian, Ottoman, Russian, and German), redrew global borders, killed 20 million people, and set the stage for World War II."
        },
        "wikiTitle": "Assassination_of_Archduke_Franz_Ferdinand",
        "wikiUrl": "https://en.wikipedia.org/wiki/Assassination_of_Archduke_Franz_Ferdinand"
    },
    {
        "id": "evt-1917-russian-revolution",
        "title": "Bolshevik October Revolution",
        "year": 1917,
        "dateDisplay": "Nov 7, 1917 AD",
        "lat": 59.9343,
        "lng": 30.3351,
        "locationName": "Petrograd, Russia",
        "category": "politics",
        "significance": 10,
        "summary": "Vladimir Lenin and the Bolsheviks seized power in Petrograd during the October Revolution, creating the world's first communist state.",
        "deepDive": {
            "context": "Russia's disastrous participation in World War I exacerbated famine, economic collapse, and popular rage, leading to the overthrow of Tsar Nicholas II in the February Revolution.",
            "whatHappened": "Promising 'Peace, Land, and Bread', Vladimir Lenin and Leon Trotsky led armed Bolshevik red guards in a swift coup, storming the Winter Palace and overthrowing the provisional government.",
            "legacy": "The revolution birthed the Soviet Union, triggering the Cold War, inspiring global communist movements, and fundamentally reshaping 20th-century geopolitical history."
        },
        "wikiTitle": "October_Revolution",
        "wikiUrl": "https://en.wikipedia.org/wiki/October_Revolution"
    },
    {
        "id": "evt-1919-treaty-of-versailles",
        "title": "Signing of the Treaty of Versailles",
        "year": 1919,
        "dateDisplay": "Jun 28, 1919 AD",
        "lat": 48.8049,
        "lng": 2.1204,
        "locationName": "Versailles, France",
        "category": "politics",
        "significance": 10,
        "summary": "The Treaty of Versailles officially ended World War I, imposing harsh reparations on Germany and planting the seeds for future global conflict.",
        "deepDive": {
            "context": "Following the devastating carnage of WWI, victorious Allied leaders gathered at the Paris Peace Conference to dictate peace terms to the defeated Central Powers.",
            "whatHappened": "Signed in the Hall of Mirrors, the treaty forced Germany to accept sole war guilt, surrender vital territory, disarm its military, and pay crippling financial reparations while establishing the League of Nations.",
            "legacy": "The punitive terms humiliated Germany, wrecked its economy, and fostered extreme nationalist resentment that directly fueled the rise of Adolf Hitler and World War II."
        },
        "wikiTitle": "Treaty_of_Versailles",
        "wikiUrl": "https://en.wikipedia.org/wiki/Treaty_of_Versailles"
    },
    {
        "id": "evt-1929-wall-street-crash",
        "title": "Wall Street Stock Market Crash",
        "year": 1929,
        "dateDisplay": "Oct 29, 1929 AD",
        "lat": 40.7074,
        "lng": -74.0113,
        "locationName": "New York City, USA",
        "category": "disaster",
        "significance": 10,
        "summary": "The collapse of the US stock market on 'Black Tuesday' triggered the Great Depression, plunging the global economy into unprecedented financial ruin.",
        "deepDive": {
            "context": "The Roaring Twenties had fostered rampant stock speculation, overproduction, agricultural distress, and fragile banking systems fueled by reckless borrowing.",
            "whatHappened": "On October 29, 1929, panic selling flooded the New York Stock Exchange, wiping out billions of dollars in wealth in days. Bank runs ensued globally, closing thousands of businesses and creating mass unemployment.",
            "legacy": "The Great Depression devastated global standards of living, fueled extremist politics across Europe and Asia, and prompted massive government intervention via the New Deal."
        },
        "wikiTitle": "Wall_Street_crash_of_1929",
        "wikiUrl": "https://en.wikipedia.org/wiki/Wall_Street_crash_of_1929"
    },
    {
        "id": "evt-1939-world-war-2-begins",
        "title": "Invasion of Poland (World War II Begins)",
        "year": 1939,
        "dateDisplay": "Sep 1, 1939 AD",
        "lat": 52.2297,
        "lng": 21.0122,
        "locationName": "Warsaw, Poland",
        "category": "conflict",
        "significance": 10,
        "summary": "Nazi Germany invaded Poland without a declaration of war, prompting Britain and France to declare war and starting World War II.",
        "deepDive": {
            "context": "Adolf Hitler's aggressive territorial expansion in Europe, unchecked by the League of Nations during the annexation of Austria and Czechoslovakia, emboldened the Nazi regime.",
            "whatHappened": "Utilizing brutal Blitzkrieg tactics combining fast panzer armor divisions and Luftwaffe air strikes, German forces crushed Polish defenses in weeks while Soviet forces invaded from the east under the Molotov-Ribbentrop Pact.",
            "legacy": "World War II became the deadliest conflict in human history, resulting in 75–80 million fatalities, the Holocaust, the nuclear age, and the bipolar Cold War order."
        },
        "wikiTitle": "Invasion_of_Poland",
        "wikiUrl": "https://en.wikipedia.org/wiki/Invasion_of_Poland"
    },
    {
        "id": "evt-1941-pearl-harbor",
        "title": "Attack on Pearl Harbor",
        "year": 1941,
        "dateDisplay": "Dec 7, 1941 AD",
        "lat": 21.3649,
        "lng": -157.9497,
        "locationName": "Oahu, Hawaii",
        "category": "conflict",
        "significance": 10,
        "summary": "Imperial Japanese carrier aircraft launched a surprise attack on the US Pacific Fleet at Pearl Harbor, drawing the United States directly into World War II.",
        "deepDive": {
            "context": "Faced with crippling US oil and steel embargoes designed to halt Japanese aggression in China and French Indochina, Tokyo decided on a preemptive strike to cripple the US Navy.",
            "whatHappened": "Japanese naval aviators launched two surprise waves of torpedo bombers and dive bombers against US battleships moored at Pearl Harbor, sinking four battleships and killing over 2,400 Americans.",
            "legacy": "The attack galvanized American public opinion, instantly uniting the nation for total war and ensuring the eventual defeat of the Axis powers across Europe and the Pacific."
        },
        "wikiTitle": "Attack_on_Pearl_Harbor",
        "wikiUrl": "https://en.wikipedia.org/wiki/Attack_on_Pearl_Harbor"
    },
    {
        "id": "evt-1944-d-day",
        "title": "D-Day Normandy Landings",
        "year": 1944,
        "dateDisplay": "Jun 6, 1944 AD",
        "lat": 49.3400,
        "lng": -0.8600,
        "locationName": "Normandy, France",
        "category": "conflict",
        "significance": 10,
        "summary": "Allied forces launched Operation Overlord, executing the largest amphibious invasion in history to liberate Western Europe from Nazi occupation.",
        "deepDive": {
            "context": "To defeat Nazi Germany, Allied powers needed to establish a permanent second front in Western Europe by crossing the heavily fortified English Channel against German Atlantic Wall defenses.",
            "whatHappened": "Under General Dwight D. Eisenhower, over 150,000 American, British, and Canadian troops landed across five Normandy beaches in a meticulously planned amphibious assault supported by thousands of ships and aircraft.",
            "legacy": "D-Day succeeded in establishing a vital foothold in France, leading directly to the liberation of Paris and the eventual collapse of Nazi Germany."
        },
        "wikiTitle": "Normandy_landings",
        "wikiUrl": "https://en.wikipedia.org/wiki/Normandy_landings"
    },
    {
        "id": "evt-1945-atomic-bombings",
        "title": "Atomic Bombings of Hiroshima and Nagasaki",
        "year": 1945,
        "dateDisplay": "Aug 6 & 9, 1945 AD",
        "lat": 34.3853,
        "lng": 132.4553,
        "locationName": "Hiroshima & Nagasaki, Japan",
        "category": "conflict",
        "significance": 10,
        "summary": "The United States dropped atomic bombs on Hiroshima and Nagasaki, destroying both cities and ending World War II while ushering in the nuclear age.",
        "deepDive": {
            "context": "Developed under extreme secrecy by the Manhattan Project, the atomic bomb represented a quantum leap in destructive power. With Allied forces facing ferocious resistance in island campaigns, US leaders sought a rapid end to the war.",
            "whatHappened": "B-29 bombers dropped 'Little Boy' on Hiroshima and 'Fat Man' on Nagasaki, instantly killing over 150,000 people and injuring hundreds of thousands more from radiation and thermal burns, prompting Emperor Hirohito's unconditional surrender.",
            "legacy": "Nuclear weapons forever transformed geopolitics, creating the terrifying doctrine of Mutually Assured Destruction (MAD) and defining the nuclear arms race of the Cold War."
        },
        "wikiTitle": "Atomic_bombings_of_Hiroshima_and_Nagasaki",
        "wikiUrl": "https://en.wikipedia.org/wiki/Atomic_bombings_of_Hiroshima_and_Nagasaki"
    },

    # --- Era 1946–1990 ---
    {
        "id": "evt-1947-indian-independence",
        "title": "Partition and Independence of India",
        "year": 1947,
        "dateDisplay": "Aug 15, 1947 AD",
        "lat": 28.6139,
        "lng": 77.2090,
        "locationName": "New Delhi, India",
        "category": "politics",
        "significance": 10,
        "summary": "British India gained independence and was violently partitioned into India and Pakistan, triggering one of history's largest mass migrations.",
        "deepDive": {
            "context": "Decades of mass civil disobedience led by Mahatma Gandhi, Subhas Chandra Bose, and the Indian National Congress finally broke British imperial resolve following World War II.",
            "whatHappened": "British cartographer Cyril Radcliffe hastily drew partition borders dividing the subcontinent along religious lines. Over 15 million people fled across borders amid horrific communal violence, riots, and the deaths of over a million people.",
            "legacy": "The partition birthed two nuclear-armed rivals, left enduring geopolitical wounds over Kashmir, and accelerated the collapse of the British Empire worldwide."
        },
        "wikiTitle": "Partition_of_India",
        "wikiUrl": "https://en.wikipedia.org/wiki/Partition_of_India"
    },
    {
        "id": "evt-1948-state-of-israel",
        "title": "Establishment of the State of Israel",
        "year": 1948,
        "dateDisplay": "May 14, 1948 AD",
        "lat": 31.7683,
        "lng": 35.2137,
        "locationName": "Tel Aviv / Jerusalem",
        "category": "politics",
        "significance": 10,
        "summary": "The State of Israel was established, immediately sparking the 1948 Arab-Israeli War and initiating decades of profound Middle Eastern conflict.",
        "deepDive": {
            "context": "Following the horrific tragedy of the Holocaust and centuries of Zionist aspirations, the United Nations proposed partitioning Mandatory Palestine into Jewish and Arab states.",
            "whatHappened": "As British forces withdrew, Jewish leaders led by David Ben-Gurion declared the independence of Israel. Neighboring Arab armies immediately invaded, sparking a brutal war that resulted in Israeli victory and the Palestinian Nakba.",
            "legacy": "The conflict created an enduring geopolitical crisis in the Middle East, displacing hundreds of thousands of Palestinian refugees and reshaping regional alliances."
        },
        "wikiTitle": "Israeli_Declaration_of_Independence",
        "wikiUrl": "https://en.wikipedia.org/wiki/Israeli_Declaration_of_Independence"
    },
    {
        "id": "evt-1949-prc-founded",
        "title": "Establishment of the People's Republic of China",
        "year": 1949,
        "dateDisplay": "Oct 1, 1949 AD",
        "lat": 39.9042,
        "lng": 116.4074,
        "locationName": "Beijing, China",
        "category": "politics",
        "significance": 10,
        "summary": "Mao Zedong proclaimed the People's Republic of China in Tiananmen Square after defeating Chiang Kai-shek's Nationalists in the Chinese Civil War.",
        "deepDive": {
            "context": "Following WWII, China's bitter civil war resumed between Mao's Communist Party and Chiang Kai-shek's US-backed Kuomintang, who lost popular support due to hyperinflation and corruption.",
            "whatHappened": "The People's Liberation Army captured major cities, forcing the Nationalists to retreat to Taiwan. On October 1, 1949, Mao stood atop Tiananmen Gate and declared the founding of the PRC.",
            "legacy": "The communist victory dramatically shifted the Cold War balance of power, created a new socialist superpower, and radically transformed Chinese society."
        },
        "wikiTitle": "People%27s_Republic_of_China",
        "wikiUrl": "https://en.wikipedia.org/wiki/People%27s_Republic_of_China"
    },
    {
        "id": "evt-1953-dna-structure",
        "title": "Discovery of DNA Double Helix Structure",
        "year": 1953,
        "dateDisplay": "Apr 25, 1953 AD",
        "lat": 52.2053,
        "lng": 0.1218,
        "locationName": "Cambridge, England",
        "category": "science",
        "significance": 10,
        "summary": "James Watson and Francis Crick published the double helix structure of DNA, built upon critical data from Rosalind Franklin and Maurice Wilkins.",
        "deepDive": {
            "context": "By the early 1950s, scientists knew genetic heredity relied on DNA molecules, but its exact 3D molecular architecture remained an elusive chemical mystery.",
            "whatHappened": "Using Rosalind Franklin's stunning X-ray diffraction image (Photo 51) without her explicit knowledge, Watson and Crick deduced that DNA forms a twisted double helix, explaining how genetic information replicates and codes life.",
            "legacy": "This discovery birthed modern molecular biology and genetics, paving the way for genetic engineering, forensic DNA profiling, CRISPR, and personalized medicine."
        },
        "wikiTitle": "Molecular_structure_of_Nucleic_Acids",
        "wikiUrl": "https://en.wikipedia.org/wiki/Molecular_structure_of_Nucleic_Acids"
    },
    {
        "id": "evt-1957-sputnik",
        "title": "Launch of Sputnik 1",
        "year": 1957,
        "dateDisplay": "Oct 4, 1957 AD",
        "lat": 45.9650,
        "lng": 63.3050,
        "locationName": "Baikonur, Kazakhstan",
        "category": "science",
        "significance": 10,
        "summary": "The Soviet Union successfully launched Sputnik 1, the world's first artificial satellite, sparking the Space Race.",
        "deepDive": {
            "context": "Amidst escalating Cold War technological competition, both superpowers secretly developed intercontinental ballistic missile programs capable of delivering nuclear warheads.",
            "whatHappened": "Using an R-7 Semyorka rocket, the USSR successfully launched a polished metal sphere equipped with radio transmitters into Earth orbit, where its iconic beep shocked the American public.",
            "legacy": "Sputnik catalyzed the creation of NASA, accelerated US investments in science and education, and ignited the space race that culminated in humanity landing on the Moon."
        },
        "wikiTitle": "Sputnik_1",
        "wikiUrl": "https://en.wikipedia.org/wiki/Sputnik_1"
    },
    {
        "id": "evt-1960-year-of-africa",
        "title": "Year of Africa (17 Nations Gain Independence)",
        "year": 1960,
        "dateDisplay": "1960 AD",
        "lat": 5.6037,
        "lng": -0.1870,
        "locationName": "Accra, Ghana",
        "category": "politics",
        "significance": 9,
        "summary": "Seventeen African nations achieved independence from European colonial rule during 1960, fundamentally reshaping global geopolitics.",
        "deepDive": {
            "context": "Post-WWII exhaustion of European colonial powers, combined with rising pan-African nationalist movements led by figures like Kwame Nkrumah, Léopold Sédar Senghor, and Patrice Lumumba, made colonialism unsustainable.",
            "whatHappened": "Throughout 1960, nations including Nigeria, Cameroon, Senegal, Madagascar, and the Democratic Republic of the Congo successfully wrestled sovereignty from British, French, and Belgian empires.",
            "legacy": "The Year of Africa signaled the collapse of European colonial empires and gave the Global South a powerful collective voice at the United Nations."
        },
        "wikiTitle": "Year_of_Africa",
        "wikiUrl": "https://en.wikipedia.org/wiki/Year_of_Africa"
    },
    {
        "id": "evt-1962-cuban-missile-crisis",
        "title": "Cuban Missile Crisis",
        "year": 1962,
        "dateDisplay": "Oct 16–28, 1962 AD",
        "lat": 22.3512,
        "lng": -80.3732,
        "locationName": "Cuba / Washington D.C. / Moscow",
        "category": "conflict",
        "significance": 10,
        "summary": "A 13-day confrontation between the US and USSR over Soviet ballistic missiles deployed in Cuba brought the world to the brink of nuclear war.",
        "deepDive": {
            "context": "Following the failed Bay of Pigs invasion and US Jupiter missile deployments in Turkey, Soviet Premier Nikita Khrushchev covertly installed nuclear missiles in Cuba just 90 miles from Florida.",
            "whatHappened": "After US spy planes photographed the launch sites, President Kennedy instituted a naval quarantine around Cuba. Intense secret diplomacy averted disaster as Khrushchev agreed to withdraw the missiles in exchange for a US pledge not to invade Cuba and removal of Turkish missiles.",
            "legacy": "The crisis was the closest humanity ever came to nuclear annihilation, prompting the establishment of the Moscow-Washington hotline and subsequent arms control treaties."
        },
        "wikiTitle": "Cuban_Missile_Crisis",
        "wikiUrl": "https://en.wikipedia.org/wiki/Cuban_Missile_Crisis"
    },
    {
        "id": "evt-1963-mlb-marchonwashington",
        "title": "March on Washington ('I Have a Dream')",
        "year": 1963,
        "dateDisplay": "Aug 28, 1963 AD",
        "lat": 38.8895,
        "lng": -77.0353,
        "locationName": "Washington, D.C., USA",
        "category": "culture",
        "significance": 10,
        "summary": "Over 250,000 civil rights demonstrators marched on Washington, where Martin Luther King Jr. delivered his iconic 'I Have a Dream' speech.",
        "deepDive": {
            "context": "Systemic racial segregation, disenfranchisement, and violent police oppression plagued African Americans across the United States, sparking a vibrant nonviolent civil rights movement.",
            "whatHappened": "Massive crowds peacefully gathered at the Lincoln Memorial advocating for civil and economic rights. Dr. Martin Luther King Jr. electrified the nation with his visionary 'I Have a Dream' speech outlining a future of racial equality.",
            "legacy": "The march galvanized political support for the landmark Civil Rights Act of 1964 and Voting Rights Act of 1965, permanently transforming American democracy."
        },
        "wikiTitle": "March_on_Washington_for_Jobs_and_Freedom",
        "wikiUrl": "https://en.wikipedia.org/wiki/March_on_Washington_for_Jobs_and_Freedom"
    },
    {
        "id": "evt-1969-apollo-11",
        "title": "Apollo 11 Moon Landing",
        "year": 1969,
        "dateDisplay": "Jul 20, 1969 AD",
        "lat": 0.6740,
        "lng": 23.4720,
        "locationName": "Sea of Tranquility, Moon",
        "category": "exploration",
        "significance": 10,
        "summary": "NASA astronauts Neil Armstrong and Buzz Aldrin landed on the Moon, fulfilling President Kennedy's national goal and achieving a monumental milestone in human history.",
        "deepDive": {
            "context": "Urged on by the fierce Cold War rivalry with the Soviet Union, President John F. Kennedy committed the United States in 1961 to landing a man on the Moon before the decade was out.",
            "whatHappened": "Powered by the colossal Saturn V rocket, Apollo 11 carried the lunar module Eagle to the lunar surface. Neil Armstrong stepped onto the powdery lunar soil, famously declaring, 'That's one small step for man, one giant leap for mankind.'",
            "legacy": "The moon landing demonstrated the absolute peak of 20th-century technological engineering, uniting over 600 million television viewers in shared awe."
        },
        "wikiTitle": "Apollo_11",
        "wikiUrl": "https://en.wikipedia.org/wiki/Apollo_11"
    },
    {
        "id": "evt-1979-iranian-revolution",
        "title": "Iranian Islamic Revolution",
        "year": 1979,
        "dateDisplay": "Feb 11, 1979 AD",
        "lat": 35.6892,
        "lng": 51.3890,
        "locationName": "Tehran, Iran",
        "category": "politics",
        "significance": 10,
        "summary": "Ayatollah Ruhollah Khomeini overthrew the US-backed Shah Mohammad Reza Pahlavi, transforming Iran into an Islamic Republic and reshaping Middle Eastern geopolitics.",
        "deepDive": {
            "context": "Decades of autocratic rule, severe economic inequality, Western cultural imposition, and brutal suppression by the Shah's SAVAK secret police fueled widespread popular outrage across Iran.",
            "whatHappened": "Mass protests, general strikes, and clerical opposition forced the Shah to flee into exile. Ayatollah Khomeini returned triumphant from Paris to establish a revolutionary theocracy.",
            "legacy": "The revolution upended Western alliances in the Middle East, triggered the Iran-Hostage crisis, sparked the Iran-Iraq War, and fueled the rise of modern political Islam."
        },
        "wikiTitle": "Iranian_Revolution",
        "wikiUrl": "https://en.wikipedia.org/wiki/Iranian_Revolution"
    },
    {
        "id": "evt-1989-fall-of-berlin-wall",
        "title": "Fall of the Berlin Wall",
        "year": 1989,
        "dateDisplay": "Nov 9, 1989 AD",
        "lat": 52.5163,
        "lng": 13.3777,
        "locationName": "Berlin, Germany",
        "category": "politics",
        "significance": 10,
        "summary": "East German authorities opened border checkpoints, allowing jubilant citizens to breach and demolish the Berlin Wall, signaling the imminent collapse of the Soviet bloc.",
        "deepDive": {
            "context": "As Mikhail Gorbachev introduced policies of glasnost and perestroika across the USSR, anti-communist protests surged throughout Eastern Europe. East Germans fled en masse via Hungary and Czechoslovakia.",
            "whatHappened": "Following a confused official announcement regarding travel regulations, thousands of East Berliners converged on checkpoints. Overwhelmed border guards opened the gates, and ecstatic citizens swarmed the wall with hammers and chisels.",
            "legacy": "The fall of the wall led directly to German reunification in 1990 and the peaceful dissolution of the Soviet Union in 1991, ending the Cold War."
        },
        "wikiTitle": "Fall_of_the_Berlin_Wall",
        "wikiUrl": "https://en.wikipedia.org/wiki/Fall_of_the_Berlin_Wall"
    },
    {
        "id": "evt-1990-release-nelson-mandela",
        "title": "Release of Nelson Mandela",
        "year": 1990,
        "dateDisplay": "Feb 11, 1990 AD",
        "lat": -33.9249,
        "lng": 18.4241,
        "locationName": "Cape Town, South Africa",
        "category": "politics",
        "significance": 10,
        "summary": "Nelson Mandela was released from prison after 27 years, signaling the beginning of the end of South Africa's apartheid regime.",
        "deepDive": {
            "context": "South Africa's brutal apartheid regime faced crippling international economic sanctions, underground armed resistance, and sustained internal uprisings led by the African National Congress.",
            "whatHappened": "Under mounting pressure, newly elected President F.W. de Klerk lifted the ban on the ANC and ordered the unconditional release of Nelson Mandela from Victor Verster Prison, greeted by cheering throngs.",
            "legacy": "Mandela's release paved the way for peaceful negotiations, South Africa's first multiracial democratic elections in 1994, and his presidency, inspiring global reconciliation."
        },
        "wikiTitle": "Nelson_Mandela",
        "wikiUrl": "https://en.wikipedia.org/wiki/Nelson_Mandela"
    },

    # --- Era 1991–2026 ---
    {
        "id": "evt-1991-world-wide-web",
        "title": "World Wide Web Released to the Public",
        "year": 1991,
        "dateDisplay": "Aug 6, 1991 AD",
        "lat": 46.2333,
        "lng": 6.0500,
        "locationName": "CERN, Geneva, Switzerland",
        "category": "science",
        "significance": 10,
        "summary": "Tim Berners-Lee published the World Wide Web project on the internet, making it freely available to the public and igniting the digital information age.",
        "deepDive": {
            "context": "Working at CERN, British computer scientist Tim Berners-Lee invented HTML, URLs, and HTTP to allow researchers to easily share documents across global computer networks.",
            "whatHappened": "On August 6, 1991, Berners-Lee posted a summary of the World Wide Web project on internet newsgroups, releasing software and protocols to the public domain without royalties.",
            "legacy": "The web democratized global information, revolutionized commerce, media, education, and communication, and became the foundation of modern human civilization."
        },
        "wikiTitle": "World_Wide_Web",
        "wikiUrl": "https://en.wikipedia.org/wiki/World_Wide_Web"
    },
    {
        "id": "evt-1994-rwandan-genocide",
        "title": "Rwandan Genocide",
        "year": 1994,
        "dateDisplay": "Apr 7, 1994 AD",
        "lat": -1.9441,
        "lng": 30.0619,
        "locationName": "Kigali, Rwanda",
        "category": "conflict",
        "significance": 10,
        "summary": "Extremist Hutu militias slaughtered an estimated 800,000 Tutsis and moderate Hutus in Rwanda over 100 days amidst international inaction.",
        "deepDive": {
            "context": "Decades of colonial favoritism by Belgian authorities who pitted the Hutu majority against the Tutsi minority created deep ethnic polarization following Rwandan independence.",
            "whatHappened": "Following the assassination of President Juvénal Habyarimana, state-sponsored Hutu militias (Interahamwe) orchestrated a horrific genocide, systematically murdering Tutsis using machetes and firearms while the UN stood by.",
            "legacy": "The genocide devastated Central Africa, prompted the creation of the International Criminal Tribunal for Rwanda, and forced a reassessment of international humanitarian intervention principles."
        },
        "wikiTitle": "Rwandan_genocide",
        "wikiUrl": "https://en.wikipedia.org/wiki/Rwandan_genocide"
    },
    {
        "id": "evt-2001-september-11-attacks",
        "title": "September 11 Terrorist Attacks",
        "year": 2001,
        "dateDisplay": "Sep 11, 2001 AD",
        "lat": 40.7128,
        "lng": -74.0060,
        "locationName": "New York City & Washington, D.C., USA",
        "category": "conflict",
        "significance": 10,
        "summary": "Al-Qaeda terrorists hijacked four commercial airliners, crashing them into the World Trade Center and the Pentagon, killing nearly 3,000 people.",
        "deepDive": {
            "context": "Operating from safe havens in Taliban-controlled Afghanistan, Osama bin Laden's al-Qaeda network planned coordinated suicide attacks against American financial and military symbols.",
            "whatHappened": "Hijackers seized control of four domestic flights. Two struck the Twin Towers of the World Trade Center causing their collapse, one hit the Pentagon, and the fourth crashed in a Pennsylvania field after heroic passenger resistance.",
            "legacy": "The attacks triggered the US 'War on Terror', wars in Afghanistan and Iraq, sweeping global surveillance legislation (such as the Patriot Act), and profound geopolitical instability across the Middle East."
        },
        "wikiTitle": "September_11_attacks",
        "wikiUrl": "https://en.wikipedia.org/wiki/September_11_attacks"
    },
    {
        "id": "evt-2003-human-genome-project",
        "title": "Human Genome Project Completed",
        "year": 2003,
        "dateDisplay": "Apr 14, 2003 AD",
        "lat": 38.9897,
        "lng": -77.1007,
        "locationName": "Bethesda, Maryland, USA",
        "category": "science",
        "significance": 10,
        "summary": "International researchers successfully sequenced 99% of the human genome with 99.99% accuracy, unlocking the foundational code of human biology.",
        "deepDive": {
            "context": "Launched in 1990 as an international scientific collaboration, the Human Genome Project aimed to map and sequence all three billion DNA base pairs comprising human chromosomes.",
            "whatHappened": "Two competing entities—the public Human Genome Consortium and private Celera Genomics—jointly announced the near-complete sequencing of the human genome two years ahead of schedule.",
            "legacy": "This monumental achievement revolutionized medicine, enabling gene therapy, pharmacogenomics, evolutionary biology, and targeted treatments for hereditary diseases."
        },
        "wikiTitle": "Human_Genome_Project",
        "wikiUrl": "https://en.wikipedia.org/wiki/Human_Genome_Project"
    },
    {
        "id": "evt-2004-indian-ocean-tsunami",
        "title": "Indian Ocean Tsunami",
        "year": 2004,
        "dateDisplay": "Dec 26, 2004 AD",
        "lat": 3.3160,
        "lng": 95.8540,
        "locationName": "Sumatra, Indonesia",
        "category": "disaster",
        "significance": 10,
        "summary": "A massive undersea megathrust earthquake triggered colossal tsunamis across the Indian Ocean, killing over 225,000 people across 14 countries.",
        "deepDive": {
            "context": "Along the Sunda megathrust fault off the coast of Sumatra, tectonic stress accumulated over centuries until the overriding plate snapped upward with tremendous violence.",
            "whatHappened": "A magnitude 9.1–9.3 earthquake ruptured a 1,300 km fault line, sending towering walls of water surging into coastal communities across Indonesia, Thailand, Sri Lanka, and India with terrifying speed.",
            "legacy": "The catastrophe galvanized unprecedented international humanitarian aid and led directly to the installation of the Indian Ocean Tsunami Warning System."
        },
        "wikiTitle": "2004_Indian_Ocean_earthquake_and_tsunami",
        "wikiUrl": "https://en.wikipedia.org/wiki/2004_Indian_Ocean_earthquake_and_tsunami"
    },
    {
        "id": "evt-2008-global-financial-crisis",
        "title": "Global Financial Crisis",
        "year": 2008,
        "dateDisplay": "Sep 15, 2008 AD",
        "lat": 40.7074,
        "lng": -74.0113,
        "locationName": "New York City, USA",
        "category": "disaster",
        "significance": 10,
        "summary": "The collapse of Lehman Brothers triggered the worst global financial crisis since the Great Depression, requiring massive government bailouts.",
        "deepDive": {
            "context": "Decades of deregulation, predatory subprime mortgage lending, and complex unregulated financial derivatives created a massive housing bubble in the United States.",
            "whatHappened": "When the subprime mortgage market collapsed, investment banking giant Lehman Brothers filed for bankruptcy, freezing global credit markets and wiping out trillions in retirement wealth.",
            "legacy": "The crisis caused the Great Recession, sparked populist political movements worldwide, and led to sweeping financial regulatory overhauls like the Dodd-Frank Act."
        },
        "wikiTitle": "Financial_crisis_of_2007%E2%80%932008",
        "wikiUrl": "https://en.wikipedia.org/wiki/Financial_crisis_of_2007%E2%80%932008"
    },
    {
        "id": "evt-2011-arab-spring",
        "title": "Arab Spring Uprisings",
        "year": 2011,
        "dateDisplay": "Jan 14, 2011 AD",
        "lat": 36.8065,
        "lng": 10.1815,
        "locationName": "Tunis, Tunisia",
        "category": "politics",
        "significance": 10,
        "summary": "Protests sparked by the self-immolation of Mohamed Bouazizi swept across the Middle East, toppling long-standing dictators in Tunisia, Egypt, Libya, and Yemen.",
        "deepDive": {
            "context": "Deep frustration with authoritarian repression, high unemployment, corruption, and economic stagnation boiled over across the Arab world, galvanized by social media networks.",
            "whatHappened": "Following Tunisia's Jasmine Revolution which ousted Zine El Abidine Ben Ali, mass uprisings erupted in Tahrir Square in Cairo, ultimately toppling Hosni Mubarak and spreading across the region.",
            "legacy": "While initially inspiring democratic hopes, the Arab Spring resulted in protracted civil wars in Syria, Libya, and Yemen, and resurgent authoritarianism."
        },
        "wikiTitle": "Arab_Spring",
        "wikiUrl": "https://en.wikipedia.org/wiki/Arab_Spring"
    },
    {
        "id": "evt-2012-higgs-boson",
        "title": "Discovery of the Higgs Boson at CERN",
        "year": 2012,
        "dateDisplay": "Jul 4, 2012 AD",
        "lat": 46.2333,
        "lng": 6.0500,
        "locationName": "CERN, Geneva, Switzerland",
        "category": "science",
        "significance": 10,
        "summary": "CERN scientists announced the discovery of the Higgs Boson particle using the Large Hadron Collider, confirming the mechanism behind mass in particle physics.",
        "deepDive": {
            "context": "First theorized in 1964 by Peter Higgs, François Englert, and others, the Higgs boson was the final missing piece of the Standard Model of particle physics, explaining how elementary particles acquire mass.",
            "whatHappened": "Using the massive Large Hadron Collider (LHC) colliding protons at near-light speed, ATLAS and CMS experiment teams independently detected a new particle with a mass of roughly 125 GeV, matching theoretical predictions.",
            "legacy": "The discovery cemented the Standard Model of physics, validating our understanding of the fundamental forces governing the universe."
        },
        "wikiTitle": "Higgs_boson",
        "wikiUrl": "https://en.wikipedia.org/wiki/Higgs_boson"
    },
    {
        "id": "evt-2015-paris-climate-accord",
        "title": "Paris Climate Agreement Adopted",
        "year": 2015,
        "dateDisplay": "Dec 12, 2015 AD",
        "lat": 48.8566,
        "lng": 2.3522,
        "locationName": "Paris, France",
        "category": "politics",
        "significance": 10,
        "summary": "Representatives from 196 nations adopted the Paris Agreement, committing to legally binding efforts to limit global temperature increases.",
        "deepDive": {
            "context": "Facing escalating scientific warnings regarding catastrophic climate change, rising sea levels, and extreme weather events, global diplomats convened at COP21 in Paris to forge a universal climate treaty.",
            "whatHappened": "Following intense negotiations led by French Foreign Minister Laurent Fabius, 196 contracting parties agreed to pursue efforts to limit global warming to well below 2°C compared to pre-industrial levels.",
            "legacy": "The agreement established a landmark international framework for carbon emission reductions, green energy transitions, and climate accountability worldwide."
        },
        "wikiTitle": "Paris_Agreement",
        "wikiUrl": "https://en.wikipedia.org/wiki/Paris_Agreement"
    },
    {
        "id": "evt-2020-covid-19-pandemic",
        "title": "WHO Declares COVID-19 Global Pandemic",
        "year": 2020,
        "dateDisplay": "Mar 11, 2020 AD",
        "lat": 46.2044,
        "lng": 6.1432,
        "locationName": "Geneva, Switzerland",
        "category": "disaster",
        "significance": 10,
        "summary": "The World Health Organization officially declared the SARS-CoV-2 outbreak a global pandemic, triggering unprecedented worldwide lockdowns and economic disruption.",
        "deepDive": {
            "context": "Originating in Wuhan, China, in late 2019, the novel coronavirus spread rapidly across international borders via global travel, overwhelming healthcare systems from Italy to New York.",
            "whatHappened": "As infections surged exponentially worldwide, WHO Director-General Tedros Adhanom Ghebreyesus declared a global pandemic. Nations instituted strict lockdowns, border closures, and remote work, halting international travel.",
            "legacy": "The pandemic resulted in millions of deaths, accelerated mRNA vaccine technology breakthroughs, transformed modern work culture, and exposed deep global inequalities."
        },
        "wikiTitle": "COVID-19_pandemic",
        "wikiUrl": "https://en.wikipedia.org/wiki/COVID-19_pandemic"
    },
    {
        "id": "evt-2021-jwst-launch",
        "title": "Launch of James Webb Space Telescope",
        "year": 2021,
        "dateDisplay": "Dec 25, 2021 AD",
        "lat": 5.2355,
        "lng": -52.7680,
        "locationName": "Kourou, French Guiana",
        "category": "science",
        "significance": 10,
        "summary": "NASA successfully launched the James Webb Space Telescope aboard an Ariane 5 rocket, inaugurating a new era of infrared astronomy.",
        "deepDive": {
            "context": "Designed as the scientific successor to the Hubble Space Telescope, JWST was engineered to peer back 13.5 billion years to observe the very first galaxies formed after the Big Bang.",
            "whatHappened": "Lifted into space from Kourou, French Guiana, JWST journeyed one million miles to the Earth-Sun L2 Lagrange point, successfully unfurling its giant gold-coated beryllium mirror and tennis-court-sized sunshield.",
            "legacy": "JWST has revolutionized astrophysics, capturing breathtaking images of distant star nurseries, exoplanet atmospheres, and primeval cosmic dawn galaxies."
        },
        "wikiTitle": "James_Webb_Space_Telescope",
        "wikiUrl": "https://en.wikipedia.org/wiki/James_Webb_Space_Telescope"
    },
    {
        "id": "evt-2022-fusion-ignition",
        "title": "Nuclear Fusion Ignition Breakthrough",
        "year": 2022,
        "dateDisplay": "Dec 5, 2022 AD",
        "lat": 37.6875,
        "lng": -121.7085,
        "locationName": "Livermore, California, USA",
        "category": "science",
        "significance": 10,
        "summary": "Scientists at Lawrence Livermore National Laboratory achieved net energy gain via inertial confinement fusion, marking a holy grail moment for clean energy.",
        "deepDive": {
            "context": "Nuclear fusion—the power source of the Sun—promises limitless, clean, zero-carbon energy without radioactive waste, but replicating it on Earth has challenged physicists for over 70 years.",
            "whatHappened": "Using 192 high-power laser beams focused on a tiny deuterium-tritium fuel capsule, researchers at the National Ignition Facility delivered 2.05 megajoules of energy, producing 3.15 megajoules of fusion energy output—the first controlled net energy gain.",
            "legacy": "This milestone represents a monumental stepping stone toward commercial fusion power plants capable of solving global climate and energy crises."
        },
        "wikiTitle": "Inertial_confinement_fusion",
        "wikiUrl": "https://en.wikipedia.org/wiki/Inertial_confinement_fusion"
    }
]

# Write to enriched_modern.json and validate
output_path = "/home/antigravity/chronocodex/public/data/enriched_modern.json"
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(events, f, indent=2, ensure_ascii=False)

print(f"Successfully generated {len(events)} events to {output_path}")

# Validation checks
assert 60 <= len(events) <= 75, f"Event count {len(events)} out of range 60..75"
categories = {"conflict", "politics", "science", "culture", "exploration", "disaster"}
counts_by_cat = {c: 0 for c in categories}
counts_by_era = {
    "1751-1800": 0,
    "1801-1850": 0,
    "1851-1900": 0,
    "1901-1945": 0,
    "1946-1990": 0,
    "1991-2026": 0
}

for e in events:
    assert 1751 <= e["year"] <= 2026, f"Year {e['year']} out of range 1751..2026"
    assert -85 <= e["lat"] <= 85, f"Lat {e['lat']} out of range"
    assert -180 <= e["lng"] <= 180, f"Lng {e['lng']} out of range"
    assert e["category"] in categories, f"Invalid category {e['category']}"
    counts_by_cat[e["category"]] += 1
    
    y = e["year"]
    if 1751 <= y <= 1800: counts_by_era["1751-1800"] += 1
    elif 1801 <= y <= 1850: counts_by_era["1801-1850"] += 1
    elif 1851 <= y <= 1900: counts_by_era["1851-1900"] += 1
    elif 1901 <= y <= 1945: counts_by_era["1901-1945"] += 1
    elif 1946 <= y <= 1990: counts_by_era["1946-1990"] += 1
    elif 1991 <= y <= 2026: counts_by_era["1991-2026"] += 1

print("\n--- Validation Statistics ---")
print("Total Events:", len(events))
print("\nCounts by Category:")
for c, cnt in counts_by_cat.items():
    print(f"  {c}: {cnt}")
print("\nCounts by Era:")
for era, cnt in counts_by_era.items():
    print(f"  {era}: {cnt}")
