# =============================================================================
#                      COURS PYTHON : LES DICTIONNAIRES
#                          BTS SIO - Première année
# =============================================================================
#
# Prérequis : variables, chaînes de caractères, opérateurs,
#             conditions (if / elif / else), boucles (for / while), listes.
#
# Objectifs :
#   - Comprendre ce qu'est un dictionnaire et quand l'utiliser
#   - Créer, lire, modifier et supprimer des éléments
#   - Parcourir un dictionnaire avec une boucle
#   - Comprendre l'unpacking (déballage ou décomposition) des paires clé / valeur
#   - Combiner dictionnaires et listes pour représenter des données réelles
#   - Éviter les pièges classiques
#
# Convention : sous chaque affichage, le commentaire  # Affiche : ...
#              indique le résultat attendu dans la console.
#
# Conseil : exécutez ce fichier, puis comparez ce qui s'affiche avec
#           les résultats attendus indiqués en commentaire.
# =============================================================================


# -----------------------------------------------------------------------------
# 1. QU'EST-CE QU'UN DICTIONNAIRE ?
# -----------------------------------------------------------------------------
# Une LISTE range des valeurs à des positions numérotées (index 0, 1, 2...).
# Un DICTIONNAIRE range des valeurs associées à des CLÉS que l'on choisit.
#
# On parle de paires « clé : valeur ».
# C'est comme un vrai dictionnaire : le mot (clé) donne accès à sa définition
# (valeur). Ou comme un annuaire : le nom (clé) donne accès au numéro (valeur).
#
# Comparaison :
#   Liste       : eleve = ["Alice", 19, "SIO"]          -> eleve[0] vaut "Alice"
#   Dictionnaire: eleve = {"nom": "Alice", "age": 19}   -> eleve["nom"] vaut "Alice"
#
# Avec un dictionnaire, le code est plus lisible : eleve["age"] est beaucoup
# plus parlant que eleve[1].

print("=" * 60)
print("1. Liste ou dictionnaire ?")
print("=" * 60)

eleve_liste = ["Alice", 19, "SIO"]
eleve_dict = {"nom": "Alice", "age": 19, "section": "SIO"}

print("Avec une liste       :", eleve_liste[1])     # Que représente l'index 1 ?
# Affiche : Avec une liste       : 19

print("Avec un dictionnaire :", eleve_dict["age"])  # Ici, c'est évident !
# Affiche : Avec un dictionnaire : 19


# -----------------------------------------------------------------------------
# 2. CRÉER UN DICTIONNAIRE
# -----------------------------------------------------------------------------
# On utilise des accolades { }.
# Chaque élément s'écrit  clé: valeur  et les éléments sont séparés par des virgules.

print()
print("=" * 60)
print("2. Création")
print("=" * 60)

# Dictionnaire vide (deux écritures équivalentes)
mon_dict = {}
mon_dict_bis = dict()
print("Dictionnaire vide :", mon_dict, mon_dict_bis)
# Affiche : Dictionnaire vide : {} {}

# Dictionnaire rempli
produit = {
    "reference": "CLV-042",
    "designation": "Clavier mécanique",
    "prix": 79.90,
    "en_stock": True,
}
print("Produit :", produit)
# Affiche : Produit : {'reference': 'CLV-042', 'designation': 'Clavier mécanique', 'prix': 79.9, 'en_stock': True}
# Remarque : Python affiche 79.9 et non 79.90 (le zéro final est inutile pour un nombre).

# On peut aussi écrire dict(cle=valeur, ...) quand les clés sont des mots simples
serveur = dict(nom="srv-web01", ip="192.168.1.10", port=443)
print("Serveur :", serveur)
# Affiche : Serveur : {'nom': 'srv-web01', 'ip': '192.168.1.10', 'port': 443}

# --- Quels types pour les CLÉS ? ---
# Une clé doit être d'un type NON MODIFIABLE : str, int, float, bool...
# Une LISTE ne peut PAS être une clé (elle est modifiable).
#   {[1, 2]: "test"}
#   Résultat attendu : TypeError: unhashable type: 'list'
# En pratique, on utilise très souvent des chaînes de caractères ou des entiers.

