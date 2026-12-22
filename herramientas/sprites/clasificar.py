"""Decide familia y colores de cada objeto a partir de nombre, id, material y addon."""
import re
from colores import norm, color_de, colores_de

ELEMENTOS = {
 'hydrogen': 'H', 'helium': 'He', 'lithium': 'Li', 'beryllium': 'Be', 'boron': 'B', 'carbon': 'C', 'nitrogen': 'N', 'oxygen': 'O',
 'fluorine': 'F', 'neon': 'Ne', 'sodium': 'Na', 'magnesium': 'Mg', 'aluminum': 'Al', 'aluminium': 'Al', 'silicon': 'Si', 'phosphorus': 'P',
 'sulfur': 'S', 'chlorine': 'Cl', 'argon': 'Ar', 'potassium': 'K', 'calcium': 'Ca', 'scandium': 'Sc', 'titanium': 'Ti', 'vanadium': 'V',
 'chromium': 'Cr', 'manganese': 'Mn', 'iron': 'Fe', 'cobalt': 'Co', 'nickel': 'Ni', 'copper': 'Cu', 'zinc': 'Zn', 'gallium': 'Ga',
 'germanium': 'Ge', 'arsenic': 'As', 'selenium': 'Se', 'bromine': 'Br', 'krypton': 'Kr', 'rubidium': 'Rb', 'strontium': 'Sr', 'yttrium': 'Y',
 'zirconium': 'Zr', 'niobium': 'Nb', 'molybdenum': 'Mo', 'technetium': 'Tc', 'ruthenium': 'Ru', 'rhodium': 'Rh', 'palladium': 'Pd',
 'silver': 'Ag', 'cadmium': 'Cd', 'indium': 'In', 'tin': 'Sn', 'antimony': 'Sb', 'tellurium': 'Te', 'iodine': 'I', 'xenon': 'Xe',
 'cesium': 'Cs', 'caesium': 'Cs', 'barium': 'Ba', 'lanthanum': 'La', 'cerium': 'Ce', 'praseodymium': 'Pr', 'neodymium': 'Nd', 'promethium': 'Pm',
 'samarium': 'Sm', 'europium': 'Eu', 'gadolinium': 'Gd', 'terbium': 'Tb', 'dysprosium': 'Dy', 'holmium': 'Ho', 'erbium': 'Er', 'thulium': 'Tm',
 'ytterbium': 'Yb', 'lutetium': 'Lu', 'hafnium': 'Hf', 'tantalum': 'Ta', 'tungsten': 'W', 'rhenium': 'Re', 'osmium': 'Os', 'iridium': 'Ir',
 'platinum': 'Pt', 'gold': 'Au', 'mercury': 'Hg', 'thallium': 'Tl', 'lead': 'Pb', 'bismuth': 'Bi', 'polonium': 'Po', 'astatine': 'At',
 'radon': 'Rn', 'francium': 'Fr', 'radium': 'Ra', 'actinium': 'Ac', 'thorium': 'Th', 'protactinium': 'Pa', 'uranium': 'U', 'neptunium': 'Np',
 'plutonium': 'Pu', 'americium': 'Am', 'curium': 'Cm', 'berkelium': 'Bk', 'californium': 'Cf', 'einsteinium': 'Es', 'fermium': 'Fm',
 'mendelevium': 'Md', 'nobelium': 'No', 'lawrencium': 'Lr', 'rutherfordium': 'Rf', 'dubnium': 'Db', 'seaborgium': 'Sg', 'bohrium': 'Bh',
 'hassium': 'Hs', 'meitnerium': 'Mt', 'darmstadtium': 'Ds', 'roentgenium': 'Rg', 'copernicium': 'Cn', 'nihonium': 'Nh', 'flerovium': 'Fl',
 'moscovium': 'Mc', 'livermorium': 'Lv', 'tennessine': 'Ts', 'oganesson': 'Og',
}

