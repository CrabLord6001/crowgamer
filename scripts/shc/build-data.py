"""Writes src/data/shc-*.json. Every fact below is transcribed from the source
named in its `src` key; see SOURCES. Run: python3 scripts/shc/build-data.py"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parents[2] / 'src' / 'data'

SOURCES = {
    'handbook': {'label': 'Steam guide', 'title': "Crusader's Handbook (Dmitry Light, updated Oct 15, 2025)",
                 'url': 'https://steamcommunity.com/sharedfiles/filedetails/?id=3542689162'},
    'wiki': {'label': 'Wiki', 'title': 'Stronghold Wiki (Fandom)', 'url': 'https://stronghold.fandom.com/wiki/Stronghold_Crusader_-_Units'},
    'thegamer': {'label': 'TheGamer', 'title': 'Complete Guide To Combat Units (Matt Arnold, Jul 19, 2025)',
                 'url': 'https://www.thegamer.com/stronghold-crusader-definitive-edition-combat-unit-guide/'},
    'preview': {'label': 'Steam thread', 'title': 'Meet all the new units (community thread, Jan 22, 2025, pre-release)',
                'url': 'https://steamcommunity.com/app/3024040/discussions/0/597390631228170411'},
    'firefly': {'label': 'Firefly', 'title': 'What is new in Stronghold Crusader: Definitive Edition? (Firefly help center)',
                'url': 'https://firefly-studios.helpshift.com/hc/en/18-stronghold-crusader-definitive-edition/faq/595-what-is-new-in-stronghold-crusader-definitive-edition-1738604932/'},
    'steam': {'label': 'Steam', 'title': 'Steam store page', 'url': 'https://store.steampowered.com/app/3024040/'},
    'worthplaying': {'label': 'Worthplaying', 'title': 'Details Its New Units And AI Characters (May 1, 2025)',
                     'url': 'https://www.worthplaying.com/article/2025/5/1/news/145990-stronghold-crusader-definitive-edition-details-its-new-units-and-ai-characters-trailer/'},
    'heavenhp': {'label': 'HP table', 'title': 'Unit Health Table (sethyboy, Stronghold Heaven, Feb 17, 2009; read from Crusader Extreme game memory)',
                 'url': 'https://stronghold.heavengames.com/downloads/showfile.php?fileid=5681'},
    'heaven': {'label': 'Stronghold Heaven', 'title': 'Skirmish Trail Walkthroughs', 'url': 'https://stronghold.heavengames.com/sc/dl/walkthrus/'},
    'speedrun': {'label': 'speedrun.com', 'title': 'Stronghold Crusader: The Definitive Edition levels', 'url': 'https://www.speedrun.com/Stronghold_Crusader_The_Definitive_Edition/levels'},
    'wikitrail': {'label': 'Wiki', 'title': 'Stronghold Crusader - Skirmish Walkthroughs', 'url': 'https://stronghold.fandom.com/wiki/Stronghold_Crusader_-_Skirmish_Walkthroughs'},
}

def wiki(page):
    return 'https://stronghold.fandom.com/wiki/' + page.replace(' ', '_')

# ---------------------------------------------------------------- units
# Ratings: melee/ranged/defense/speed/ladders/moat/gold from the handbook's
# "Detailed Units Characteristics" tables. Equipment from the wiki infobox
# (European units) and TheGamer. `conflicts` lists every disagreement found.
U = []
def unit(name, at, gold, equip, melee, ranged, defense, speed, ladders, moat, wikipage=None, conflicts=(), note=None):
    U.append(dict(name=name, at=at, gold=gold, equipment=equip, melee=melee, ranged=ranged, defense=defense,
                  speed=speed, ladders=ladders, moat=moat, note=note,
                  links=[{'label': 'Wiki', 'url': wiki(wikipage)}] if wikipage else [],
                  conflicts=list(conflicts)))

B, M, S, R, G = 'Barracks', 'Mercenary Post', 'Bedouin Stockade', 'Cathedral / Grand Mosque', "Engineer's Guild"
unit('Archer', B, 12, 'Bow', 'Low', 'Medium', 'Low', 'High', True, True, 'Archer/Stronghold Crusader')
unit('Spearman', B, 8, 'Spear', 'Medium', None, 'Low', 'Medium', True, True, 'Spearman/Stronghold Crusader',
     ['Wiki rates spearman damage Low; the Steam guide rates melee Medium.'])
unit('Maceman', B, 20, 'Mace, leather armor', 'High', None, 'Medium', 'Medium', True, True, 'Maceman/Stronghold Crusader',
     ['Speed: the Steam guide says Medium; the wiki says Very fast and TheGamer calls macemen extremely fast.'])
unit('Crossbowman', B, 20, 'Crossbow, leather armor', 'Low', 'Best', 'Medium', 'Slow', False, False, 'Crossbowman/Stronghold Crusader')
unit('Pikeman', B, 20, 'Pike, metal armor', 'Medium', None, 'High', 'Slow', False, True, 'Pikeman/Stronghold Crusader',
     ['Wiki rates pikeman damage Low; the Steam guide rates melee Medium.'])
unit('Swordsman', B, 40, 'Sword, metal armor', 'Best', None, 'Best', 'Lowest', False, False, 'Swordsman/Stronghold Crusader')
unit('Knight', B, 40, 'Sword, metal armor, horse', 'Best', None, 'High', 'Best', False, False, 'Knight/Stronghold Crusader')
unit('Arabian Bowman', M, 75, None, 'Low', 'High+', 'Low', 'High', False, False, 'Arabian bowman/Stronghold Crusader')
unit('Slave', M, 5, None, 'Extremely low', None, 'Extremely low', 'High', False, True, 'Slave/Stronghold Crusader')
unit('Slinger', M, 12, None, 'Very low', 'Low, close range', 'Very low', 'Medium', False, False, 'Slinger',
     ['Speed: the Steam guide says Medium; the wiki says Fast.'])
unit('Assassin', M, 60, None, 'Medium', None, 'Medium', 'Medium', True, False, 'Assassin/Stronghold Crusader 1 & 2',
     ['Speed: the Steam guide says Medium; the wiki says Fast.', 'Wiki rates assassin damage High; the Steam guide rates melee Medium.'],
     note='Climbs walls without ladders; hidden while no enemy is near and it is not attacking.')
unit('Horse Archer', M, 80, None, 'Low', 'High, fires on the move', 'Low', 'Best', False, False, 'Horse archer/Stronghold Crusader')
unit('Arabian Swordsman', M, 80, None, 'High', None, 'High', 'Low', False, False, 'Arabian swordsman/Stronghold Crusader')
unit('Fire Thrower', M, 100, None, 'Low', 'Fire, close range', 'Low', 'Low', False, False, 'Fire thrower/Stronghold Crusader')
pre = 'Pre-release Steam thread (Jan 2025) rates '
unit('Skirmisher', S, 25, None, 'Medium', 'Low, close range', 'Medium', 'High', True, True, None,
     [pre + 'speed moderate and armor low.'])
unit('Sapper', S, 50, None, 'Low (high vs buildings)', None, 'Medium (high vs fire and traps)', 'Medium', False, True)
unit('Camel Lancer', S, 40, None, 'Medium', None, 'Medium', 'Best', False, False, None, [pre + 'speed very fast.'])
unit('Heavy Camel', S, 100, None, 'High', 'High+', 'High', 'High', False, False, None,
     note='Needs two peasants to recruit, per the Steam guide.')
unit('Demolisher', S, 80, None, 'Medium (best vs buildings)', None, 'High (best vs fire, traps, arrows)', 'Low', False, True, None,
     [pre + 'hit points and armor mid.'], note='Carries a shield with its own health pool.')
unit('Eunuch', S, 100, None, 'Best, hits an area', None, 'Medium', 'Lowest', False, True, None,
     [pre + 'hit points and armor high.'])
unit('Healer', S, 100, None, None, None, 'Very low', 'High', False, False, None,
     [pre + 'speed slow.'], note='Heals other units, not itself.')
unit('Ambusher', S, 130, None, 'Very low', 'Fire, close range', 'Low (hidden while standing still)', 'Low', False, False, None,
     [pre + 'armor mid and speed moderate.'])
unit('Black Monk', R, 10, None, 'Medium', None, 'Low+', 'Low', False, False, 'Monk')
unit('Temple Guard', R, 10, None, 'Medium', None, 'Low+', 'Low', False, False)
unit('Tunneler', G, 30, None, 'Medium', None, 'Very low', 'High', False, False, 'Tunneler',
     note='Collapses walls and small towers; square and round towers cannot be undermined, per the Steam guide.')
unit('Engineer', G, 30, None, None, None, 'Very low', 'Medium', False, True, "Engineer's Guild/Stronghold Crusader",
     note='Crews siege engines and pours boiling oil.')
unit('Ladderman', G, 4, None, None, None, 'Very low', 'High', False, False, 'Ladderman/Stronghold Crusader',
     ['Cost: the wiki and TheGamer give 4 gold; the Steam guide table gives 30 but its own text calls laddermen cheaper than slaves (5).'])

# Hit points and damage taken per hit from archers and crossbowmen, from the
# Heaven "Unit Health Table" (Crusader Extreme, 2009). Not verified for the
# Definitive Edition. Arabian bowmen and horse archers hit like the table's
# "arab archer". Hits to kill = ceil(HP / damage per hit).
HP = {  # name: (hp, from archer, from crossbow)
    'Swordsman': (25000, 150, 2200), 'Arabian Swordsman': (20000, 300, 8000), 'Archer': (10000, 2000, 15000),
    'Assassin': (15000, 1500, 8000), 'Slinger': (9000, 4000, 8000), 'Slave': (6000, 7000, 6000),
    'Fire Thrower': (7000, 1250, 8000), 'Spearman': (10000, 3325, 15000), 'Horse Archer': (10000, 1250, 8000),
    'Arabian Bowman': (12000, 2000, 10000), 'Maceman': (15000, 1000, 5000), 'Crossbowman': (15000, 1500, 5000),
    'Knight': (20000, 150, 2500), 'Pikeman': (50000, 1000, 3000), 'Ladderman': (5000, 1000, 2500),
    'Engineer': (5000, 2000, 10000), 'Tunneler': (10000, 5000, 15000),
    'Battering Ram': (150000, 1500, 4000), 'Portable Shield': (10000, 25, 75), 'Trebuchet': (12000, 100, 500),
    'Siege Tower': (240000, 1500, 4000), 'Catapult': (10000, 150, 750), 'Fire Ballista': (10000, 250, 250),
}
def hits(name):
    if name not in HP: return dict(hp=None, arrows=None, bolts=None)
    h, a, x = HP[name]
    return dict(hp=h, arrows=-(-h // a), bolts=-(-h // x))
for u in U: u.update(hits(u['name']))

SIEGE = [  # TheGamer, siege table. Crew counts as TheGamer states them.
    dict(name='Ballista', gold=50, crew='2 engineers, on a square or round tower', role='Long-range bolts that break siege engines and armored units'),
    dict(name='Mangonel', gold=50, crew='2 engineers, on a square or round tower', role='Wide, inaccurate area attack'),
    dict(name='Catapult', gold=150, crew='2 engineers', role='Slow to fire, heavy damage'),
    dict(name='Trebuchet', gold=150, crew='3 engineers', role='Cannot move; longest range'),
    dict(name='Fire Ballista', gold=150, crew='2 engineers', role='Mobile ballista that starts fires'),
    dict(name='Battering Ram', gold=150, crew=None, role='Heavy damage to walls, gates and towers'),
    dict(name='Siege Tower', gold=150, crew='4 engineers', role='Docks on a wall so infantry can climb it'),
    dict(name='Portable Shield', gold=5, crew=None, role='Absorbs arrows for units behind it'),
]

for e in SIEGE: e.update(hits(e['name']))

# ---------------------------------------------------------------- lords
L = []
def lord(name, page, added, difficulty, melee, ranged, siege, style, extra=None, conflicts=()):
    links = [{'label': 'Wiki', 'url': wiki(page)}]
    if extra: links.append(extra)
    L.append(dict(name=name, added=added, difficulty=difficulty, melee=melee, ranged=ranged, siege=siege,
                  style=style, links=links, conflicts=list(conflicts)))

O, DE = 'Original', 'Definitive Edition'
lord('The Rat', 'The Rat', O, 'Very easy', ['Spearmen'], ['Archers'], [], 'Weak economy and haphazard castles; tries to swamp you early.')
lord('The Snake', 'The Snake', O, 'Easy', ['Spearmen', 'Slaves'], ['Archers', 'Slingers', 'Arabian bowmen'], ['Catapults', 'Laddermen'], 'Greedy and deceitful; fields cheap, light armies.')
lord('The Pig', 'The Pig', O, 'Medium', ['Macemen'], ['Crossbowmen'], ['Catapults', 'Battering rams'], 'Brute force and fast units; predictable but hits hard.')
lord('The Wolf', 'The Wolf', O, 'Very hard', ['Pikemen', 'Swordsmen'], ['Archers', 'Crossbowmen', 'Arabian bowmen', 'Horse archers'], ['Mangonels', 'Ballistae', 'Fire ballistae', 'Catapults', 'Trebuchets', 'Mantlets'], 'Strong castles; heaviest units backed by siege engines.')
lord('Saladin', 'Saladin', O, 'Very hard', ['Arabian swordsmen', 'Assassins', 'Slaves'], ['Arabian bowmen', 'Horse archers', 'Fire throwers'], ['Catapults', 'Fire ballistae', 'Mangonels', 'Ballistae'], 'Best desert economy; patient, attacks from strength.')
lord('The Caliph', 'The Caliph', O, 'Medium', ['Slaves', 'Arabian swordsmen'], ['Arabian bowmen', 'Horse archers', 'Fire throwers'], ['Fire ballistae', 'Catapults'], 'Defends with pitch and traps; sends slaves to burn your farms.')
lord('The Sultan', 'The Sultan', O, 'Very easy', ['Arabian swordsmen'], ['Arabian bowmen', 'Fire throwers', 'Slingers'], [], 'Prefers feasting to war; loyal troops, weak military sense.')
lord('Richard the Lionheart', 'Richard The Lionheart', O, 'Medium to hard', ['Swordsmen', 'Pikemen', 'Tunnelers'], ['Archers'], ['Mangonels', 'Ballistae', 'Catapults', 'Trebuchets', 'Battering rams', 'Siege towers'], 'Fair economy, excellent at sieges.')
lord('Emperor Frederick', 'Emperor Frederick', O, 'Hard', ['Swordsmen', 'Knights'], ['Archers', 'Crossbowmen'], ['Mangonels', 'Catapults', 'Trebuchets'], 'All-round strategist; builds slowly and attacks rarely.')
lord('King Philip', 'King Philip', O, 'Medium', ['Knights', 'Spearmen'], ['Archers'], ['Catapults'], 'Leans on knights, often to his cost.')
lord('The Wazir', 'The Wazir', O, 'Hard', ['Slaves', 'Arabian swordsmen'], ['Arabian bowmen', 'Horse archers', 'Fire throwers'], ['Trebuchets', 'Fire ballistae'], 'Works his people hard; a generous ally with wood, stone and bread.')
lord('The Emir', 'The Emir', O, 'Hard', ['Arabian swordsmen'], ['Archers', 'Arabian bowmen', 'Horse archers'], ['Mangonels', 'Catapults', 'Fire ballistae'], 'Large, productive economy that pays for wave after wave.')
lord('The Nizar', 'The Nizar', O, 'Medium to hard', ['Assassins', 'Slaves'], ['Arabian bowmen'], ['Fire ballistae'], 'Builds around assassins.')
lord('The Sheriff', 'The Sheriff', O, 'Medium', ['Macemen', 'Assassins', 'Slaves'], ['Crossbowmen', 'Fire throwers'], ['Catapults', 'Fire ballistae'], 'Heavy taxes and underhanded tactics.')
lord('The Marshal', 'The Marshal', O, 'Medium', ['Swordsmen', 'Knights'], ['Archers'], ['Catapults', 'Trebuchets'], 'Weak at first; a threat later if he has iron nearby.')
lord('The Abbot', 'The Abbot', O, 'Medium', ['Monks'], ['Archers'], ['Catapults'], 'Masses monks to pull down walls.')
wp = {'label': 'Worthplaying', 'url': SOURCES['worthplaying']['url']}
lord('The Sentinel', 'The Sentinel', DE, 'Medium', ['Macemen', 'Pikemen', 'Demolishers'], ['Crossbowmen'], ['Ballistae', 'Catapults', 'Portable shields'], 'Templar who pairs crossbows with macemen and demolishers.', wp)
lord('The Kāhinah', 'The Kāhinah', DE, 'Medium', ['Eunuchs', 'Heavy camels'], [], [], 'Desert priestess with a balanced Bedouin army.', wp,
     ['Troops and difficulty come from Worthplaying; the wiki page lists none yet.'])
unsure = 'Firefly counts four new lords at launch (20 in all); the wiki lists five non-DLC Definitive Edition lords. Sources here do not settle which of the Jewel, the Nomad and the Crocodile arrived later.'
lord('The Jewel', 'The Jewel', DE, 'Medium', ['Pikemen', 'Swordsmen', 'Knights'], ['Crossbowmen'], ['Catapults'], "Sir Longarm's niece; knights raid your economy.", None, [unsure])
lord('The Nomad', 'The Nomad', DE, 'Medium', ['Skirmishers', 'Sappers', 'Camel lancers'], ['Skirmishers'], [], 'Fast, frequent early attacks.', None, [unsure])
lord('The Crocodile', 'The Crocodile', DE, None, [], [], [], 'Marsh lord who waits, then raids when you are weak.', None, [unsure])
dlc = lambda n: f'DLC: {n}'
lord('The Canary', 'The Canary', dlc('The Canary & The Trader'), None, [], [], [], "The Rat's half-sister.")
lord('The Trader', 'The Trader', dlc('The Canary & The Trader'), None, ['Arabian swordsmen', 'Slaves', 'Heavy camels'], ['Arabian bowmen', 'Slingers', 'Skirmishers'], ['Ballistae'], 'Profit-driven; harasses with slingers, skirmishers and heavy camels.',
     None, ['Troops are read from the wiki strategy text, not its infobox.'])
lord('The Sergeant', 'The Sergeant', dlc('The Sergeant & The Lioness'), None, [], [], [], 'Veteran campaigner who runs his castle like a camp.')
lord('The Lioness', 'The Lioness', dlc('The Sergeant & The Lioness'), None, ['Spearmen', 'Macemen'], ['Crossbowmen'], ['Catapults'], 'Bandit queen of the deep sands.',
     None, ["The wiki's troop list for the Lioness is identical to Bullseye's and may be a copy error."])
lord('Baldwin', 'Baldwin', dlc('Baldwin & Bullseye'), None, ['Swordsmen', 'Arabian swordsmen', 'Pikemen', 'Knights', 'Demolishers'], ['Archers', 'Crossbowmen', 'Arabian bowmen', 'Horse archers'], ['Catapults', 'Battering rams'], 'The Leper King; mixes European and Arabian troops.')
lord('Bullseye', 'Bullseye', dlc('Baldwin & Bullseye'), 'Medium', ['Spearmen', 'Macemen'], ['Crossbowmen'], ['Catapults'], 'Crossbow-heavy; attacks like the Pig but weaker.')
lord('The Surgeon', 'The Surgeon', dlc('The Surgeon and Baibars'), None, [], [], [], 'Defensive; strong economy, slow to provoke.')
lord('Baibars', 'Baibars', dlc('The Surgeon and Baibars'), None, [], [], [], 'Former slave turned sultan; ruthless and efficient.')

# ---------------------------------------------------------------- trail
# Setups are from the Stronghold Heaven walkthrough for each mission (written
# for the 2002 game). fileid -> https://stronghold.heavengames.com/downloads/showfile.php?fileid=N
T = [
 (1,'Arrival',1322,[],['Sultan Abdul'],'4,000 vs 2,000'),
 (2,'Setting Out',1337,[],["Caliph 'The Scorpion'"],'2,000 vs 2,000'),
 (3,'This Dusty Land',1354,['Richard I'],["Caliph 'The Scorpion'","Caliph 'The Jackal'"],'10,000 each'),
 (4,'An Old Friend',1357,[],['Pig, Duc Truffe'],'2,000 vs 4,000'),
 (5,'The Arabian Adventure',1396,[],['Snake, Duc Beauregard','Snake, Doubletongue','Snake, Duke Vipertooth'],'2,000 vs 4,000'),
 (6,'The Endless Desert',1397,['Richard I'],['Wolf, Duc Volpe'],'10,000 each'),
 (7,'Greek Fire',1410,[],["Caliph 'The Scorpion'","Caliph 'The Jackal'"],'2,000 vs 4,000'),
 (8,'Sands of Time',1411,[],['Rat, Duc de Puce',"Rat 'The Weasel'","Rat 'The Ferret'","Rat 'The Stoat'"],'4,000 vs 2,000'),
 (9,'The Oasis',1448,[],["Saladin 'The Wise'"],'2,000 vs 2,000'),
 (10,'Land of Palms',1451,['Rat, Duc de Puce'],["Saladin 'The Wise'",'Sultan Abdul'],'10,000 each'),
 (11,'Rocky Valley',1477,[],['Pig, Duc Truffe','Pig, Duke of Pigsbury',"Pig 'The Hog'"],'4,000 vs 2,000'),
 (12,'The Creek',2018,[],['Richard I'],'10,000 each'),
 (13,'Heat of the Desert',2019,[],["Caliph 'The Scorpion'","Caliph 'The Jackal'"],'4,000 vs 2,000'),
 (14,'Land of the Arab',2020,['The Pig'],["Saladin 'The Wise'","Caliph 'The Scorpion'",'Sultan Abdul'],'2,000 each'),
 (15,'Lions Mane',2021,[],['Richard the Lionheart'],'2,000 vs 4,000'),
 (16,'The Desert Hunters',2022,[],["Saladin 'The Wise'","Saladin 'The Just'"],'2,000 vs 4,000'),
 (17,'Realm of the Camels',2023,[],['Sultan Abdul','Sultan Ahmed','Sultan Mustapha'],'2,000 vs 8,000'),
 (18,'A Barren Land',2024,[],['Snake, Duc Beauregard','Snake, Duc Vipertooth','Snake, Earl Doubletongue','Snake, Earl Poisonberry','Snake, Lord Python'],'4,000 vs 2,000'),
 (19,'A Date with History',2026,[],['Wolf'],'Wolf starts with 40,000'),
 (20,'The Saracen',2027,['Richard the Lionheart'],["Caliph 'The Scorpion'","Caliph 'The Jackal'","Caliph 'The Camel'"],'2,000 vs 8,000'),
 (21,'The Desert Wind',2028,[],['Rat, Duc de Puce','Pig, Duke Truffe','Pig, Duke of Pigsbury',"Pig 'Boar'",'Richard the Lionheart'],'2,000 each'),
 (22,'Red Beak',2029,[],["Caliph 'The Scorpion'"],'2,000 vs 8,000'),
 (23,'Flatland',2030,[],['Rat, Duc de Puce',"Rat 'The Marten'","Rat 'The Weasel'","Rat 'The Ferret'",'Rat, Duc Camembert'],'2,000 vs 4,000'),
 (24,'Death in the Dunes',2031,[],['Four Sultans'],'Deathmatch'),
 (25,'The Forgotten',2032,[],['Rat, Duc de Puce','Snake, Duc Beauregard','Pig, Duc Truffe','Wolf, Duc Volpe'],'2,000 vs 4,000'),
 (26,'Vultures Claw',2033,['Snake, Duc Beauregard'],["Caliph 'The Scorpion'","Caliph 'The Jackal'",'Sultan Abdul'],'3,000 vs 40,000'),
 (27,'Arabian Knights',2034,['Snake, Duc Beauregard','Pig, Duc Truffe'],['Sultan Abdul',"Saladin 'The Wise'"],'2,000 vs 8,000'),
 (28,'A Place of Rest',2035,[],['Pig, Duke of Pigsbury','Pig, Duc Truffe'],'2,000 vs 8,000'),
 (29,'Rivers of Blood',2036,[],['Sultan Abdul','Rat, Duc de Puce',"Rat 'The Marten'","Rat 'The Weasel'","Rat 'The Ferret'"],'Deathmatch, 10,000 each'),
 (30,'Eye of the Camel',2037,['Richard the Lionheart'],["Saladin 'The Wise'",'Sultan Abdul'],'2,000 vs 8,000'),
 (31,'Warning Drums',2038,[],['Wolf, Duc Volpe','Wolf, Lord Fairfang','Wolf, Lord Lupus'],'Deathmatch'),
 (32,'The Plains of Atum',2039,[],['Five lords'],'2,000 vs 8,000'),
 (33,'Misty River',2040,[],['Richard I','Richard II'],'2,000 vs 8,000'),
 (34,'The Coconut Grove',2041,[],["Caliph 'The Scorpion'",'Snake, Duc Beauregard','Rat, Duc de Puce','Sultan Abdul','Pig, Duc Truffe'],'3,000 vs 40,000'),
 (35,'Moonlight Pass',2042,[],['Wolf, Duc Volpe','Wolf, Lord Fairfang'],'7,000 vs 20,000'),
 (36,'The Descent',2043,['The Pig'],['Two Snakes','Two Lionhearts'],'2,000 vs 4,000'),
 (37,'Inferno',2044,[],["Caliph 'The Scorpion'","Caliph 'The Jackal'","Caliph 'The Camel'"],'10,000 each'),
 (38,'The Assassins',2045,[],['Sultans only'],'7,000 vs 20,000'),
 (39,'Red Skies',2046,[],['Richard I','Richard II','Wolf, Duc Volpe'],'3,000 vs 40,000'),
 (40,'The Dunes',2047,['Richard the Lionheart'],['Four Pigs'],'4,000 vs 2,000'),
 (41,'Thunder Hill',2048,[],['Richard the Lionheart',"Caliph 'The Scorpion'","Caliph 'The Jackal'"],'3,000 vs 40,000'),
 (42,'Hope Valley',2049,["Saladin 'The Wise'"],['Richard I','Richard II','Richard III'],'2,000 vs 8,000'),
 (43,'The Desert Warriors',2050,[],['Seven Rats'],'10,000 each'),
 (44,'A Plague of Sand',2051,[],['Two Pigs','Two Snakes','Two Rats'],'4,000 vs 2,000'),
 (45,'Sandstorm',2052,[],['Sultan Abdul','Sultan Ahmed','Sultan Mustapha','Sultan Hashim'],'3,000 vs 40,000'),
 (46,'Nightmare',2053,[],['The Sultan','The Rat','The Snake','The Pig','Saladin','Richard I'],'2,000 each'),
 (47,'The Lost Sea',2054,['Richard the Lionheart'],['Sultan Abdul','Sultan Ahmed',"Saladin 'The Wise'","Saladin 'The Just'"],'3,000 vs 40,000'),
 (48,'Hades',2055,[],['Richard II','Richard I','The Caliph','The Pig'],'10,000 each'),
 (49,'The Mother of All Wars',2056,["Caliph 'The Scorpion'",'Sultan Abdul'],['Richard I','Richard II','Richard III','Pig, Duke Truffe','Pig, Duke of Pigsbury'],'3,000 vs 40,000'),
 (50,'Final Victory',2057,[],[],None),
]
TRAIL_CONFLICTS = {
 20: 'Name: speedrun.com and Stronghold Heaven say "The Saracen"; the wiki says "The Saracens".',
 27: 'Name: the wiki and Stronghold Heaven say "Arabian Knights"; speedrun.com lists "Arabian Nights".',
 29: "The walkthrough's opponent list has no Pig, but its text mentions one.",
 21: 'The walkthrough lists Richard the Lionheart among the five adversaries without saying whether he is an enemy or an ally.',
}
VIDEOS = {1: '7jUj2KZQJyo', 2: 'Ye-WkBoBqJA', 3: 'g3SarvyICKc', 4: 'nh2FHWPoIkc', 5: '0mbdZA7tIEI'}

missions = []
for n, name, fid, allies, enemies, gold in T:
    missions.append(dict(n=n, name=name, allies=allies, enemies=enemies, gold=gold,
        walkthrough=f'https://stronghold.heavengames.com/downloads/showfile.php?fileid={fid}',
        video=VIDEOS.get(n), conflict=TRAIL_CONFLICTS.get(n)))

(OUT / 'shc-units.json').write_text(json.dumps({'sources': SOURCES, 'units': U, 'siege': SIEGE}, indent=2, ensure_ascii=False) + '\n')
(OUT / 'shc-lords.json').write_text(json.dumps({'lords': L}, indent=2, ensure_ascii=False) + '\n')
(OUT / 'shc-trail.json').write_text(json.dumps({'missions': missions}, indent=2, ensure_ascii=False) + '\n')
print(len(U), 'units', len(SIEGE), 'siege', len(L), 'lords', len(missions), 'missions')