# --- Quels types pour les VALEURS ? ---
# N'importe lesquels : nombres, chaînes, booléens, listes, autres dictionnaires...
notes_alice = {"maths": [12, 15, 9], "anglais": [14, 16]}
print("Notes d'Alice :", notes_alice)
# Affiche : Notes d'Alice : {'maths': [12, 15, 9], 'anglais': [14, 16]}

# --- Les clés sont UNIQUES ---
# Si on écrit deux fois la même clé, la deuxième valeur ÉCRASE la première.
# Aucune erreur n'est signalée : attention !
doublon = {"couleur": "rouge", "taille": "M", "couleur": "bleu"}
print("Clé en double :", doublon)
# Affiche : Clé en double : {'couleur': 'bleu', 'taille': 'M'}

# Piège : pour Python, True vaut 1 et False vaut 0.
# Les clés 1 et True sont donc considérées comme LA MÊME clé !
piege = {1: "un", True: "vrai"}
print("Piège 1 / True :", piege)
# Affiche : Piège 1 / True : {1: 'vrai'}
# (la clé 1 est conservée, mais sa valeur a été écrasée par "vrai")

# --- L'ordre ---
# Depuis Python 3.7, un dictionnaire conserve l'ordre d'insertion des éléments.
# Mais on n'accède JAMAIS à un élément par sa position :
#   produit[0]
#   Résultat attendu : KeyError: 0   (Python cherche une CLÉ qui vaut 0)


# -----------------------------------------------------------------------------
# 3. ACCÉDER À UNE VALEUR
# -----------------------------------------------------------------------------

print()
print("=" * 60)
print("3. Accès aux valeurs")
print("=" * 60)

# Syntaxe :  dictionnaire[cle]
print("Désignation :", produit["designation"])
# Affiche : Désignation : Clavier mécanique

print("Prix        :", produit["prix"])
# Affiche : Prix        : 79.9

# Si la clé n'existe pas -> erreur, le programme s'arrête !
#   print(produit["couleur"])
#   Résultat attendu : KeyError: 'couleur'

# Solution 1 : tester l'existence de la clé avec l'opérateur  in
if "couleur" in produit:
    print("Couleur :", produit["couleur"])
else:
    print("Ce produit n'a pas de couleur renseignée.")
# Affiche : Ce produit n'a pas de couleur renseignée.

# 'in' teste les CLÉS, pas les valeurs :
print("'prix' in produit      ?", "prix" in produit)
# Affiche : 'prix' in produit      ? True

print("79.90 in produit       ?", 79.90 in produit)
# Affiche : 79.90 in produit       ? False   (79.90 est une valeur, pas une clé)

print("'stock' not in produit ?", "stock" not in produit)
# Affiche : 'stock' not in produit ? True

# Solution 2 : la méthode .get(cle, valeur_par_defaut)
# Elle renvoie la valeur si la clé existe, sinon la valeur par défaut
# (ou None si on n'en précise pas). Elle ne provoque JAMAIS d'erreur.
print("get('prix')               :", produit.get("prix"))
# Affiche : get('prix')               : 79.9

print("get('couleur')            :", produit.get("couleur"))
# Affiche : get('couleur')            : None

print("get('couleur', 'inconnue'):", produit.get("couleur", "inconnue"))
# Affiche : get('couleur', 'inconnue'): inconnue

# Nombre d'éléments (de paires clé : valeur) avec len()
print("Nombre d'éléments :", len(produit))
# Affiche : Nombre d'éléments : 4


# -----------------------------------------------------------------------------
# 4. AJOUTER ET MODIFIER
# -----------------------------------------------------------------------------
# La même syntaxe sert pour ajouter ET modifier :
#   - si la clé n'existe pas -> elle est AJOUTÉE
#   - si la clé existe déjà  -> sa valeur est REMPLACÉE

print()
print("=" * 60)
print("4. Ajout et modification")
print("=" * 60)

