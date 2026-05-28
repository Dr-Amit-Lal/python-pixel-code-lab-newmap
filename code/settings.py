# game setup
WIDTH    = 1280	
HEIGTH   = 720
FPS      = 60
TILESIZE = 64
HITBOX_OFFSET = {
	'player': -26,
	'object': -40,
	'grass': -10,
	'invisible': 0,
    'floor'	: 0}

# ui 
BAR_HEIGHT = 20
HEALTH_BAR_WIDTH = 200
ENERGY_BAR_WIDTH = 140
ITEM_BOX_SIZE = 80
UI_FONT = '../graphics/font/joystix.ttf'
UI_FONT_SIZE = 18

# general colors
WATER_COLOR = '#71ddee'
UI_BG_COLOR = '#222222'
UI_BORDER_COLOR = '#111111'
TEXT_COLOR = '#EEEEEE'

# ui colors
HEALTH_COLOR = 'red'
ENERGY_COLOR = 'blue'
UI_BORDER_COLOR_ACTIVE = 'gold'

# upgrade menu
TEXT_COLOR_SELECTED = '#111111'
BAR_COLOR = '#EEEEEE'
BAR_COLOR_SELECTED = '#111111'
UPGRADE_BG_COLOR_SELECTED = '#EEEEEE'

# weapons 
weapon_data = {
	'sword': {'cooldown': 100, 'damage': 15,'graphic':'../graphics/weapons/sword/full.png'},
	'lance': {'cooldown': 400, 'damage': 30,'graphic':'../graphics/weapons/lance/full.png'},
	'axe': {'cooldown': 300, 'damage': 20, 'graphic':'../graphics/weapons/axe/full.png'},
	'rapier':{'cooldown': 50, 'damage': 8, 'graphic':'../graphics/weapons/rapier/full.png'},
	'sai':{'cooldown': 80, 'damage': 10, 'graphic':'../graphics/weapons/sai/full.png'}}

# magic
magic_data = {
	'flame': {'strength': 5,'cost': 20,'graphic':'../graphics/particles/flame/fire.png'},
	'heal' : {'strength': 20,'cost': 10,'graphic':'../graphics/particles/heal/heal.png'}}

# enemy
monster_data = {
	'squid': {'health': 100,'exp':100,'damage':20,'attack_type': 'slash', 'attack_sound':'../audio/attack/slash.wav', 'speed': 3, 'resistance': 3, 'attack_radius': 80, 'notice_radius': 360},
	'raccoon': {'health': 300,'exp':250,'damage':40,'attack_type': 'claw',  'attack_sound':'../audio/attack/claw.wav','speed': 2, 'resistance': 3, 'attack_radius': 120, 'notice_radius': 400},
	'spirit': {'health': 100,'exp':110,'damage':8,'attack_type': 'thunder', 'attack_sound':'../audio/attack/fireball.wav', 'speed': 4, 'resistance': 3, 'attack_radius': 60, 'notice_radius': 350},
	'bamboo': {'health': 70,'exp':120,'damage':6,'attack_type': 'leaf_attack', 'attack_sound':'../audio/attack/slash.wav', 'speed': 3, 'resistance': 3, 'attack_radius': 50, 'notice_radius': 300}}


GIDS = {
    1049: 'house_ruin',
    1050: 'tree1',
    1051: 'tree2',
    1052: 'tree3',
    1053: 'tree4',
    1054: 'snow_tree1',
    1055: 'snow_tree2',
    1056: 'snow_tree3',
    1057: 'stump1',
    1058: 'stump2',
    1059: 'large_rock1',
    1060: 'large_rock2',
    1061: 'large_rock3',
    1062: 'large_rock4',
    1063: 'large_rock5',
    1064: 'large_rock6',
    1065: 'large_rock7',
    1066: 'large_rock8',
    1067: 'rock1',
    1068: 'rock2',
    1069: 'rock3',
    1070: 'rock4',
    1071: 'rock5',
    1072: 'rock6',
    1073: 'rock7',
    1074: 'rock8',
    1075: 'rock9',
    1076: 'rock10',
    1077: 'rock11',
    1078: 'rock12',
    1079: 'rock13',
    1080: 'house_ruin2',
    1081: 'house_ruin3',
    1082: 'old_house',
    1083: 'tower',
    1084: 'log1',
    1085: 'log2',
    1086: 'statue1',
    1087: 'statue2',
    1088: 'statue3',
    1089: 'statue4',
    1090: 'statue5',
    1091: 'statue6',
    1092: 'statue7',
    1093: 'statue8',
    1094: 'pillar1',
    1095: 'pillar2',
    1096: 'pillar3',
    1097: 'pillar4',
    1098: 'pillar5',
    1099: 'statue8',
    1100: 'igloo1',
    1101: 'igloo2',
    1102: 'igloo3',
    1103: 'house1',
    1104: 'house2',
    1105: 'house3',
    1106: 'house4',
    1107: 'house5',
    1108: 'house6',
    1109: 'house7',
    1110: 'house8',
    1111: 'table1',
    1112: 'weapons1',
    1113: 'weapons2',
    1114: 'weapons3',
    1115: 'detail1',
    1116: 'detail2',
    1117: 'detail3',
    1118: 'detail4',
    1119: 'detail5',
    1120: 'detail6',
    1121: 'detail7',
    1122: 'detail8',
    1123: 'detail9',
    1124: 'detail10',
    1125: 'detail11',
    1126: 'detail12',
    1127: 'detail13',
    1128: 'detail14',
    1129: 'detail15',
    1130: 'detail16',
    1131: 'detail17',
    1132: 'detail18',
    1133: 'detail19',
    1134: 'detail20',
    1135: 'thing1',
    1136: 'thing2',
    1137: 'thing3',
    1138: 'desert_tree',
    1139: 'cart1',
    1140: 'boxes',
    1141: 'grave',
    1142: 'chest',
    1143: 'pot',
    1144: 'tent',
    1145: 'food',
    1146: 'bed3',
    1147: 'bed2',
    1148: 'bed1',
    1149: 'firepit',
    1150: 'grass3',
    1151: 'grass2',
    1152: 'grass1',
}