# (regex sobre nombre normalizado, familia, parametros)
REGLAS = [
    (r'^sliced ', 'rebanadas'), (r'^grilled ', 'asado'), (r'^fried ', 'frito'), (r'^boiled ', 'hervido'), (r'^ground ', 'molido'),
    (r'^mashed ', 'pure'), (r'^blended ', 'licuado'), (r'^chopped ', 'picado'), (r'netheo paste', 'tazon'), (r'netheo ball', 'orbe'),
    (r'\b(runa|rune|glifo|sello)\b', 'runa'),
    (r'\b(tomo|grimorio|libro|book|guia|recetario|manual|codice|codex)\b', 'libro'),
    (r'\b(cargador|magazine)\b', 'cargador'), (r'\b(cartucho|shell|perdigon|perdigones)', 'cartucho'),
    (r'\b(bala|balas|municion|ammo|bullet|calibre|proyectil)\b', 'bala'),
    (r'\b(granada de mortero|proyectil de mortero|obus)', 'cohete'), (r'\b(gun case|estuche)', 'caja'),
    (r'\b(dron|drone)\b', 'dron'),
    (r'\b(lanzacohetes|bazuca|bazooka|rpg|lanzagranadas|lanzallamas|mortero|lanzamisiles|panzer|hidrolanzador|lanzaconfeti|canon)', 'lanzacohetes'),
    (r'\b(laser|blaster|rayo congelante|rifle tesla|pistola de pulso|pistola laser|riel)\b', 'laser'),
    (r'\b(ametralladora|gatling|minigun|browning|machine gun|maxim)\b', 'ametralladora'),
    (r'\b(francotirador|sniper|barrett|dragunov|mira de)', 'francotirador'),
    (r'\b(escopeta|shotgun|trabuco|papacanon)', 'escopeta'),
    (r'\b(subfusil|uzi|mp5|mp40|smg|pistola ametralladora|thompson|metralleta)', 'subfusil'),
    (r'\b(ak 47|ak47|springfield|m1903|mauser|enfield|karabiner|svt|stg|rifle|fusil|carabina|mosin|winchester|garand|kalash|m16|m4|arcabuz|mosquete|musket)', 'rifle'),
    (r'\b(revolver|colt|magnum)\b', 'revolver'),
    (r'\b(pistola|taser|deringer|glock|pistol|gun)\b', 'pistola'),
    (r'\b(coheton|cohete|misil|missile|rocket|obus|torpedo)', 'cohete'),
    (r'\b(molotov)\b', 'molotov'), (r'\b(granada|grenade|globo de agua)', 'granada'),
    (r'\b(c4|semtex|carga explosiva|bomba)', 'c4'), (r'\b(dinamita|tnt|dynamite|nitroglicerina)', 'dinamita'),
    (r'\b(mina|landmine|cepo|estacas|trampa|trap)\b', 'mina'),
    (r'\b(flecha|arrow|dardo|dart)\b', 'flecha'),

    (r'\b(baculo|staff|cetro|scepter|stave)\b', 'baculo'), (r'\b(varita|wand)\b', 'varita'),
    (r'\b(amuleto|talisman|colgante|anillo|ring|amulet|medalla|charm|totem)\b', 'amuleto'),
    (r'\b(collar)\b', 'collar'),
    (r'\b(alabarda|halberd|guja|glaive|bardiche)\b', 'alabarda'), (r'\b(tridente|trident)\b', 'tridente'),
    (r'\b(lanza|spear|pica|naginata|tepoztopilli|jabalina|javelin|pilum|yari)\b', 'lanza'),
    (r'\b(guadana|scythe|hoz|sickle|kama)\b', 'guadana'),
    (r'\b(martillo|hammer|maza|mazo|garrote|bate|mere|leiomano|manopla|guantelete|nudillera|kanabo)\b', 'martillo'),
    (r'\b(hacha de guerra|battle axe|hacha doble|labrys|bardiche)', 'hacha_doble'), (r'\b(hacha|axe|tomahawk|ono)\b', 'hacha'),
    (r'\b(daga|cuchillo|knife|dagger|kunai|navaja|punal|tanto|ulu|kris|bayoneta|estilete)\b', 'daga'),
    (r'\b(machete|falx|khopesh|katana|cimitarra|scimitar|sable|saber|talwar|takoba|shamshir|kopis|falcata)\b', 'espada_curva'),
    (r'\b(espada|sword|estoque|florete|flissa|gladius|claymore|rapier|zweihander|mandoble|hoja|blade|jian|dao)\b', 'espada'),
    (r'\b(pico|pickaxe|piqueta|paxel)\b', 'pico'), (r'\b(pala|shovel|spade)\b', 'pala'), (r'\b(azada|hoe)\b', 'azada'),
    (r'\b(ballesta|crossbow)\b', 'ballesta'), (r'\b(arco|bow|yumi|longbow)\b', 'arco'),
    (r'\b(escudo|shield|broquel|rodela|chimalli|egida)\b', 'escudo'),
    (r'\b(espejo|mirror)\b', 'espejo'),
    (r'\b(bumeran|boomerang|shuriken|chakram|cerbatana)\b', 'shuriken'),
    (r'\b(casco|helmet|sombrero|gorro|corona|mascara|mask|capucha|hat|crown|hood|tiara|yelmo)\b', 'casco'),
    (r'\b(peto|chestplate|chaleco|armadura|traje|vest|tunica|chaqueta|alas|coraza|cota|abrigo|capa|cloak|wings|chestpiece|torso)\b', 'peto'),
    (r'\b(grebas|pantalon|leggings|pants|faldon)\b', 'grebas'), (r'\b(botas|boots|zapatos|sandalias)\b', 'botas'),
    (r'\b(jeringa|inyector|autoinyector|syringe|morfina|adrenalina|vacuna|epinefrina|naloxona|pralidoxima|atropina|insulina)\b', 'jeringa'),
    (r'\b(pastilla|pildora|pill|calmante|capsula|tableta|carbonato|antibiotico|aspirina|ibuprofeno|paracetamol)\b', 'pastilla'),
    (r'\b(botiquin|kit medico|vendaje|venda|vendas|compresa|compresas|first aid|medkit|curita|torniquete)\b', 'botiquin'),
    (r'\b(te|infusion|cafe|coffee|capuchino|espresso|latte|cocoa|chocolate caliente|atole|champurrado|tisana)\b', 'taza'),
    (r'\b(cerveza|beer|tarro|jarra|pulque|mead|hidromiel|ale|stout|lager|chela)\b', 'tarro'),
    (r'\b(vino|wine|sake|tequila|mezcal|licor|ron|vodka|whisky|whiskey|brandy|soju|ginebra|aguardiente|raicilla|bacanora|sotol|cognac|liquor|bitter|rompope)\b', 'botella_vino'),
    (r'\b(matraz|balon|probeta|alambique de vidrio|pocion|potion|elixir|brebaje|tonico|jarabe|suero|gotas|tintura|extracto|antidoto|veneno|aceite|vial|esencia|destilado|laudano|filtro|tonic|serum|draught|brew|fermento|chispa embotellada|concentrado)\b', 'botella'),
    (r'\b(jugo|juice|smoothie|licuado|limonada|lemonade|refresco|soda|malteada|shake|milkshake|tejuino|horchata|frappe|agua fresca|agua de|batido|lassi|kefir|yogur)\b', 'vaso'),
    (r'\b(sopa|soup|caldo|consome|ramen|pozole|menudo|borsch|borscht|crema de|bisque|gazpacho|pho|miso|chowder)\b', 'sopa'),
    (r'\b(taco|tacos|burrito|quesadilla|enchilada|enchiladas|tostada|gordita|sope|sopes|tlayuda|fajita|fajitas|flauta|flautas|chalupa|huarache|pambazo)\b', 'taco'),
    (r'\b(hamburguesa|burger|sandwich|torta|sub|hot dog|hotdog|panini|club)\b', 'hamburguesa'),
    (r'\b(helado|ice cream|nieve|paleta|sorbete|gelato|raspado|granizado)\b', 'helado'),
    (r'\b(pastel|cake|tarta|pay|pie|flan|cheesecake|panque|panques|muffin|brownie|dona|donut|cupcake|tres leches|baklava|rasgulla|gulab)\b', 'pastel'),
    (r'\b(galleta|cookie|biscuit|biscocho|hardtack|polvoron|alfajor)\b', 'galleta'),
    (r'\b(pan|bread|bolillo|baguette|concha|bollo|bagel|croissant|tamal|tamales|empanada|empanadas|empanadillas|qatayef|syrniki|pemmican|pretzel|focaccia|naan|arepa|bao|jiaozi|dumpling|pizza|crepa|hotcake|waffle)\b', 'pan'),
    (r'\b(filete|steak|carne|bistec|costilla|chuleta|pollo|chicken|cerdo|pork|tocino|jamon|salchicha|chorizo|carnitas|barbacoa|birria|asado|tonkatsu|kebab|brocheta|cecina|pemmican)\b', 'carne'),
    (r'\b(pescado|fish|salmon|atun|trucha|camaron|camarones|shrimp|pulpo|sushi|ceviche|mariscos|bacalao|sardina)\b', 'pescado'),
    (r'\b(cocidas|cocido|cocida|lentejas|garbanzos|frijoles|estofado|stew|guiso|curry|chili|mole|adobo|sancocho|paella|risotto|thali|platillo|combo|desayuno|arroz|thieboudienne|enfrijoladas|chilaquiles|ensalada|salad|pasta|espagueti|lasana|fideos|noodles)\b', 'plato'),
    (r'\b(salsa|sauce|aderezo|mermelada|jam|syrup|guacamole|dressing|pure de|pasta de|crema de avellana|cajeta|dulce de leche)\b', 'frasco'),
    (r'\b(semilla|semillas|seed|seeds|pepita de)\b', 'semillas'), (r'\b(baya|bayas|berry|berries|uvas|grapes)\b', 'bayas'),
    (r'\b(huevo|egg)\b', 'huevo'),
    (r'\b(lingote|ingot|aleacion|alloy)\b', 'lingote'), (r'\b(pepita|nugget)\b', 'pepita'),
    (r'\b(polvo|dust|powder|ceniza|ash|polvora|gunpowder|harina|flour|azucar|sugar|sal|salt|especia|spice|cristal azul)\b', 'polvo'),
    (r'\b(placa|plate|lamina|chapa|sheet|panel solar)\b', 'placa'), (r'\b(engrane|engranaje|gear|cog)\b', 'engrane'),
    (r'\b(circuito|chip|procesador|module|modulo|component|componente|board|upgrade|mejora|card)\b', 'chip'),
    (r'\b(bobina|coil|condensador|capacitor|bateria|battery|celula|cell|pila)\b', 'bobina'),
    (r'\b(tela|cloth|fabric|kevlar|lona|cuero|leather|piel|seda|silk|tejido|lana)\b', 'tela'),
    (r'\b(varilla|rod|barra|stick|vara|tubo|tube|pipe)\b', 'varilla'),
    (r'\b(llave|key)\b', 'llave'), (r'\b(tarjeta|credencial|badge|licencia|pase|identificacion|gafete)\b', 'tarjeta'),
    (r'\b(moneda|coin|doblon|peso|token)\b', 'moneda'), (r'\b(ficha|chip de casino)\b', 'ficha'), (r'\b(billete|dinero|cash|fajo)\b', 'billete'),
    (r'\b(documento|contrato|permiso|certificado|expediente|recibo|cheque|factura|pagare|nota|orden|reporte|informe|proofs|tip)\b', 'documento'),
    (r'\b(baraja|cartas|deck|naipes)\b', 'cartas'),
    (r'\b(libro|book|tomo|grimorio|guia|recetario|manual|diario|journal|codice|codex)\b', 'libro'),
    (r'\b(pergamino|scroll|receta|mapa|plano|blueprint|carta|lamina|laminas)\b', 'pergamino'),
    (r'\b(hueso|bone|colmillo|diente|garra|cuerno|horn|aguijon|espina|craneo|calavera)\b', 'hueso'),
    (r'\b(compartimiento|caja|kit|crate|paquete|lonchera|repair|toolbox|cofre)\b', 'caja'),
    (r'\b(brujula|compass|rastreador|tracker|detector|baliza|localizador|barometer|barometro)\b', 'brujula'),
    (r'\b(prismaticos|catalejo|telescopio|binocular|binoculares|monocular|lente|lens)\b', 'telescopio'),
    (r'\b(bolsa|saco|bag|sack|mochila|backpack|costal|morral|cartera)\b', 'bolsa'),
    (r'\b(orbe|orb|esfera|sphere|ball|pelota|bola|perla|pearl|nucleo|core|corazon|heart)\b', 'orbe'),
    (r'\b(cristal|crystal|shard|fragmento|prisma|gema|gem|joya|jewel|diamante|esmeralda|rubi|zafiro|amatista|cuarzo)\b', 'gema'),
]