produit["couleur"] = "noir"          # Ajout (la clé n'existait pas)
print("Après ajout        :", produit)
# Affiche : Après ajout        : {'reference': 'CLV-042', 'designation': 'Clavier mécanique', 'prix': 79.9, 'en_stock': True, 'couleur': 'noir'}

produit["prix"] = 69.90              # Modification (la clé existait)
print("Après modification :", produit)
# Affiche : Après modification : {'reference': 'CLV-042', 'designation': 'Clavier mécanique', 'prix': 69.9, 'en_stock': True, 'couleur': 'noir'}

# On peut utiliser les opérateurs habituels sur la valeur.
# round(..., 2) arrondit à 2 décimales : sans lui, les calculs sur les nombres
# à virgule donneraient ici 59.900000000000006 (imprécision normale des float).
produit["prix"] = round(produit["prix"] - 10, 2)
print("Après remise de 10 :", produit["prix"])
# Affiche : Après remise de 10 : 59.9

# Ajouter / modifier plusieurs éléments d'un coup avec .update()
produit.update({"garantie": "2 ans", "en_stock": False})
print("Après update       :", produit)
# Affiche : Après update       : {'reference': 'CLV-042', 'designation': 'Clavier mécanique', 'prix': 59.9, 'en_stock': False, 'couleur': 'noir', 'garantie': '2 ans'}
# ('en_stock' a été modifiée, 'garantie' a été ajoutée à la fin)

# Fusionner deux dictionnaires dans un NOUVEAU dictionnaire avec |
# (Python 3.9 minimum). En cas de clé commune, c'est la valeur de droite qui gagne.
config_defaut = {"theme": "clair", "langue": "fr", "taille_police": 12}
config_utilisateur = {"theme": "sombre"}
config = config_defaut | config_utilisateur
print("Configuration finale :", config)
# Affiche : Configuration finale : {'theme': 'sombre', 'langue': 'fr', 'taille_police': 12}


# -----------------------------------------------------------------------------
# 5. SUPPRIMER DES ÉLÉMENTS
# -----------------------------------------------------------------------------

print()
print("=" * 60)
print("5. Suppression")
print("=" * 60)

panier = {"pommes": 6, "poires": 3, "bananes": 5, "kiwis": 2}
print("Panier de départ :", panier)
# Affiche : Panier de départ : {'pommes': 6, 'poires': 3, 'bananes': 5, 'kiwis': 2}

# del : supprime la paire. KeyError si la clé n'existe pas !
del panier["poires"]
print("Après del poires :", panier)
# Affiche : Après del poires : {'pommes': 6, 'bananes': 5, 'kiwis': 2}

# .pop(cle) : supprime la paire ET renvoie la valeur supprimée
quantite = panier.pop("bananes")
print("Bananes retirées :", quantite, "->", panier)
# Affiche : Bananes retirées : 5 -> {'pommes': 6, 'kiwis': 2}

# .pop(cle, defaut) : pas d'erreur si la clé n'existe pas, renvoie defaut
quantite = panier.pop("ananas", 0)
print("Ananas retirés   :", quantite, "->", panier)
# Affiche : Ananas retirés   : 0 -> {'pommes': 6, 'kiwis': 2}

# Sans valeur par défaut, une clé absente provoque une erreur :
#   panier.pop("ananas")
#   Résultat attendu : KeyError: 'ananas'

# Pour éviter l'erreur avec del, on teste d'abord avec in
if "cerises" in panier:
    del panier["cerises"]
else:
    print("Pas de cerises dans le panier, rien à supprimer.")
# Affiche : Pas de cerises dans le panier, rien à supprimer.

# .clear() : vide entièrement le dictionnaire
panier.clear()
print("Après clear      :", panier)
# Affiche : Après clear      : {}


# -----------------------------------------------------------------------------
# 6. PARCOURIR UN DICTIONNAIRE AVEC UNE BOUCLE
# -----------------------------------------------------------------------------

print()
print("=" * 60)
print("6. Parcours")
print("=" * 60)

