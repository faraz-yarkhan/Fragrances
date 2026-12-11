# Gender labels for designer picks: default per brand, plus F (women), U (unisex), M (men), Q (unconfirmed) overrides.
# Based on how each brand markets the scent (names like "pour Femme"/"Woman"/"Man") and Fragrantica's labels.
G = {
 'ysl': dict(d='m', F=["Black Opium Eau de Parfum","Libre Eau de Parfum","Libre Eau de Parfum Intense","Libre Le Parfum","Black Opium Le Parfum","Black Opium Eau de Parfum Over Red","Mon Paris Eau de Parfum","Manifesto L'Elixir","Manifesto","Opium (1977) Parfum","Muse Eau de Parfum","Paris Eau de Toilette","Libre L'Absolu Platine","Elle Eau de Parfum","Cinéma Eau de Parfum"], U=["Babycat","Tuxedo Eau de Parfum"]),
 'dior': dict(d='m', F=["Hypnotic Poison Eau de Toilette","J'adore Eau de Parfum","Dior Addict (2014) Eau de Parfum","Pure Poison","Poison Girl Eau de Parfum","Dune Eau de Toilette","Miss Dior (2021) Eau de Parfum","Dior Addict (2002) Eau de Parfum","Hypnotic Poison (2014) Eau de Parfum","Poison Esprit de Parfum","Miss Dior Blooming Bouquet (2014)","Midnight Poison Eau de Parfum","Forever and ever Dior","Dolce Vita (1995) Eau de Toilette","J'adore Parfum d'Eau"], U=["Ambre Nuit Eau de Parfum","Gris Dior Eau de Parfum","Fève Délicieuse","Vanilla Diorama","Oud Ispahan Eau de Parfum","Tobacolor"]),
 'chanel': dict(d='m', F=["Coco Mademoiselle Eau de Parfum","N°5 Parfum","Coco Noir Eau de Parfum","Coco Eau de Parfum","Chance Eau Tendre Eau de Toilette","Chance Eau Fraîche Eau de Toilette","N°5 Eau Première","Chance Eau Tendre Eau de Parfum","Coco Mademoiselle Eau de Parfum Intense","Allure Eau de Parfum","Chance Eau de Parfum","Gabrielle Chanel Eau de Parfum","N°5 L'Eau Eau de Toilette","N°19 Poudré","N°19 Parfum","N°19 Eau de Parfum","Beige Eau de Parfum"], U=["Coromandel Eau de Parfum","Le Lion de Chanel","1957 Eau de Parfum","Sycomore (2016) Eau de Parfum","Boy","Comète","Paris - Venise"]),
 'prada': dict(d='m', F=["Paradoxe Eau de Parfum","Candy Eau de Parfum","Infusion d'Iris (2007) Eau de Parfum","Infusion d'Iris (2015) Eau de Parfum","La Femme","Paradoxe Intense","Prada (2004)","Infusion de Fleur d'Oranger","Infusion d'Iris Absolue","Paradoxe Virtual Flower","Prada L'Eau Ambrée","Infusion d'Iris Eau de Toilette","Candy Kiss Eau de Parfum","Candy Florale","Candy Night Eau de Parfum","Candy L'Eau"], U=["Compulsion","Infusion d'Amande","Infusion d'Iris Cèdre","Marienbad","Tainted Violet","Infusion de Vanille"]),
 'givenchy': dict(d='m', F=["L'Interdit Eau de Parfum Rouge","L'Interdit (2018) Eau de Parfum","Irrésistible Givenchy Eau de Parfum","L'Interdit Eau de Parfum Intense","Ange ou Démon Eau de Parfum","Organza Eau de Parfum","Amarige Eau de Toilette","Ysatis Eau de Toilette","L'Interdit Eau de Parfum Rouge Ultime","L'Interdit Absolu","Dahlia Divin Eau de Parfum","Ange ou Démon Le Secret Eau de Parfum","Dahlia Noir Eau de Parfum","Very Irrésistible Givenchy Eau de Toilette","Organza Indécence (1999) Eau de Parfum","Givenchy III (1970) Eau de Toilette"], Q=["Désobéissant","L'Enfant Terrible"]),
 'dg': dict(d='m', F=["Light Blue Eau de Toilette","L'Impératrice","Devotion Eau de Parfum","The One Eau de Parfum","Light Blue Eau Intense","The Only One Eau de Parfum","Dolce & Gabbana pour Femme (2012)","The Only One Eau de Parfum Intense","Devotion Eau de Parfum Intense","Dolce Garden","Dolce & Gabbana pour Femme Intense","Q Eau de Parfum","Dolce & Gabbana (1992) Eau de Toilette","Sicily (2003)"], U=["Velvet Desert Oud Eau de Parfum"]),
 'tf': dict(d='u', F=["Black Orchid Eau de Parfum","Velvet Orchid Eau de Parfum","Noir pour Femme","Metallique","Jasmin Rouge","Black Orchid Parfum"], M=["Noir Extreme Eau de Parfum","Noir Extreme Parfum","Grey Vetiver Eau de Parfum","Beau de Jour Eau de Parfum","Noir Eau de Parfum","Ombré Leather Parfum"]),
 'lv': dict(d='u', F=["Attrape-Rêves","Rose des Vents","Le Jour se Lève","Contre Moi","Mille Feux","Apogée","Spell On You","Cœur Battant","Dans la Peau","Matière Noire","Heures d'Absence (2020)"], M=["Imagination","L'Immensité","Nouveau Monde","Orage","Sur la Route","Météore","Au Hasard"]),
 'armani': dict(d='m', F=["Sì Eau de Parfum","My Way Eau de Parfum","Armani Code pour Femme Eau de Parfum","Acqua di Gioia Eau de Parfum","Emporio Armani Lei/She"], U=["Armani Privé Rouge Malachite"]),
 'rl': dict(d='m', F=["Safari Eau de Parfum","Romance Eau de Parfum","Ralph"]),
 'hermes': dict(d='u', F=["Eau des Merveilles","Twilly d'Hermès Eau de Parfum","Jour d'Hermès Eau de Parfum","Barénia Eau de Parfum","Elixir des Merveilles","L'Ambre des Merveilles","Eau des Merveilles Bleue","24, Faubourg Eau de Parfum"], M=["Terre d'Hermès Eau de Toilette","Terre d'Hermès Parfum","Terre d'Hermès Eau Givrée","H24 Eau de Toilette","Terre d'Hermès Eau Intense Vétiver","Bel Ami Eau de Toilette","H24 Eau de Parfum","Terre d'Hermès Eau Très Fraîche","Terre d'Hermès Eau de Parfum Intense","Equipage Eau de Toilette","H24 Herbes Vives","Rocabar Eau de Toilette","Bel Ami Vétiver"]),
 'montblanc': dict(d='m', F=["Signature Eau de Parfum","Signature Absolue","Présence d'Une Femme"], U=["Patchouli Ink"]),
 'rabanne': dict(d='m', F=["Olympéa Eau de Parfum","Lady Million Eau de Parfum","Fame Eau de Parfum","Pure XS for Her"]),
 'jpg': dict(d='m', F=["La Belle","Classique Eau de Toilette","La Belle Le Parfum","Scandal","Gaultier Divine","Scandal Le Parfum","La Belle Paradise Garden","Classique Eau de Parfum","Classique Essence de Parfum","Scandal by Night","So Scandal!","Classique Intense","Scandal Absolu","Gaultier Divine Le Parfum","Fragile Eau de Parfum","Gaultier Divine Elixir"], U=["Gaultier² (2005)"]),
 'valentino': dict(d='m', F=["Donna Born In Roma Eau de Parfum","Donna Rosa Verde","Donna Born in Roma Green Stravaganza","Valentino Donna (2015) Eau de Parfum","Voce Viva Eau de Parfum","Valentina (2011)","Donna Born In Roma Intense","Donna Born In Roma Extradose","Donna Born In Roma Coral Fantasy","Donna Born In Roma Yellow Dream","Voce Viva Intensa","Vendetta Donna","Donna Born in Roma Ivory","Valentino Donna Acqua","Valentina Assoluto","Vendetta Eau de Toilette","Very Valentino Eau de Parfum","Valentina Poudre","Valentino Donna Noir Absolu","Donna Born In Roma The Gold"], U=["Sogno in Rosso"]),
 'xerjoff': dict(d='u', M=["Homme Anniversary"]),
 'azzaro': dict(d='m', F=["Eau Belle"]),
 'burberry': dict(d='f', M=["London for Men","Hero Eau de Parfum","Hero Eau de Toilette","Touch for Men","Brit for Him","Burberry for Men","Hero Parfum","Hero Parfum Intense","Sport for Men","Mr. Burberry Eau de Toilette","Mr. Burberry Eau de Parfum","Mr. Burberry Indigo","Brit Rhythm for Him","The Beat for Men","Weekend for Men"], Q=["Baby Touch"]),
 'zara': dict(d='?', F=["Red Temptation","Rose Gourmand","Cherry Smoothie","Golden Decade","Applejuice"], M=["Rich/Warm/Addictive","Vibrant Leather","9.0","Intense/Dark/Exclusive","For Him Red Edition","Bogoss Vibrant Leather"], U=["Vetiver Pamplemousse","Ebony Wood","Waterlily Tea Dress","N°04 Fashionably London","N°06 Elegantly Tokyo","N°04 Leather Jardin"]),
 'creed': dict(d='m', F=["Aventus for Her","Queen of Silk","Love In White","Carmina","Wind Flowers","Royal Princess Oud","Fleurissimo","Eladaria"], U=["Virgin Island Water","Silver Mountain Water","Royal Oud","Millésime Impérial","Original Santal","Sublime Vanille","Spice and Wood","Royal Mayfair","Oud Zarian","Neroli Sauvage","Jardin d'Amalfi","Pure White Cologne"]),
 'jomalone': dict(d='u', F=["English Pear & Freesia","Peony & Blush Suede","Nectarine Blossom & Honey","Wild Bluebell","Red Roses","Honeysuckle & Davana","Tuberose Angelica","English Pear & Sweet Pea","Red Hibiscus","Poppy & Barley"], M=["Cypress & Grapevine"]),
 'lelabo': dict(d='u'),
 'tiffany': dict(d='f', M=["Tiffany & Love for Him","Tiffany for Men Cologne"]),
 'tommy': dict(d='m', F=["Tommy Girl","Hilfiger Woman Peach Blossom","Hilfiger Woman","Loud for Her","Hilfiger Woman Flower Violet","Hilfiger Woman Pear Blossom","Eau de Prep Tommy Girl"]),
 'jc': dict(d='f', M=["Man Ice","Man Eau de Toilette","Man Blue","Man Aqua","Man Intense","Urban Hero"]),
 'gb': dict(d='u'),
 'margiela': dict(d='u', F=["Lipstick On","Flower Market","Beach Walk","Funfair Evening"]),
 'hugoboss': dict(d='m', F=["The Scent for Her Eau de Parfum", "Boss Alive Eau de Parfum", "Hugo Deep Red", "Boss Orange Eau de Toilette", "Boss Ma Vie pour Femme", "The Scent Private Accord for Her", "Boss Nuit pour Femme", "Femme", "The Scent Absolute for Her", "Hugo Woman Eau de Toilette", "The Scent Elixir for Her", "Boss Woman"], Q=["Hugo Reversed"]),
 'versace': dict(d='m', F=["Crystal Noir Eau de Parfum","Versense","Crystal Noir Eau de Toilette","Bright Crystal","Dylan Blue pour Femme","Dylan Purple","Yellow Diamond"]),
}
G['ateliercologne']=dict(d='u')
G['amouage']=dict(d='u', M=["Reflection Man","Jubilation XXV Man","Interlude Man","Reflection 45","Sunshine Man","Epic Man","Beach Hut Man","Interlude Black Iris","Memoir Man","Lyric Man","Journey Man","Dia Man","Purpose 50","Interlude 53","Overture Man","Jubilation 40","Gold Man","Bracken Man","Myths Man","Beloved Man","Portrayal Man","Honour Man"], F=["Sunshine Woman","Dia Woman Eau de Parfum","Lilac Love Eau de Parfum","Honour Woman Eau de Parfum","Epic Woman Eau de Parfum","Lyric Woman Eau de Parfum","Blossom Love Eau de Parfum"])
G['moltonbrown']=dict(d='u', F=["Jasmine & Sun Rose Eau de Toilette"])
G['calvinklein']=dict(d='u', M=["CK One Shock for Him","Obsession for Men Eau de Toilette","Eternity for Men Eau de Toilette","Escape for Men Eau de Toilette","Eternity for Men Eau de Parfum","Euphoria Men Intense Eau de Toilette","Defy Eau de Toilette","Defy Parfum"], F=["Eternity Eau de Parfum","Euphoria Eau de Parfum","Obsession Eau de Parfum","Beauty Eau de Parfum","Escape Eau de Parfum","Eternity for Women Aromatic Essence","Eternity for Women Eau Fresh"])
G['lancome']=dict(d='f', M=["Hypnôse Homme Eau de Toilette"], U=["Ôud Bouquet","Jasmins Marzipane","Iris Dragées","Figues & Agrumes","Lavandes Trianon","Oranges Bigarades","Tubéreuses Castane"])
G['parfumsdemarly']=dict(d='m', F=["Delina","Delina Exclusif","Delina La Rosée","Valaya","Valaya Exclusif","Oriana","Meliora","Cassili","Athalia","Athénaïs","Palatine","Darcy","Safanad"], U=["Carlisle","Oajan","Akaster","Nisean","Habdan","Valero","Eragon","Carios"], Q=["Shagya"])
G['tosummer']=dict(d='u')
G['documents']=dict(d='u')
G['todefine']=dict(d='u')
G['chasense']=dict(d='u')
G['beast']=dict(d='u')
def gender(brand,name):
    g=G[brand]
    for k,c in (('F','f'),('U','u'),('M','m'),('Q','?')):
        if name in g.get(k,[]): return c
    return g['d']