MAQUINA = re.compile(r'\b(maquina|machine|generador|generator|reactor|motor|turbina|turbine|molino|mill|extractor|fabricador|fabricator|'
                     r'compresor|compressor|decompressor|refinador|refinery|refineria|destiladora|destileria|alambique|prensa|horno|furnace|'
                     r'smelter|forja|forge|altar|pedestal|transformador|transformer|combiner|splitter|transceiver|chamber|camara|apiary|colmena|'
                     r'hive|grower|incubadora|laboratorio|lab|ordenadora|estacion|station|terminal|monitor|grid|crafter|encoder|vacuum|importer|'
                     r'exporter|storage|almacen|bodega|barril|barrel|tanque|tank|bomba|pump|torreta|turret|hangar|radar|reflector|secadero|mesa|'
                     r'table|fuente|fountain|jukebox|pillar|pilar|beacon|faro|anchor|ancla|recycler|recicladora|breaker|placer|planter|harvester|'
                     r'sieve|tamiz|charger|cargador de|panel|capacitor de red|bridge|grabber|pusher|purifier|purificador|putrifier|producer|'
                     r'productor|assembler|ensambladora|enchanter|disenchanter|injector|infuser|condenser|basin|dynamo|inhibitor|teleporter|'
                     r'quarry|cantera|drill|taladro|miner|minero|freezer|congelador|heater|calentador|cooler|enfriador|crusher|trituradora|'
                     r'grinder|molino|mixer|mezcladora|centrifuge|centrifuga|oven|estufa|cocina|parrilla|grill|asador|ahumador|smoker|'
                     r'fermentador|fermenter|tostador|tostadora|licuadora|blender|freidora|fryer|cafetera|vaporera|olla|caldera|boiler|'
                     r'computadora|computer|servidor|server|antena|antenna|silo|invernadero|greenhouse|vault|boveda|caja fuerte|safe|cajero|atm|'
                     r'maquina de casino|ordenadora|silla|chair|cama|bed|banco|bench|difusor|radar|inhibidor)\b')