stock = {"clavier": 12, "souris": 30, "ecran": 0, "casque": 7}

# 6.1 Parcourir les CLÉS (comportement par défaut d'un for)
print("--- Les clés ---")
for article in stock:
    print(article)
# Affiche :
# clavier
# souris
# ecran
# casque

# Équivalent, mais plus explicite : .keys()
for article in stock.keys():
    print("Article :", article)
# Affiche :
# Article : clavier
# Article : souris
# Article : ecran
# Article : casque

# 6.2 Parcourir les VALEURS avec .values()
print("--- Les valeurs ---")
total = 0
for quantite in stock.values():
    total = total + quantite
print("Quantité totale en stock :", total)
# Affiche : Quantité totale en stock : 49   (12 + 30 + 0 + 7)

# 6.3 Parcourir les CLÉS ET les VALEURS avec .items()
# Les tuples n'ont pas encore été étudiés : aucun prérequis sur ce type
# de données n'est nécessaire ici.
# Commençons avec une LISTE, que vous connaissez déjà :
paire_exemple = ["clavier", 12]
article, quantite = paire_exemple
print("Exemple de décomposition :", article, quantite)
# Affiche : Exemple de décomposition : clavier 12
# Cette affectation est équivalente à :
#   article = paire_exemple[0]
#   quantite = paire_exemple[1]
# QUE SIGNIFIE LE MOT ANGLAIS « UNPACKING » ?
# En anglais, "to pack" signifie emballer ou faire un paquet.
# "To unpack" signifie déballer, ouvrir un paquet pour en sortir le contenu.
# Le préfixe "un-" exprime ici l'action inverse.
# "Unpacking" signifie donc littéralement « déballage ».
#
# Imaginez un colis contenant un clavier et une souris : on ouvre le colis
# et on range chacun des deux objets à sa place.
# En Python, le colis peut être une liste contenant plusieurs valeurs.
# Déballer cette liste consiste à affecter ses éléments à des variables
# distinctes, dans le même ordre, sans avoir à écrire leurs indices.
# Exemple : article, quantite = ["clavier", 12]
#   article reçoit "clavier" (premier élément) ; quantite reçoit 12 (second).
# La liste d'origine n'est ni vidée ni modifiée par cette opération.
# Ici, il faut exactement deux éléments pour deux variables, sinon Python
# déclenche une ValueError (nombre de valeurs incompatible).
# Dans ce cours, on utilisera également le terme « décomposition ».
#
# Appliquons maintenant ce principe aux dictionnaires.
# .items() fournit successivement des paires (clé, valeur).
# Python appelle chacune de ces paires un tuple : ici, il suffit de savoir
# qu'il contient deux éléments dans un ordre précis, comme notre liste
# d'exemple. Contrairement à une liste, ses éléments ne sont pas remplaçables.
# Les tuples seront étudiés dans un cours ultérieur.
# Observons ce que fournit .items() :
print("Paires du stock :", list(stock.items()))
# Affiche : Paires du stock : [('clavier', 12), ('souris', 30), ('ecran', 0), ('casque', 7)]
# Les parenthèses représentent les paires ; les crochets entourent la liste.
#
# Sans unpacking, on peut utiliser les connaissances déjà acquises :
#   for article in stock:
#       quantite = stock[article]
#       print(article, quantite)
# Avec .items(), Python fournit directement la clé ET sa valeur.
# Avec unpacking, Python réalise ces deux affectations à chaque tour :
#   Tour 1 : article = "clavier" ; quantite = 12
#   Tour 2 : article = "souris"  ; quantite = 30
#   Tour 3 : article = "ecran"   ; quantite = 0
#   Tour 4 : article = "casque"  ; quantite = 7
# ATTENTION : for article, quantite in stock: ne convient pas, car parcourir
# directement stock fournit uniquement les clés, et non les paires.
# .keys() fournit les clés seules et .values() les valeurs seules : une
# seule variable suffit dans les exemples 6.1 et 6.2.
# Rappel : {article:<10} aligne le texte à gauche sur 10 caractères.
print("--- Clés et valeurs ---")
for article, quantite in stock.items():
    if quantite == 0:
        print(f"{article:<10} : RUPTURE DE STOCK")
    else:
        print(f"{article:<10} : {quantite} unité(s)")
