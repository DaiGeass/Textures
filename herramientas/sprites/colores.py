"""Colores por palabra clave (espanol + ingles). El primero que aparezca en el nombre gana
(las claves largas se buscan antes que las cortas)."""
import unicodedata, re

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]+', ' ', s)

C = {
    # metales y materiales
    'netherita': '#4a3f3f', 'netherite': '#4a3f3f', 'hierro': '#c8c8c8', 'iron': '#c8c8c8', 'acero': '#a7b0b8', 'steel': '#a7b0b8',
    'damasco': '#8f8f9f', 'damascus': '#8f8f9f', 'oro': '#f2c94c', 'gold': '#f2c94c', 'dorad': '#f2c94c', 'golden': '#f2c94c',
    'cobre': '#c8703a', 'copper': '#c8703a', 'plata': '#dfe6ee', 'silver': '#dfe6ee', 'lunar': '#cfd8f0', 'luna': '#cfd8f0',
    'estano': '#b8c0c8', 'tin': '#b8c0c8', 'plomo': '#6f7486', 'lead': '#6f7486', 'aluminio': '#d0d8e0', 'aluminum': '#d0d8e0',
    'zinc': '#a8b8c0', 'magnesio': '#e0e0d0', 'magnesium': '#e0e0d0', 'bronce': '#b07a3a', 'bronze': '#b07a3a',
    'laton': '#d4b04a', 'brass': '#d4b04a', 'titanio': '#9aa6b8', 'titanium': '#9aa6b8', 'niquel': '#b8b49a', 'nickel': '#b8b49a',
    'cobalto': '#3a5fcf', 'cobalt': '#3a5fcf', 'osmio': '#7a8aa8', 'osmium': '#7a8aa8', 'uranio': '#5fd84a', 'uranium': '#5fd84a',
    'plutonio': '#9adf3a', 'plutonium': '#9adf3a', 'neutronio': '#5a5a7a', 'adamantita': '#5fae8f', 'adamant': '#5fae8f',
    'mithril': '#9fe0ff', 'oricalco': '#e0a04a', 'orichalc': '#e0a04a', 'meteor': '#6a5a7a', 'carbono': '#3a3a3a', 'carbon': '#3a3a3a',
    'carbonado': '#2a2a2a', 'grafito': '#4a4a50', 'silicio': '#8a8aa0', 'silicon': '#8a8aa0', 'reforzad': '#8a9aa8', 'reinforced': '#8a9aa8',
    'endurecid': '#7a7a7a', 'hardened': '#7a7a7a', 'billon': '#c0a070', 'duralum': '#c0c8d0', 'ferrosilic': '#8a8a90', 'solder': '#b0b0b0',
    'diamante': '#5fe0e0', 'diamond': '#5fe0e0', 'esmeralda': '#3fd07a', 'emerald': '#3fd07a', 'rubi': '#e0304a', 'ruby': '#e0304a',
    'zafiro': '#3a6ae0', 'sapphire': '#3a6ae0', 'amatista': '#a070e0', 'amethyst': '#a070e0', 'obsidiana': '#2a1a3e', 'obsidian': '#2a1a3e',
    'cuarzo': '#ece6dc', 'quartz': '#ece6dc', 'lapis': '#2a50c0', 'redstone': '#d02020', 'glowstone': '#f0d060', 'ender': '#1f8a7a',
    'prismarin': '#6ac0b0', 'coral': '#ff7a8a', 'cristal': '#bfe8ff', 'crystal': '#bfe8ff', 'vidrio': '#cfeff7', 'glass': '#cfeff7',
    'hueso': '#e8e0c8', 'bone': '#e8e0c8', 'madera': '#9c6b3c', 'wood': '#9c6b3c', 'roble': '#9c6b3c', 'oak': '#9c6b3c',
    'piedra': '#8a8a8a', 'stone': '#8a8a8a', 'cobblestone': '#7a7a7a', 'adoquin': '#7a7a7a', 'granit': '#a8705a', 'diorit': '#d8d8d8',
    'andesit': '#9a9a9a', 'deepslate': '#4a4a52', 'pizarra': '#4a4a52', 'basalt': '#4a4a4a', 'tuff': '#6a6a60', 'arcilla': '#a8b0c0', 'clay': '#a8b0c0',
    'arena': '#e0d0a0', 'sand': '#e0d0a0', 'grava': '#8a8078', 'gravel': '#8a8078', 'tierra': '#8a5a3a', 'dirt': '#8a5a3a', 'barro': '#5a4636', 'mud': '#5a4636',
    'nieve': '#f4f8ff', 'snow': '#f4f8ff', 'hielo': '#a8d8ff', 'ice': '#a8d8ff', 'glacial': '#a8d8ff', 'escarcha': '#bfe8ff', 'frost': '#bfe8ff',
    'netherrack': '#7a2a2a', 'blackstone': '#2a2630', 'lana': '#eeeeee', 'wool': '#eeeeee', 'carbon ': '#2a2a2a', 'coal': '#2a2a2a', 'charcoal': '#3a3028',
    'kevlar': '#c8b060', 'ceramic': '#e8e4dc', 'ceramica': '#e8e4dc', 'tela': '#c8b8a0', 'cloth': '#c8b8a0', 'cuero': '#8a5a30', 'leather': '#8a5a30',
    'escama': '#3a8a5a', 'scale': '#3a8a5a', 'wyvern': '#7a3ad0', 'draconic': '#ff8a1a', 'chaotic': '#d02a2a', 'dragon': '#5a2a8a',
    'orokin': '#f0d890', 'singular': '#9a5ae0', 'infinity': '#ff6ad0', 'infinit': '#ff6ad0', 'void': '#2a1a3a', 'vacio': '#2a1a3a',
    # elementos / magia
    'fuego': '#ff6a1a', 'fire': '#ff6a1a', 'llama': '#ff6a1a', 'flame': '#ff6a1a', 'brasa': '#ff4a1a', 'ember': '#ff4a1a', 'incendi': '#ff5a1a',
    'magma': '#e05a1a', 'lava': '#ff7a1a', 'solar': '#ffd040', 'sol ': '#ffd040', 'sun': '#ffd040', 'agua': '#3a8aff', 'water': '#3a8aff',
    'mar ': '#2a6aaa', 'marea': '#2a7aaa', 'ocean': '#2a6aaa', 'ahogad': '#2a7a7a', 'rayo': '#ffe84a', 'trueno': '#ffe84a', 'lightning': '#ffe84a',
    'electric': '#5ad0ff', 'electr': '#5ad0ff', 'tesla': '#7ae0ff', 'pulso': '#5ad0ff', 'pulse': '#5ad0ff', 'plasma': '#e05aff', 'laser': '#ff3a3a',
    'sonic': '#9ad0ff', 'emp ': '#5ad0ff', 'veneno': '#6ad02a', 'poison': '#6ad02a', 'toxic': '#8ae02a', 'acido': '#b0f03a', 'acid': '#b0f03a',
    'quimic': '#c0e02a', 'chemical': '#c0e02a', 'gas': '#a0c04a', 'nervio': '#8ab02a', 'cloro': '#d0e05a', 'humo': '#9a9a9a', 'smoke': '#9a9a9a',
    'sombra': '#3a2a5a', 'shadow': '#3a2a5a', 'oscur': '#2a2040', 'dark': '#2a2040', 'noche': '#1a1a3a', 'night': '#1a1a3a', 'dusk': '#4a3a6a',
    'luz': '#fff4b0', 'light': '#fff4b0', 'sagrad': '#fff0a0', 'holy': '#fff0a0', 'divin': '#fff0a0', 'sangre': '#8a0a0a', 'blood': '#8a0a0a',
    'alma': '#5ae0e0', 'soul': '#5ae0e0', 'espectr': '#a0e0f0', 'ghost': '#c8e8f0', 'fantasma': '#c8e8f0', 'arcan': '#9a5ae0', 'arcane': '#9a5ae0',
    'magic': '#b05ae0', 'magi': '#b05ae0', 'mana': '#4a7aff', 'estelar': '#c8a0ff', 'stellar': '#c8a0ff', 'astral': '#a0b0ff', 'star': '#ffe0a0',
    'viento': '#d8f0e8', 'wind': '#d8f0e8', 'vendaval': '#d8f0e8', 'aire': '#e8f8ff', 'air': '#e8f8ff', 'naturaleza': '#4ab04a', 'nature': '#4ab04a',
    'vida': '#ff6a8a', 'life': '#ff6a8a', 'muerte': '#3a3a3a', 'death': '#3a3a3a', 'mictlan': '#e8e0c8', 'esporas': '#a0b06a', 'spore': '#a0b06a',
    'cordyceps': '#d0a04a', 'hongo': '#b06a4a', 'mushroom': '#b06a4a', 'amanita': '#e02a2a', 'nuclear': '#c0ff2a', 'radiac': '#c0ff2a',
    'gravedad': '#6a4ab0', 'gravit': '#6a4ab0', 'tiempo': '#d0c090', 'time': '#d0c090', 'caos': '#d02a2a', 'orden': '#e0e0ff',
    # comida
    'tomate': '#e03a2a', 'tomato': '#e03a2a', 'lechuga': '#7ad04a', 'lettuce': '#7ad04a', 'col ': '#8ad06a', 'cabbage': '#8ad06a',
    'zanahoria': '#f08a1a', 'carrot': '#f08a1a', 'papa': '#d8b070', 'patata': '#d8b070', 'potato': '#d8b070', 'cebolla': '#e8d8c0', 'onion': '#e8d8c0',
    'ajo': '#f0ecd8', 'garlic': '#f0ecd8', 'chile': '#d02a1a', 'chili': '#d02a1a', 'jalapeno': '#3a9a2a', 'habanero': '#ff6a00', 'pimiento': '#e04a2a',
    'pepper': '#3a9a3a', 'maiz': '#f0d040', 'corn': '#f0d040', 'elote': '#f0d040', 'arroz': '#f4f0e4', 'rice': '#f4f0e4', 'frijol': '#5a2a1a', 'bean': '#5a2a1a',
    'chocolate': '#5a3020', 'cacao': '#5a3020', 'cafe': '#4a2a1a', 'coffee': '#4a2a1a', 'te ': '#8a6a2a', 'tea': '#8a6a2a', 'matcha': '#7ab04a',
    'leche': '#f8f8f0', 'milk': '#f8f8f0', 'queso': '#f0d060', 'cheese': '#f0d060', 'huevo': '#f8f0d8', 'egg': '#f8f0d8', 'crema': '#f8f0dc', 'cream': '#f8f0dc',
    'pollo': '#e0b070', 'chicken': '#e0b070', 'res ': '#9a3a2a', 'beef': '#9a3a2a', 'carne': '#a03a2a', 'meat': '#a03a2a', 'cerdo': '#e09a8a', 'pork': '#e09a8a',
    'jamon': '#e88a8a', 'ham': '#e88a8a', 'tocino': '#d07a6a', 'bacon': '#d07a6a', 'pescado': '#a8b8c8', 'fish': '#a8b8c8', 'salmon': '#f08a6a',
    'atun': '#c05a5a', 'tuna': '#c05a5a', 'camaron': '#f09a7a', 'shrimp': '#f09a7a', 'pulpo': '#c06a8a', 'calamar': '#e0d0d8',
    'fresa': '#e83a4a', 'strawberr': '#e83a4a', 'platano': '#f0e050', 'banana': '#f0e050', 'limon': '#d8f040', 'lemon': '#f0e840', 'lime': '#8ad040',
    'naranja': '#f09020', 'orange': '#f09020', 'manzana': '#d83a2a', 'apple': '#d83a2a', 'uva': '#7a3a9a', 'grape': '#7a3a9a', 'cereza': '#b01a2a',
    'cherry': '#b01a2a', 'mora': '#4a2a6a', 'blueberr': '#4a5ad0', 'arandano': '#4a5ad0', 'blackberr': '#3a1a4a', 'durazno': '#f8a878', 'peach': '#f8a878',
    'mango': '#f8b030', 'pina': '#f0c840', 'pineapple': '#f0c840', 'coco': '#8a6a4a', 'coconut': '#8a6a4a', 'sandia': '#e84a5a', 'watermelon': '#e84a5a',
    'melon': '#b0d870', 'calabaza': '#e08a2a', 'pumpkin': '#e08a2a', 'aguacate': '#5a8a2a', 'avocado': '#5a8a2a', 'nopal': '#4a9a4a', 'tamarindo': '#7a4a2a',
    'jamaica': '#b01a4a', 'horchata': '#f4ecdc', 'menta': '#6ad08a', 'mint': '#6ad08a', 'albahaca': '#3a9a3a', 'basil': '#3a9a3a', 'tomillo': '#7a9a5a',
    'thyme': '#7a9a5a', 'romero': '#5a8a6a', 'rosemary': '#5a8a6a', 'eneldo': '#8ab05a', 'dill': '#8ab05a', 'perejil': '#4aa04a', 'parsley': '#4aa04a',
    'canela': '#a0582a', 'cinnamon': '#a0582a', 'vainilla': '#f0e0b0', 'vanilla': '#f0e0b0', 'miel': '#f0b020', 'honey': '#f0b020', 'azucar': '#fafafa',
    'sugar': '#fafafa', 'sal ': '#f4f4f4', 'salt': '#f4f4f4', 'harina': '#f4f0e8', 'flour': '#f4f0e8', 'pan ': '#d8a060', 'bread': '#d8a060',
    'tortilla': '#e8d090', 'taco': '#e8c070', 'mole': '#4a2418', 'pozole': '#c0402a', 'salsa verde': '#4a9a2a', 'salsa roja': '#c02a1a', 'salsa': '#c04a2a',
    'tequila': '#f0e0a0', 'mezcal': '#e0d090', 'cerveza': '#e0a030', 'beer': '#e0a030', 'vino': '#7a1a2a', 'wine': '#7a1a2a', 'sake': '#f0f0e8',
    'pulque': '#f0f0e0', 'tejuino': '#d0a050', 'atole': '#d8b890', 'champurrado': '#6a3a2a', 'hidromiel': '#e0b040', 'mead': '#e0b040',
    'sopa': '#d0803a', 'soup': '#d0803a', 'caldo': '#d8a040', 'estofado': '#8a4a2a', 'stew': '#8a4a2a', 'curry': '#e0a020', 'ramen': '#e8c070',
    'sushi': '#f4f4f0', 'pizza': '#e8a040', 'hamburguesa': '#a8602a', 'burger': '#a8602a', 'galleta': '#d8a050', 'cookie': '#d8a050',
    'pastel': '#f0c8d8', 'cake': '#f0c8d8', 'helado': '#f8d8e8', 'ice cream': '#f8d8e8', 'dona': '#e89a6a', 'donut': '#e89a6a', 'pay ': '#e0a050', 'pie': '#e0a050',
    'nuez': '#9a6a3a', 'nut': '#9a6a3a', 'avellana': '#9a6a3a', 'cacahuate': '#c09060', 'peanut': '#c09060', 'almendra': '#d0a070', 'almond': '#d0a070',
    'pepino': '#5aa04a', 'cucumber': '#5aa04a', 'brocoli': '#3a8a3a', 'broccoli': '#3a8a3a', 'espinaca': '#2a7a2a', 'spinach': '#2a7a2a',
    'betabel': '#8a1a3a', 'beet': '#8a1a3a', 'rabano': '#e04a6a', 'radish': '#e04a6a', 'calabacin': '#5a9a3a', 'zucchini': '#5a9a3a',
    'berenjena': '#5a2a6a', 'eggplant': '#5a2a6a', 'chirivia': '#e8dcb0', 'parsnip': '#e8dcb0', 'coliflor': '#f0ecd8', 'cauliflower': '#f0ecd8',
    'trigo': '#e0c060', 'wheat': '#e0c060', 'avena': '#d8c088', 'oat': '#d8c088', 'cebada': '#d8b870', 'barley': '#d8b870', 'soya': '#c0a060', 'soy': '#c0a060',
    'wasabi': '#8ad04a', 'jengibre': '#d8b060', 'ginger': '#d8b060', 'anis': '#7a4a2a', 'anise': '#7a4a2a', 'mace': '#c86a3a', 'enebro': '#3a4a6a', 'juniper': '#3a4a6a',
    'ortiga': '#4a8a3a', 'nettle': '#4a8a3a', 'baya': '#c02a5a', 'berr': '#c02a5a', 'glow': '#f0b040', 'chorus': '#b080b0', 'kelp': '#3a6a2a', 'alga': '#3a6a2a',
    'pepperoni': '#c03a2a', 'apricot': '#f0a050', 'chabacano': '#f0a050', 'marrow': '#c8d070', 'lavanda': '#b090e0', 'lavender': '#b090e0', 'manzanilla': '#f0e8a0',
    'valeriana': '#c8b0e0', 'epazote': '#4a8a3a', 'opio': '#a03a5a', 'cannabis': '#4a9a2a', 'mota': '#4a9a2a', 'cristal azul': '#5ac8f0', 'coca': '#f8f8f8',
    # colores directos
    'rojo': '#d02a2a', 'red': '#d02a2a', 'carmesi': '#a01a2a', 'crimson': '#a01a2a', 'azul': '#2a5ad0', 'blue': '#2a5ad0', 'verde': '#3aa03a', 'green': '#3aa03a',
    'amarillo': '#f0d02a', 'yellow': '#f0d02a', 'morado': '#8a3ab0', 'purple': '#8a3ab0', 'violeta': '#8a3ab0', 'violet': '#8a3ab0', 'rosa': '#f08ab0', 'pink': '#f08ab0',
    'negro': '#222222', 'black': '#222222', 'blanco': '#f0f0f0', 'white': '#f0f0f0', 'gris': '#8a8a8a', 'gray': '#8a8a8a', 'grey': '#8a8a8a', 'cian': '#2ab0c0',
    'cyan': '#2ab0c0', 'magenta': '#d03ab0', 'marron': '#7a4a2a', 'brown': '#7a4a2a', 'cafe ': '#7a4a2a', 'turquesa': '#2fb5a5', 'turquoise': '#2fb5a5',
    'jade': '#3ab07a', 'ambar': '#e09a1a', 'amber': '#e09a1a', 'bronceado': '#b07a3a', 'celeste': '#7ac8f0', 'light blue': '#7ac8f0',
}
CLAVES = sorted(C, key=len, reverse=True)
PREFIJO_CORTO = {'berr', 'magi', 'emp'}

def _esta(k, t):
    k2 = k.strip()
    if len(k2) <= 4 and k2 not in PREFIJO_CORTO:
        return t.find(' ' + k2 + ' ')
    return t.find(' ' + k)

def color_de(texto, defecto=None):
    t = ' ' + norm(texto) + ' '
    for k in CLAVES:
        if _esta(k, t) >= 0:
            return C[k]
    return defecto

def colores_de(texto, n=2):
    """Hasta n colores distintos, en el orden en que aparecen en el texto."""
    t = ' ' + norm(texto) + ' '
    hall = []
    for k in CLAVES:
        i = _esta(k, t)
        if i >= 0 and C[k] not in [c for _, c in hall]:
            hall.append((i, C[k]))
    hall.sort()
    return [c for _, c in hall[:n]]