import json as _json
BM = _json.load(open('/tmp/mca/package/minecraft-assets/data/1.21.1/blocks_models.json'))

def es_bloque(mat):
    m = BM.get(mat)
    return bool(m) and any(x in str(m.get('parent', '')) for x in ('cube', 'orientable', 'glazed', 'column', 'leaves'))

MATERIAL_W = re.compile(r'\b(block|bloque|ore|mena|crux|concrete|concreto|glass|vidrio|earth|tierra|sand|arena|stone|piedra|obsidian|'
                        r'obsidiana|brick|ladrillo|wool|lana|planks|tablas|log|tronco|leaves|hojas|dirt|clay|ice|hielo|snow|nieve|'
                        r'cobble|gravel|grava|netherrack|ingot block|semola|ghee|queso|cheese|mantequilla|butter|harina)\b')

MAT_FAM = [  # sufijo/material -> familia
    (r'_sword$', 'espada'), (r'_axe$', 'hacha'), (r'_pickaxe$', 'pico'), (r'_shovel$', 'pala'), (r'_hoe$', 'azada'),
    (r'_helmet$|^turtle_helmet$|_skull$|_head$', 'casco'), (r'_chestplate$|^elytra$', 'peto'), (r'_leggings$', 'grebas'), (r'_boots$', 'botas'),
    (r'^bow$', 'arco'), (r'^crossbow$', 'ballesta'), (r'^trident$', 'tridente'), (r'^shield$', 'escudo'),
    (r'potion$|^honey_bottle$|^dragon_breath$|^experience_bottle$|^glass_bottle$|^ominous_bottle$', 'botella'),
    (r'_stew$|_soup$|^bowl$', 'tazon'), (r'^(bread|cookie|pumpkin_pie|cake)$', 'pan'),
    (r'^cooked_|^beef$|^porkchop$|^chicken$|^mutton$|^rabbit$|^rotten_flesh$', 'carne'), (r'cod$|salmon$|fish$', 'pescado'),
    (r'_seeds$|_pod$', 'semillas'), (r'berries$', 'bayas'), (r'apple$|^melon_slice$|^carrot$|^potato$|^baked_potato$|^beetroot$|^chorus_fruit$|^poisonous_potato$|^golden_carrot$', 'fruta'),
    (r'_dye$|^sugar$|^redstone$|^glowstone_dust$|^gunpowder$|^bone_meal$|^blaze_powder$', 'polvo'),
    (r'_ingot$|^brick$|^nether_brick$', 'lingote'), (r'_nugget$', 'pepita'),
    (r'^(diamond|emerald|amethyst_shard|quartz|prismarine_crystals|prismarine_shard|lapis_lazuli|echo_shard|nether_star|heart_of_the_sea|end_crystal)$', 'gema'),
    (r'^raw_', 'gema'), (r'^(paper|map|filled_map)$', 'pergamino'), (r'book$', 'libro'),
    (r'^(stick|blaze_rod|breeze_rod|end_rod|lightning_rod)$', 'varilla'), (r'^(bone)$', 'hueso'),
    (r'^(snowball|slime_ball|ender_pearl|ender_eye|fire_charge|clay_ball|magma_cream|ghast_tear|heart_of_the_sea|turtle_egg)$', 'orbe'),
    (r'_bucket$|^bucket$', 'licuado'), (r'^(compass|recovery_compass|clock)$', 'brujula'), (r'^spyglass$', 'telescopio'),
    (r'^(leather|string|rabbit_hide|phantom_membrane|white_wool)$', 'tela'), (r'^(arrow|spectral_arrow|tipped_arrow)$', 'flecha'),
    (r'spawn_egg$|^egg$|_egg$', 'huevo'), (r'^music_disc', 'disco_modulo'), (r'^(chest_minecart|tnt_minecart|bundle)$', 'caja'),
    (r'^(tripwire_hook)$', 'llave'), (r'^(name_tag)$', 'tarjeta'), (r'^(firework_rocket)$', 'cohete'), (r'^(firework_star)$', 'orbe'),
    (r'^(shears)$', 'daga'), (r'^(flint_and_steel|brush)$', 'varilla'), (r'^(kelp|dried_kelp|seagrass)$', 'rebanadas'), (r'^(honeycomb)$', 'gema'),
    (r'^(ink_sac|glow_ink_sac)$', 'bolsa'), (r'^(goat_horn)$', 'hueso'), (r'_horse_armor$|^wolf_armor$|^saddle$', 'peto'),
    (r'sapling$|tulip$|daisy$|poppy$|_rose$|^rose_bush$|fern$|orchid$|allium$|dandelion$|cornflower$|lily|azalea$|_flower$|flower$|mushroom$|fungus$|roots$|vines?$|lichen$|moss_carpet$|petals$|bush$|grass$|propagule$|^bamboo$|sugar_cane$|cactus$|^cocoa_beans$|^nether_wart$|^seagrass$|^sea_pickle$|^lily_pad$|^spore_blossom$|^hanging_roots$|^pitcher_plant$|^torchflower$|^wheat$|^sunflower$|^lilac$|^peony$|^large_fern$|^tall_grass$', 'planta'),
    (r'_candle$|^candle$|^torch$|^soul_torch$|^lantern$|^soul_lantern$', 'baculo'),
]