# Affiche :
# clavier    : 12 unité(s)
# souris     : 30 unité(s)
# ecran      : RUPTURE DE STOCK
# casque     : 7 unité(s)

# Remarque : keys(), values() et items() ne renvoient pas de vraies listes.
# Si on a besoin d'une liste (pour utiliser un index, trier...), on convertit :
liste_articles = list(stock.keys())
print("Liste des articles :", liste_articles)
# Affiche : Liste des articles : ['clavier', 'souris', 'ecran', 'casque']

print("Articles triés     :", sorted(stock))   # sorted() trie les clés
# Affiche : Articles triés     : ['casque', 'clavier', 'ecran', 'souris']

# Sans conversion, on obtient un objet particulier :
print(stock.keys())
# Affiche : dict_keys(['clavier', 'souris', 'ecran', 'casque'])

# ATTENTION : on ne doit PAS ajouter ou supprimer de clés dans un dictionnaire
# pendant qu'on le parcourt.
#   Résultat attendu : RuntimeError: dictionary changed size during iteration
# On parcourt alors une copie de la liste des clés :
for article in list(stock.keys()):
    if stock[article] == 0:
        del stock[article]
print("Stock sans les ruptures :", stock)
# Affiche : Stock sans les ruptures : {'clavier': 12, 'souris': 30, 'casque': 7}


# -----------------------------------------------------------------------------
# 7. COPIER UN DICTIONNAIRE : LE PIÈGE DE L'AFFECTATION
# -----------------------------------------------------------------------------
# Comme pour les listes, écrire  b = a  ne crée PAS de copie :
# a et b désignent le MÊME dictionnaire en mémoire.

print()
print("=" * 60)
print("7. Copie")
print("=" * 60)

original = {"login": "admin", "droits": "lecture"}

meme_objet = original            # PAS une copie !
meme_objet["droits"] = "écriture"
print("original après modif de meme_objet :", original)
# Affiche : original après modif de meme_objet : {'login': 'admin', 'droits': 'écriture'}
# -> 'original' a été modifié alors qu'on a touché à 'meme_objet' !

vraie_copie = original.copy()    # Vraie copie
vraie_copie["droits"] = "aucun"
print("original après modif de vraie_copie:", original)
# Affiche : original après modif de vraie_copie: {'login': 'admin', 'droits': 'écriture'}
# -> 'original' n'a pas changé (il vaut toujours 'écriture' depuis l'étape précédente)

print("vraie_copie                         :", vraie_copie)
# Affiche : vraie_copie                         : {'login': 'admin', 'droits': 'aucun'}


# -----------------------------------------------------------------------------
# 8. DICTIONNAIRES ET LISTES : REPRÉSENTER DES DONNÉES RÉELLES
# -----------------------------------------------------------------------------
# C'est ici que les dictionnaires deviennent vraiment puissants.
# Ces structures ressemblent beaucoup au format JSON, très utilisé en
# développement web et dans les API (vous le retrouverez souvent en SIO).

print()
print("=" * 60)
print("8. Structures imbriquées")
print("=" * 60)

# 8.1 Un dictionnaire dont une valeur est une LISTE
etudiant = {
    "nom": "Martin",
    "prenom": "Léa",
    "option": "SLAM",
    "notes": [14, 9.5, 17, 12],
}
etudiant["notes"].append(15)       # On manipule la liste comme d'habitude
moyenne = sum(etudiant["notes"]) / len(etudiant["notes"])
print(f"{etudiant['prenom']} {etudiant['nom']} ({etudiant['option']}) "
      f"- moyenne : {moyenne:.2f}")
# Affiche : Léa Martin (SLAM) - moyenne : 13.50   (67.5 / 5)

