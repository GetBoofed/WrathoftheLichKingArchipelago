SECTIONS = {
    "Utgarde Keep": [1, 16],
    "The Nexus": [2, 17, 18, 19],
    "Azjol-Nerub": [3, 20, 21, 22],
    "Ahn'Kahet": [4, 23, 24, 25],
    "Drak'Tharon Keep": [5, 26, 27, 28],
    "Violet Hold": [6, 29, 30, 31, 32],
    "Gundrak": [7, 33, 34, 35, 36],
    "Halls of Stone": [8, 37, 38, 39],
    "Halls of Lightning": [12, 40, 41, 42],
    "The Culling of Stratholme": [9, 43, 44],
    "Utgarde Pinnacle": [11, 45, 46, 47, 48],
    "The Oculus": [10, 49, 50, 51, 52, 53],
    "Trial of the Champion": [14, 54, 55, 56],
    "Forge of Souls": [13, 57, 58],
    "Pit of Saron": [15, 59, 60],
    "Halls of Reflection": [100, 101],
}

ACHIEVEMENT_ID_TO_LOCATION_ID : dict[int,list[int]] = {
    #LOCATION_NAME_TO_ID in locations.py
    #Dungeon and completion locations
    489     :[1,61],    #Utgarde Keep
    490     :[2,62],    #Nexus
    491     :[3,63],    #Azjol-Nerub
    492     :[4,64],    #Ahn'Kahet
    493     :[5,65],    #Drak'Tharon
    494     :[6,66],    #Violet Hold
    495     :[7,67],    #Gundrak
    496     :[8,68],    #Halls of Stone
    500     :[9,69],    #Culling of Stratholme
    498     :[10,70],   #Occulus
    499     :[11,71],   #Utarde Pinnacle
    497     :[12,72],   #Halls of Lightning
    4519    :[13,73],   #Forge of Souls
    4297    :[14,74],   #Trial of the Champion - Horde
    4298    :[14,74],   #Trial of the Champion - Alliance
    4520    :[15,75],   #Pit of Saron
    4521    :[100,76],  #Halls of Reflection
    #hard_mode achievements
    #Utgarde Keep
    1919    :[16],      #On The Rocks
    #Nexus
    2150    :[17],      #Split Personality
    2036    :[18],      #Intense Cold
    2037    :[19],      #Chaos Theory
    #Azjol-Nerub
    1296    :[20],      #Watch Him Die
    1297    :[21],      #Hadronox Denied
    1860    :[22],      #Gotta Go!
    #Ahn'Kahet
    1862    :[23],      #Volazj's Quick Demise
    2038    :[24],      #Respect Your Elders
    2056    :[25],      #Volunteer Work
    #Drak'Tharon
    2151    :[26],      #Consumption Junction
    2039    :[27],      #Better Off Dred
    2057    :[28],      #Oh Novos!
    #Violet Hold
    1816    :[29],      #Defenseless
    1865    :[30],      #Lockdown
    2041    :[31],      #Dehydration
    2153    :[32],      #A Void Dance
    #Gundrak
    1864    :[33],      #What the Eck?
    2152    :[34],      #Share The Love
    2040    :[35],      #Less-rabi
    2058    :[36],      #Snakes. Why'd It Have To Be Snakes?
    #Halls of Stone
    1866    :[37],      #Good Grief
    2155    :[38],      #Abuse the Ooze
    2154    :[39],      #Brann Spankin' New
    #Halls of Lightning
    1867    :[40],      #Timely Death
    1834    :[41],      #Lightning Struck
    2042    :[42],      #Shatter Resistant
    #Culling of Startholme
    1817    :[43],      #The Culling of Time
    1872    :[44],      #Zombiefest!
    #Utgarde Pinnacle
    2043    :[45],      #The Incredible Hulk
    1873    :[46],      #Lodi Dodi We Loves the Skadi
    2156    :[47],      #My Girl Loves to Skadi All the Time
    2157    :[48],      #King's Bane
    #Occulus
    1871    :[49],      #Experienced Drake Rider
    1868    :[50],      #Make It Count
    2044    :[51],      #Ruby Void
    2045    :[52],      #Emerald Void
    2046    :[53],      #Amber Void
    #Trial of the Champion
    3802    :[54],      #Argent Confessor - may remove, this is a pain in the ass
    3803    :[55],      #The Faceroller
    3804    :[56],      #I've Had Worse
    #Forge of Souls
    4522    :[57],      #Soul Power
    4523    :[58],      #Three Faced
    #Pit of Saron
    4524    :[59],      #Doesn't Go to Eleven
    4525    :[60],      #Don't Look Up
    #Halls of Reflection
    4526    :[101],     #We're not Retreating; We're Advancing in a Different Direction.
}

# This overrights one of the Trial of the Champion entries but its only used for the
# buttons in the client so its fine for now. When game connection is implemented,
# use only achievement id's directly against the above table to avoid this issue.
location_id_to_achievement_id: dict[int,int] = {}
for ach_id, loc_ids in ACHIEVEMENT_ID_TO_LOCATION_ID.items():
    for loc_id in loc_ids:
        location_id_to_achievement_id[loc_id] = ach_id

DEATHLINK_MESSAGES: list[str] = [
    "{}'s corpse shall make a fine undead.",
    "The cold did bother {} anyway.",
    "{} died to the easiest boss.",
    "{} did that one on purpose.",
    "Tell the spirit healer {} is coming.",
    "{} found out what the floor taste like.",
    "{} thought they were Leroy Jenkins.",
    "{} did not handle the many whelps.",
    "{} was not prepared.",
    "{} forgot to level their defence skill.",
    "{} got distracted by the warlock's succubus.",
    "{} needs a Valkyr.",
    "{} forgot the mechanics of this fight.",
    "{} fell off of Dalaran.",
    "{} just lost 50 dkp.",
    "{} has zugged their last zug.",
    "{} was not saved by Gamen."
]