TINTE = {'potion', 'splash_potion', 'lingering_potion', 'tipped_arrow', 'leather_helmet', 'leather_chestplate', 'leather_leggings',
         'leather_boots', 'leather_horse_armor', 'firework_star', 'filled_map', 'wolf_armor'}

COLOR_MAT = [(r'^netherite', '#4a3f3f'), (r'^diamond', '#5fe0e0'), (r'^golden|^gold', '#f2c94c'), (r'^iron|^chainmail', '#c8c8c8'),
             (r'^stone', '#8a8a8a'), (r'^wooden|^wood', '#9c6b3c'), (r'^leather', '#8a5a30'), (r'^copper', '#c8703a'),
             (r'^(\w+?)_(dye|wool|concrete|candle|stained|terracotta|glazed|carpet|shulker|banner|bed)', None)]
DYES = {'white': '#f0f0f0', 'orange': '#f08a1a', 'magenta': '#d03ab0', 'light_blue': '#7ac8f0', 'yellow': '#f0d02a', 'lime': '#8ad040',
        'pink': '#f08ab0', 'gray': '#6a6a6a', 'light_gray': '#a8a8a8', 'cyan': '#2ab0c0', 'purple': '#8a3ab0', 'blue': '#2a5ad0',
        'brown': '#7a4a2a', 'green': '#3a7a2a', 'red': '#c02a2a', 'black': '#2a2a2a'}