# 8.2 Une LISTE de dictionnaires (comme les lignes d'une table SQL)
classe = [
    {"nom": "Martin", "option": "SLAM", "moyenne": 13.5},
    {"nom": "Durand", "option": "SISR", "moyenne": 11.2},
    {"nom": "Petit",  "option": "SLAM", "moyenne": 15.8},
    {"nom": "Moreau", "option": "SISR", "moyenne": 8.9},
]

print("--- Étudiants en SLAM ---")
for eleve in classe:
    if eleve["option"] == "SLAM":
        print(eleve["nom"], ":", eleve["moyenne"])
# Affiche :
# Martin : 13.5
# Petit : 15.8

# Recherche de la meilleure moyenne
# On suppose initialement que le premier élève est le meilleur.
# meilleur désigne le dictionnaire du premier élève, sans le copier.
meilleur = classe[0]
for eleve in classe:
    if eleve["moyenne"] > meilleur["moyenne"]:
        # Affectation par référence (voir section 7) :
        # meilleur et eleve désignent le même dictionnaire en mémoire.
        # Aucun nouveau dictionnaire n'est créé.
        meilleur = eleve

        # Autre possibilité : meilleur = eleve.copy()
        # Cette instruction créerait un nouveau dictionnaire (copie superficielle).
        # Elle serait utile pour modifier les champs simples de meilleur
        # sans modifier le dictionnaire de l'élève dans classe.
        # Dans ce cas, il faudrait aussi initialiser meilleur avec
        # classe[0].copy(), au cas où le premier élève serait le meilleur.
        # Attention : les listes ou dictionnaires imbriqués resteraient
        # partagés avec l'original, même avec .copy().
        # Ici, aucune copie n'est nécessaire : on consulte les données
        # sans les modifier.
print("Meilleure moyenne :", meilleur["nom"], "avec", meilleur["moyenne"])
# Affiche : Meilleure moyenne : Petit avec 15.8

# 8.3 Un dictionnaire de dictionnaires
reseau = {
    "srv-web": {"ip": "192.168.1.10", "os": "Debian", "actif": True},
    "srv-bdd": {"ip": "192.168.1.20", "os": "Ubuntu", "actif": False},
}
# On enchaîne les crochets pour descendre dans la structure
print("IP du serveur web :", reseau["srv-web"]["ip"])
# Affiche : IP du serveur web : 192.168.1.10

# Nouvel exemple d'unpacking : chaque paire contient ici un nom (str)
# et un dictionnaire complet, et non une simple quantité.
# Au premier tour, Python réalise l'équivalent de :
#   nom = "srv-web"
#   infos = {"ip": "192.168.1.10", "os": "Debian", "actif": True}
# nom reçoit la clé ; infos reçoit tout le dictionnaire associé.
# L'unpacking ne décompose pas automatiquement le dictionnaire interne :
# on accède à ses valeurs avec infos["ip"], infos["os"], infos["actif"].
for nom, infos in reseau.items():
    etat = "en ligne" if infos["actif"] else "hors ligne"
    print(f"{nom} ({infos['ip']}, {infos['os']}) : {etat}")
# Affiche :
# srv-web (192.168.1.10, Debian) : en ligne
# srv-bdd (192.168.1.20, Ubuntu) : hors ligne

# Ajouter un nouveau serveur
reseau["srv-mail"] = {"ip": "192.168.1.30", "os": "Debian", "actif": True}
print("Nombre de serveurs :", len(reseau))
# Affiche : Nombre de serveurs : 3


# -----------------------------------------------------------------------------
# 9. CAS D'USAGE CLASSIQUE : COMPTER DES OCCURRENCES
# -----------------------------------------------------------------------------
# Un dictionnaire est l'outil idéal pour compter : la clé est l'élément,
# la valeur est le nombre de fois où on l'a rencontré.

print()
print("=" * 60)
print("9. Compter des occurrences")
print("=" * 60)

phrase = "le chat et le chien et le lapin"
compteur = {}

for mot in phrase.split():
    if mot in compteur:
        compteur[mot] = compteur[mot] + 1
    else:
        compteur[mot] = 1