# Monthly refresh: gender labels for newly added scents (from Fragrantica; Q = unconfirmed)
G['amouage'].setdefault('F',[]).extend(["Memoir Woman Eau de Parfum"])
G['amouage'].setdefault('Q',[]).extend(["Opus XII - Rose Incense"])
G['burberry'].setdefault('M',[]).extend(["Hero Elixir de Parfum"])
G['calvinklein'].setdefault('F',[]).extend(["CK In2U for Her", "Reveal", "Contradiction Eau de Parfum"])
G['calvinklein'].setdefault('M',[]).extend(["CK Free Eau de Toilette", "Euphoria Men Eau de Toilette", "CK In2U for Him Eau de Toilette"])
G['chanel'].setdefault('F',[]).extend(["Coromandel Eau de Toilette"])
G['chanel'].setdefault('U',[]).extend(["Sycomore (2008) Eau de Toilette"])
G['creed'].setdefault('U',[]).extend(["Royal Water", "Iris Debonair", "Aberdeen Lavander"])
G['creed'].setdefault('F',[]).extend(["Spring Flower (1996)", "Love in Black", "Spring Flower (2023)"])
G['dg'].setdefault('F',[]).extend(["Dolce Eau de Parfum", "Rose the One"])
G['dior'].setdefault('U',[]).extend(["Bois d'Argent Eau de Parfum"])
G['givenchy'].setdefault('F',[]).extend(["L'Interdit Elixir"])
G['hermes'].setdefault('M',[]).extend(["Terre d'Hermès Eau de Parfum Intense"])
G['jpg'].setdefault('U',[]).extend(["Gaultier² (2022)"])
G['jpg'].setdefault('F',[]).extend(["Ma Dame (2008) Eau de Toilette"])
G['lelabo'].setdefault('Q',[]).extend(["Ambrette 9 Eau de Parfum", "Oud 27 Eau de Parfum", "Poivre 23", "Cuir 28", "Benjoin 19", "Aldehyde 44", "Osmanthus 19", "Citron 28", "Coriandre 39", "Tubereuse 40"])
G['lv'].setdefault('Q',[]).extend(["eLVes", "Tea Storm", "Myriad", "Pur Oud", "Fantasmagory", "Apogée", "Moon Tale", "Ink Mark"])
G['lv'].setdefault('F',[]).extend(["Heures d'Absence (2020)"])
G['moltonbrown'].setdefault('Q',[]).extend(["Neon Amber Eau de Parfum"])
G['montblanc'].setdefault('Q',[]).extend(["Legend pour Femme", "Explorer Infinite", "Emblem Intense", "Signature Elixir", "Vetiver Glacier", "Legend Elixir", "Femme Individuelle", "Lady Emblem", "Lady Emblem L'Eau", "Neroli Letters", "Starwalker Extreme", "Emblem Absolu", "Legend Special Edition 2012", "Individuel Tonic", "Femme Individuelle Special Edition Soul & Senses", "Présence Cool"])
G['montblanc'].setdefault('F',[]).extend(["Femme de Montblanc Eau de Parfum"])
G['montblanc'].setdefault('U',[]).extend(["Star Oud"])
G['prada'].setdefault('Q',[]).extend(["Paradigme Le Parfum", "Paradoxe Radical Essence"])
G['rabanne'].setdefault('Q',[]).extend(["1 Million Black"])
G['tf'].setdefault('Q',[]).extend(["Café Rose (2023)"])
G['tiffany'].setdefault('Q',[]).extend(["Trueste"])
G['tommy'].setdefault('Q',[]).extend(["TH Bold", "Eau de Prep Tommy"])
G['valentino'].setdefault('Q',[]).extend(["Valentino Uomo Born in Roma Purple Melancholia", "Vendetta Uomo", "Valentino Donna Born in Roma Purple Melancholia", "Valentino Uomo Born in Roma Ivory", "Rock 'n Rose Eau de Parfum", "Valentino Uomo Born In Roma Ruby", "Punk romantic"])
G['xerjoff'].setdefault('Q',[]).extend(["Tony Iommi Deified"])
G['ysl'].setdefault('Q',[]).extend(["Libre Vanille Couture"])