COMIDA = ['#c0703a', '#d8a040', '#a04a2a', '#e0c070', '#8a5a2a', '#c84a2a', '#e8d8a8', '#6a8a3a', '#d06a4a', '#b08a5a', '#f0c050',
          '#7a3a2a', '#e09060', '#a8b060', '#d0b090', '#c86a6a']
BEBIDA = ['#e05a3a', '#f0a030', '#d0e050', '#8ad070', '#e070a0', '#a050e0', '#50a0e0', '#f0e0c0', '#c04060', '#70d0d0', '#f08060']
MAGIA = ['#7ad0ff', '#c070ff', '#ff7ab0', '#7aff9a', '#ffd070', '#ff7a5a', '#a0a0ff', '#e0e0e0']
VARIADO = {'tazon': COMIDA, 'plato': COMIDA, 'sopa': COMIDA, 'pan': COMIDA, 'carne': COMIDA[:6], 'frasco': COMIDA, 'pastel': BEBIDA,
           'helado': BEBIDA, 'vaso': BEBIDA, 'botella': BEBIDA + MAGIA, 'botella_vino': BEBIDA, 'licuado': BEBIDA, 'runa': MAGIA,
           'orbe': MAGIA, 'gema': MAGIA, 'amuleto': MAGIA, 'varita': MAGIA, 'baculo': MAGIA, 'libro': ['#7a3a2a', '#2a4a7a', '#2a6a3a', '#6a2a6a', '#8a6a2a'],
           'polvo': BEBIDA + MAGIA, 'pastilla': BEBIDA, 'collar': MAGIA + BEBIDA, 'chip': ['#2a7a3a', '#2a5a8a', '#6a2a8a', '#8a2a2a'],
           'cubo_maquina': ['#5a7a9a', '#7a5a9a', '#9a6a4a', '#4a8a6a', '#8a8a4a', '#9a4a4a', '#4a6a9a', '#6a6a6a'], 'planta': BEBIDA + MAGIA}