print("Avec if / else :", compteur)
# Affiche : Avec if / else : {'le': 3, 'chat': 1, 'et': 2, 'chien': 1, 'lapin': 1}

# Version plus courte grâce à .get() : si la lettre est absente, on part de 0
compteur_lettres = {}
for lettre in "informatique":
    compteur_lettres[lettre] = compteur_lettres.get(lettre, 0) + 1
print("Avec get()     :", compteur_lettres)
# Affiche : Avec get()     : {'i': 2, 'n': 1, 'f': 1, 'o': 1, 'r': 1, 'm': 1, 'a': 1, 't': 1, 'q': 1, 'u': 1, 'e': 1}


# -----------------------------------------------------------------------------
# 10. AIDE-MÉMOIRE
# -----------------------------------------------------------------------------
#
#  d = {}                     Créer un dictionnaire vide
#  d = {"a": 1, "b": 2}       Créer un dictionnaire rempli
#  d["a"]                     Lire une valeur (KeyError si clé absente)
#  d.get("a", defaut)         Lire une valeur sans risque d'erreur
#  d["c"] = 3                 Ajouter ou modifier
#  d.update({"c": 3})         Ajouter / modifier plusieurs éléments
#  d1 | d2                    Fusionner dans un nouveau dict (Python 3.9+)
#  del d["a"]                 Supprimer (KeyError si clé absente)
#  d.pop("a", defaut)         Supprimer et récupérer la valeur
#  d.clear()                  Vider
#  "a" in d                   Tester si une CLÉ existe
#  len(d)                     Nombre de paires clé : valeur
#  d.keys()                   Les clés
#  d.values()                 Les valeurs
#  d.items()                  Les paires (clé, valeur) sous forme de tuples
#  for cle, valeur in d.items():  Déballage (unpacking) de chaque paire dans deux variables
#  cle, valeur = ["a", 1]      Décomposition d’une liste : cle = "a", valeur = 1
#  d.copy()                   Copier (b = a ne copie pas !)
#
#  Les clés : uniques, de type non modifiable (str, int...), jamais de liste.
#  Les valeurs : de n'importe quel type.
# -----------------------------------------------------------------------------


# =============================================================================
#                               EXERCICES
# =============================================================================
#
# Exercice 1 - Annuaire
#   a) Créez un dictionnaire 'annuaire' contenant 3 personnes (nom -> numéro).
#   b) Ajoutez une 4e personne, puis modifiez le numéro de la première.
#   c) Demandez un nom à l'utilisateur avec input() et affichez son numéro,
#      ou "Contact introuvable" s'il n'existe pas.
#
# Exercice 2 - Inventaire
#   À partir de :
#       inventaire = {"ram": 15, "ssd": 4, "cable_rj45": 50, "switch": 0}
#   a) Affichez chaque article et sa quantité, une ligne par article.
#   b) Affichez la liste des articles dont la quantité est inférieure à 5.
#   c) Calculez la quantité totale de matériel.
#
# Exercice 3 - Traduction
#   Créez un dictionnaire français -> anglais d'au moins 5 mots, puis traduisez
#   mot à mot la phrase "le chat mange la souris". Un mot absent du
#   dictionnaire est affiché entre crochets, par exemple [mange].
#
# Exercice 4 - Gestion de comptes (liste de dictionnaires)
#   À partir de :
#       comptes = [
#           {"login": "jdupont", "role": "admin", "actif": True},
#           {"login": "mlaurent", "role": "user", "actif": False},
#           {"login": "pmartin", "role": "user", "actif": True},
#       ]
#   a) Affichez les logins des comptes actifs.
#   b) Comptez le nombre de comptes par rôle dans un dictionnaire
#      (résultat attendu : {'admin': 1, 'user': 2}).
#   c) Désactivez le compte "pmartin".
#
# Exercice 5 - Inversion (bonus)
#   À partir de  codes = {"FR": "France", "DE": "Allemagne", "ES": "Espagne"},
#   construisez le dictionnaire inverse : {"France": "FR", ...}.
#
# =============================================================================


# =============================================================================
#                     CORRECTIONS (à consulter après avoir cherché !)
# =============================================================================

print()
print("=" * 60)
print("CORRECTIONS DES EXERCICES")
print("=" * 60)

# --- Exercice 1 ---
print("--- Exercice 1 ---")
annuaire = {"Alice": "0601020304", "Bob": "0605060708", "Chloé": "0611121314"}
annuaire["David"] = "0622232425"
annuaire["Alice"] = "0699999999"
print(annuaire)
# Affiche : {'Alice': '0699999999', 'Bob': '0605060708', 'Chloé': '0611121314', 'David': '0622232425'}
# (Alice garde sa place en tête : modifier une valeur ne change pas l'ordre)

# Pour la question c), décommentez les lignes suivantes :
# nom = input("Nom recherché : ")
# print(annuaire.get(nom, "Contact introuvable"))
# Si on saisit Bob   -> Affiche : 0605060708
# Si on saisit Zoé   -> Affiche : Contact introuvable

# --- Exercice 2 ---
print("--- Exercice 2 ---")
inventaire = {"ram": 15, "ssd": 4, "cable_rj45": 50, "switch": 0}
# Unpacking : article reçoit la clé et quantite reçoit la valeur.
# Premier tour : article = "ram" ; quantite = 15.
for article, quantite in inventaire.items():
    print(article, ":", quantite)
# Affiche :
# ram : 15
# ssd : 4
# cable_rj45 : 50
# switch : 0

stock_faible = []
# L'unpacking donne accès simultanément au nom de l'article à conserver
# et à la quantité à tester. Par exemple : article = "ssd" ; quantite = 4.
for article, quantite in inventaire.items():
    if quantite < 5:
        stock_faible.append(article)
print("Stock faible :", stock_faible)
# Affiche : Stock faible : ['ssd', 'switch']

total = 0
for quantite in inventaire.values():
    total += quantite
print("Total :", total)
# Affiche : Total : 69   (15 + 4 + 50 + 0)

# --- Exercice 3 ---
print("--- Exercice 3 ---")
fr_en = {"le": "the", "la": "the", "chat": "cat", "souris": "mouse", "chien": "dog"}
traduction = ""
for mot in "le chat mange la souris".split():
    if mot in fr_en:
        traduction += fr_en[mot] + " "
    else:
        traduction += "[" + mot + "] "
print(traduction.strip())
# Affiche : the cat [mange] the mouse

# --- Exercice 4 ---
print("--- Exercice 4 ---")
comptes = [
    {"login": "jdupont", "role": "admin", "actif": True},
    {"login": "mlaurent", "role": "user", "actif": False},
    {"login": "pmartin", "role": "user", "actif": True},
]
for compte in comptes:
    if compte["actif"]:
        print("Actif :", compte["login"])
# Affiche :
# Actif : jdupont
# Actif : pmartin

par_role = {}
for compte in comptes:
    role = compte["role"]
    par_role[role] = par_role.get(role, 0) + 1
print("Comptes par rôle :", par_role)
# Affiche : Comptes par rôle : {'admin': 1, 'user': 2}

for compte in comptes:
    if compte["login"] == "pmartin":
        compte["actif"] = False
print("Après désactivation :", comptes)
# Affiche : Après désactivation : [{'login': 'jdupont', 'role': 'admin', 'actif': True}, {'login': 'mlaurent', 'role': 'user', 'actif': False}, {'login': 'pmartin', 'role': 'user', 'actif': False}]

# --- Exercice 5 ---
print("--- Exercice 5 ---")
codes = {"FR": "France", "DE": "Allemagne", "ES": "Espagne"}
inverse = {}
# Unpacking : code reçoit la clé ("FR") et pays la valeur ("France").
# On inverse ensuite leur rôle : pays devient la clé du nouveau dictionnaire
# et code devient sa valeur. L'unpacking lui-même n'inverse pas les éléments.
for code, pays in codes.items():
    inverse[pays] = code
print(inverse)
# Affiche : {'France': 'FR', 'Allemagne': 'DE', 'Espagne': 'ES'}