FOOD_ADDONS = {'SaborExpandido', 'Cultivation', 'Gastronomicon', 'Netheopoiesis'}

DEF_FAM = {'sopa': '#d0803a', 'tazon': '#b07040', 'plato': '#c08040', 'pan': '#d8a060', 'galleta': '#c88a40', 'pastel': '#f0c0d0',
           'helado': '#f8d0e0', 'carne': '#a84a3a', 'pescado': '#a8b8c8', 'taza': '#5a3420', 'tarro': '#e0a030', 'botella_vino': '#8a1a3a',
           'vaso': '#f08a3a', 'botella': '#c050e0', 'frasco': '#c04a2a', 'licuado': '#e07a6a', 'jeringa': '#e04a4a', 'pastilla': '#e04a6a',
           'taco': '#a04a2a', 'hamburguesa': '#8a3a2a', 'fruta': '#d03a2a', 'bayas': '#c02a5a', 'semillas': '#c0a060', 'polvo': '#c8c8c8',
           'runa': '#7ad0ff', 'libro': '#7a3a2a', 'pergamino': '#c8a060', 'orbe': '#9a5ae0', 'gema': '#5fe0e0', 'varita': '#b05ae0',
           'baculo': '#5a8aff', 'amuleto': '#e03a5a', 'collar': '#c02a2a', 'granada': '#4a6a3a', 'mina': '#5a5a5a', 'c4': '#c8b080',
           'dinamita': '#c02a2a', 'cohete': '#c8c8c8', 'bala': '#c8a040', 'cartucho': '#c02a2a', 'cargador': '#4a4a4a', 'flecha': '#c8c8c8',
           'dron': '#5a5a6a', 'chip': '#2a7a3a', 'bobina': '#c8703a', 'tela': '#c8b8a0', 'varilla': '#9c6b3c', 'caja': '#8a5a30',
           'brujula': '#c02a2a', 'telescopio': '#8a6a3a', 'bolsa': '#8a6a40', 'llave': '#f2c94c', 'tarjeta': '#3a6ad0', 'moneda': '#f2c94c',
           'ficha': '#c02a2a', 'billete': '#4a9a4a', 'documento': '#f0f0f0', 'cartas': '#f0f0f0', 'hueso': '#e8e0c8', 'huevo': '#f0e0c0',
           'molotov': '#e08a2a', 'escudo': '#8a5a30', 'espejo': '#c8c8c8', 'disco_modulo': '#7a3ad0', 'shuriken': '#8a8a9a'}


def clasificar(it):
    nombre = re.sub(r'[^\w\s\-:()\[\]★]', ' ', it['nombre'])
    n = norm(nombre).strip()
    mat = it['mat'].lower()
    addon = it['addon']
    ide = it['id'].lower().replace('_', ' ')
    texto = n + ' ' + ide
    info = {'familia': None, 'extra': {}}

    # ---------- especiales por addon
    if addon == 'ElementManipulation' and n.split(' ')[0] in ELEMENTOS:
        info['familia'] = 'elemento'
        info['extra']['simbolo'] = ELEMENTOS[n.split(' ')[0]]
    elif addon == 'FoxyMachines' and n.startswith('ghost block'):
        info['familia'] = 'cubo_fantasma'
        texto = n.replace('ghost block', '', 1)
    elif addon == 'CompressionCraft' and 'compressed' in n:
        nivel = {'compressed': 1, 'double': 2, 'triple': 3, 'quadruple': 4, 'quintuple': 5, 'sextuple': 6, 'septuple': 7, 'octuple': 8, 'nonuple': 9}
        info['familia'] = 'cubo_comprimido'
        info['extra']['nivel'] = max([v for k, v in nivel.items() if k in n.split()] or [1])
    elif mat == 'spawner':
        info['familia'] = 'cubo_jaula'
    if '★' in it['nombre']:
        m = re.search(r'([1-5])\s*★', it['nombre'])
        info['extra']['estrellas'] = int(m.group(1)) if m else min(3, it['nombre'].count('★'))

    bloque = es_bloque(mat)
    if not info['familia'] and bloque and MAQUINA.search(n) and not re.search(r'\b(escudo|shield|espada|sword)\b', n):
        info['familia'] = 'cubo_maquina'
    if not info['familia'] and re.search(r'_leaves$', mat):
        info['familia'] = 'cubo_material'
    if not info['familia']:
        for rx, fam in REGLAS:
            if re.search(rx, n):
                info['familia'] = fam
                break
    es_maquina = bool(MAQUINA.search(n))
    if not info['familia'] and es_maquina:
        info['familia'] = 'cubo_maquina'
    if not info['familia']:
        for rx, fam in MAT_FAM:
            if re.search(rx, mat):
                info['familia'] = fam
                break
    if info['familia'] in (None,) and es_maquina:
        info['familia'] = 'cubo_maquina'
    if info['familia'] in (None, 'azada', 'pala', 'pico', 'varilla') and it['grupo'] == 'arsenal:sub_fuego':
        info['familia'] = 'rifle'
    if info['familia'] is None and addon in FOOD_ADDONS:
        info['familia'] = 'plato'
    if info['familia'] is None and mat in BM:
        info['familia'] = 'cubo_material' if MATERIAL_W.search(n) or not bloque else 'cubo_maquina'

    # ---------- colores
    cols = colores_de(texto, 3)
    base = None
    for rx, c in COLOR_MAT:
        m = re.search(rx, mat)
        if m:
            base = c if c else DYES.get(m.group(1))
            break
    fam = info['familia']
    if fam in ('espada', 'espada_curva', 'daga', 'hacha', 'hacha_doble', 'martillo', 'lanza', 'alabarda', 'tridente', 'guadana', 'pico', 'pala', 'azada',
               'casco', 'peto', 'grebas', 'botas'):
        p = cols[0] if cols else base or '#c8c8c8'
    elif not cols and fam in VARIADO:
        import zlib
        h = zlib.crc32(it['id'].encode())
        p = VARIADO[fam][h % len(VARIADO[fam])]
    else:
        p = cols[0] if cols else (DEF_FAM.get(fam) or base or '#a0a0a0')
    s = cols[1] if len(cols) > 1 else None
    c = cols[2] if len(cols) > 2 else None
    info.update(p=p, s=s, c=c, n=n, mat=mat)
    return info
