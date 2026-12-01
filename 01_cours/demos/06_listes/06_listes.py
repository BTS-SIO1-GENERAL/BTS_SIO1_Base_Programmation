# ============================================================================
# PYTHON - LES LISTES
# BTS SIO - 1re année - Cours d'initiation
# ============================================================================
# Objectifs :
# _ Comprendre ce qu'est une liste et savoir en créer une.
# _ Distinguer les objets mutables et immuables.
# _ Faire le lien avec les tableaux d'autres langages.
# _ Accéder aux éléments, trier, ajouter, supprimer et parcourir une liste.
# _ Comprendre et utiliser progressivement les compréhensions de listes.
#
# Les lignes qui commencent par # sont des COMMENTAIRES : Python ne les exécute
# pas. Les résultats attendus sont indiqués dans ces commentaires.
# ============================================================================


# 1. DÉFINITION ET CRÉATION D'UNE LISTE
# ----------------------------------------------------------------------------
# Une liste est une structure de données qui permet de STOCKER plusieurs
# valeurs, dans un ordre déterminé, au sein d'une seule variable.
#
# _ Une liste s'écrit avec des crochets : [valeur1, valeur2, ...].
# _ Elle peut être vide : [].
# _ Elle accepte différents types de valeurs : int, str, bool, liste, etc.
# _ Elle conserve l'ordre de ses éléments.
# _ Elle peut contenir des valeurs identiques (doublons).
# _ Ses éléments sont repérés par des INDICES, qui commencent à 0.

ma_variable = [1, 2, 3, 'Blabla', True, ['a', True, 25]]
print(ma_variable)
# Résultat : [1, 2, 3, 'Blabla', True, ['a', True, 25]]

liste_vide = []
print(liste_vide)
# Résultat : []


# 2. LISTE MUTABLE ET OBJETS IMMUABLES
# ----------------------------------------------------------------------------
# MUTABLE signifie « modifiable après sa création ».
# Une liste est MUTABLE : on peut modifier, ajouter ou retirer ses éléments.
#
# IMMUABLE (immutable) signifie « non modifiable après sa création ».
# Les nombres (int), chaînes (str) et tuples sont des exemples d'objets
# immuables. Une opération peut produire un NOUVEL objet, mais elle ne change
# pas l'objet immuable existant.

fruits = ['pomme', 'poire']
fruits[0] = 'banane'  # Modification d'un élément de la liste existante.
print(fruits)
# Résultat : ['banane', 'poire']

mot = 'chat'
# mot[0] = 'r'  # ERREUR : TypeError (une chaîne est immuable).
mot = 'r' + mot[1:]  # On construit une nouvelle chaîne puis on la réaffecte.
print(mot)
# Résultat : rat

# Attention : « mutable » ne veut PAS dire que les éléments contenus dans
# la liste sont tous mutables. La liste peut changer même si elle contient
# des nombres ou des chaînes, qui sont eux-mêmes immuables.


# 3. LISTES PYTHON ET TABLEAUX DANS D'AUTRES LANGAGES
# ----------------------------------------------------------------------------
# Le mot TABLEAU désigne généralement des valeurs organisées et accessibles
# par indice. Une liste Python ressemble à un tableau, mais ce n'est pas
# exactement la même structure que dans tous les autres langages.
#
# Python     : liste [10, 20, 30] ; taille modifiable, types mélangeables.
# JavaScript : Array [10, 20, 30] ; taille modifiable, types mélangeables.
# Java       : tableau int[] {10, 20, 30} ; taille fixe et type déclaré.
#              ArrayList<Integer> est plus proche d'une liste Python pour
#              l'ajout et la suppression d'éléments.
# PHP        : tableau [10, 20, 30] ; taille modifiable, peut aussi utiliser
#              des clés associatives (exemple : ['nom' => 'Ada']).
#
# Point commun de ces exemples numériques : accès par indice à partir de 0.
# Différence importante : un tableau Java classique ne peut pas être agrandi
# directement, tandis qu'une liste Python accepte append() et extend().
#
# TABLEAU À UNE DIMENSION : une seule suite de valeurs indexées.
# On parle souvent de VECTEUR pour une structure à une dimension, notamment
# en mathématiques. Mais une liste Python n'est pas nécessairement un vecteur
# mathématique : elle peut contenir des textes et des objets variés.

notes = [12, 15, 9]  # Une dimension : notes[indice].
print(notes[1])
# Résultat : 15

# TABLEAU À DEUX DIMENSIONS : lignes et colonnes.
# On parle de MATRICE quand les valeurs sont disposées en lignes et colonnes,
# notamment en mathématiques. En Python de base, on la représente souvent
# par une liste de listes. Les listes internes peuvent avoir des tailles
# différentes : on n'a alors pas une matrice rectangulaire.

matrice = [
    [1, 2, 3],
    [4, 5, 6]
]
print(matrice[1][2])  # Ligne d'indice 1, colonne d'indice 2.
# Résultat : 6


# 4. AFFICHER ET ACCÉDER AUX ÉLÉMENTS
# ----------------------------------------------------------------------------
# print(liste) affiche la liste complète.
# liste[indice] affiche ou récupère l'élément à la position demandée.
# Indices de ma_variable : 0, 1, 2, 3, 4, 5.

print(ma_variable[0])
# Résultat : 1

print(ma_variable[3])
# Résultat : Blabla

# Une liste peut contenir une AUTRE liste : c'est une liste imbriquée.
# ma_variable[5] désigne ['a', True, 25].
# ma_variable[5][2] désigne son élément d'indice 2, c'est-à-dire 25.
print(ma_variable[5][2])
# Résultat : 25

# Accéder à un indice inexistant déclenche une IndexError.
# print(ma_variable[99])  # ERREUR : IndexError: list index out of range.


# 5. TRIER UNE LISTE : sort() ET sorted()
# ----------------------------------------------------------------------------
mes_nombres = [1, 4, 5, 2, 3]
print(mes_nombres)
# Résultat : [1, 4, 5, 2, 3]

# .sort() MODIFIE directement la liste : elle est donc triée sur place.
# reverse=True demande un tri décroissant.
mes_nombres.sort(reverse=True)
print(mes_nombres)
# Résultat : [5, 4, 3, 2, 1]

# sorted(liste) retourne une NOUVELLE liste triée sans modifier l'originale.
# L'affichage seul ne mémorise pas le résultat : il faut affecter cette
# nouvelle liste à une variable si on souhaite la conserver.
print(sorted(mes_nombres))
# Résultat : [1, 2, 3, 4, 5]
print(mes_nombres)
# Résultat : [5, 4, 3, 2, 1] (la liste d'origine n'a pas changé)

# Attention : ici on trie des nombres. Mélanger nombres et chaînes dans une
# même liste ne permet pas un tri ordinaire en Python 3 (TypeError).


# 6. AJOUTER DES ÉLÉMENTS : append(), insert(), extend()
# ----------------------------------------------------------------------------
# .append(valeur) ajoute UN élément à la fin.
mes_nombres.append(9)
print(mes_nombres)
# Résultat : [5, 4, 3, 2, 1, 9]

# .insert(indice, valeur) insère un élément à une position donnée.
# Les éléments suivants sont décalés vers la droite.
mes_nombres.insert(2, 6)
print(mes_nombres)
# Résultat : [5, 4, 6, 3, 2, 1, 9]

# .extend(iterable) ajoute chacun des éléments de l'itérable à la fin.
mes_nombres.extend([8, 7])
print(mes_nombres)
# Résultat : [5, 4, 6, 3, 2, 1, 9, 8, 7]

# Différence entre append et extend :
exemple_append = [1, 2]
exemple_append.append([3, 4])
print(exemple_append)
# Résultat : [1, 2, [3, 4]] (la sous-liste est UN seul élément)

exemple_extend = [1, 2]
exemple_extend.extend([3, 4])
print(exemple_extend)
# Résultat : [1, 2, 3, 4] (les valeurs sont ajoutées séparément)


# 7. SUPPRIMER DES ÉLÉMENTS : pop() ET remove()
# ----------------------------------------------------------------------------
# .pop(indice) supprime l'élément situé à cet INDICE et le RENVOIE.
# Sans argument, .pop() retire et renvoie le DERNIER élément.
# ERREUR si l'indice n'existe pas : IndexError.

valeur_retiree = mes_nombres.pop(2)
print(valeur_retiree)
# Résultat : 6
print(mes_nombres)
# Résultat : [5, 4, 3, 2, 1, 9, 8, 7]

# .remove(valeur) supprime la PREMIÈRE occurrence de cette VALEUR.
# Elle ne renvoie pas l'élément : son résultat de retour est None.
# ERREUR si la valeur n'existe pas : ValueError.
mes_nombres.remove(4)
print(mes_nombres)
# Résultat : [5, 3, 2, 1, 9, 8, 7]

# Démonstration des erreurs (try/except évite l'arrêt du programme).
try:
    mes_nombres.pop(99)
except IndexError:
    print('Erreur pop : indice inexistant')
# Résultat : Erreur pop : indice inexistant

try:
    mes_nombres.remove(99)
except ValueError:
    print('Erreur remove : valeur absente')
# Résultat : Erreur remove : valeur absente

# Attention : remove() retire uniquement la première occurrence.
avec_doublons = [3, 5, 3]
avec_doublons.remove(3)
print(avec_doublons)
# Résultat : [5, 3]


# 8. PARCOURIR UNE LISTE AVEC FOR
# ----------------------------------------------------------------------------
# « Itérer » signifie parcourir des éléments un par un.
# Dans « for i in mes_nombres », i est la VARIABLE D'ITÉRATION : elle prend
# successivement la valeur de chaque élément de la liste.
# Techniquement, un ITÉRATEUR est l'objet qui fournit ces éléments les uns
# après les autres ; la boucle for l'utilise automatiquement.
# Important : i contient ici une VALEUR, pas nécessairement un indice.

for i in mes_nombres:
    print(i)
# Résultat (un nombre par ligne) :
# 5
# 3
# 2
# 1
# 9
# 8
# 7

# Pour obtenir à la fois l'indice et la valeur, enumerate() est pratique.
ma_liste_g = [['a', 25, 1], 'b', 'c', ['a', 14, 5]]
for indice, element in enumerate(ma_liste_g):
    print(indice, element)
# Résultat :
# 0 ['a', 25, 1]
# 1 b
# 2 c
# 3 ['a', 14, 5]

# La méthode .index(valeur) retrouve l'indice de la PREMIÈRE occurrence
# égale à cette valeur. Elle peut être utilisée dans une boucle, mais
# attention aux doublons : elle ne garantit pas l'indice actuel.
# Si la valeur cherchée n'existe pas, .index() déclenche ValueError.
for element in ma_liste_g:
    print(ma_liste_g.index(element), element)
# Résultat ici (aucun doublon) :
# 0 ['a', 25, 1]
# 1 b
# 2 c
# 3 ['a', 14, 5]


# 9. COMPRÉHENSIONS DE LISTES (LIST COMPREHENSIONS)
# ----------------------------------------------------------------------------
# Une compréhension de liste crée une nouvelle liste en UNE expression.
# Sans filtre : [expression for variable in iterable]
# Avec filtre : [expression for variable in iterable if predicat]
#
# Un PRÉDICAT est une propriété testée sur un élément : il est vrai ou faux.
# Dans cette syntaxe, il sert de CONDITION DE FILTRAGE après le if final.
# Le prédicat est FACULTATIF : sans ce filtre, chaque élément parcouru
# contribue à la nouvelle liste.
# Exemple sans prédicat : [x ** 2 for x in range(1, 11)]
# Exemple avec prédicat : [x ** 2 for x in range(1, 11) if x % 2 == 0]
#
# Lecture proche des mathématiques :
# « La liste des f(x), pour chaque x du domaine, tel que le prédicat soit vrai. »
# Un postulat est une proposition admise ; ce n'est pas le terme utilisé ici.
#
# iterable : objet que l'on peut parcourir (liste, range, chaîne, etc.).
# variable : prend successivement les valeurs fournies par l'itération.
# expression : valeur qui sera placée dans la liste résultat.
#
# AVANTAGE : moins de lignes, code souvent plus concis pour les cas simples.
# INCONVÉNIENT : les expressions complexes peuvent être difficiles à lire,
# surtout pour un débutant. Une boucle for explicite reste parfois préférable.

# 9.1. Même résultat avec une boucle for classique et une compréhension
# ----------------------------------------------------------------------------
# Méthode classique : initialiser puis remplir progressivement la liste.
liste_classique = []
for x in range(1, 11):
    liste_classique.append(x)
print(liste_classique)
# Résultat : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Méthode compacte : la même opération en une seule ligne.
liste_a = [x for x in range(1, 11)]
print(liste_a)
# Résultat : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Lecture de gauche à droite :
# _ x à gauche : valeur à insérer dans la nouvelle liste.
# _ for x in range(1, 11) : x prend 1, puis 2, ... jusqu'à 10.
# _ range(1, 11) exclut 11.


# 9.2. TRANSFORMER les valeurs pendant l'itération
# ----------------------------------------------------------------------------
# Ici on modifie l'EXPRESSION de sortie à gauche : x devient x ** 2.
# L'itération fournit toujours les nombres 1 à 10, mais la nouvelle liste
# reçoit LEURS CARRÉS. On transforme les valeurs produites, pas range().

# Version avec boucle for :
liste_carres_classique = []
for x in range(1, 11):
    liste_carres_classique.append(x ** 2)
print(liste_carres_classique)
# Résultat : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Version avec compréhension de liste :
liste_b = [x ** 2 for x in range(1, 11)]
print(liste_b)
# Résultat : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# On peut aussi transformer les valeurs d'une liste existante (liste_a).
# C'est similaire à l'objectif de map(), qui applique une transformation
# aux éléments, même si map() ne retourne pas directement une liste.
liste_c = [x ** 2 for x in liste_a]
print(liste_c)
# Résultat : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print(liste_a)
# Résultat : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] (inchangée)


# 9.3. FILTRER les valeurs : if À LA FIN
# ----------------------------------------------------------------------------
# Un filtre décide SI un élément doit être conservé.
# Le PRÉDICAT « x % 2 == 0 » est la condition de filtrage :
# il est vrai pour les nombres pairs et faux pour les nombres impairs.
# Exemple : pour x = 3, il vaut False ; pour x = 4, il vaut True.
# Le if final conserve uniquement les éléments qui vérifient ce prédicat.
# La différence avec la transformation : ici on ne modifie pas x ;
# on garde certains nombres et on exclut les autres.

# Version avec boucle for :
liste_pairs_classique = []
for x in range(1, 11):
    if x % 2 == 0:
        liste_pairs_classique.append(x)
print(liste_pairs_classique)
# Résultat : [2, 4, 6, 8, 10]

# Version avec compréhension de liste :
liste_d = [x for x in range(1, 11) if x % 2 == 0]
print(liste_d)
# Résultat : [2, 4, 6, 8, 10]

# Lecture logique :
# _ Prendre chaque x de range(1, 11).
# _ Vérifier si x est pair (reste de la division par 2 égal à 0).
# _ Si OUI, ajouter x à la liste créée ; sinon, l'ignorer.
# Ce mécanisme rappelle filter(), qui conserve les valeurs sélectionnées.


# 9.4. COMBINER FILTRAGE ET TRANSFORMATION
# ----------------------------------------------------------------------------
# Exemple : la liste des carrés des entiers de 1 à 10 tels que x soit pair.
#
# Méthodologie : PARCOURIR, FILTRER, TRANSFORMER.
# 1. range(1, 11) fournit successivement : 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.
#    La borne 11 est exclue. range() n'est pas lui-même une liste.
# 2. Le prédicat x % 2 == 0 sélectionne les nombres : 2, 4, 6, 8, 10.
#    % donne le reste de la division entière ; un reste nul indique un pair.
# 3. x ** 2 calcule les carrés des nombres sélectionnés : 4, 16, 36, 64, 100.
#
# Ces étapes décrivent le raisonnement. Python traite chaque x à son tour :
# il teste le prédicat, puis calcule x ** 2 seulement si le test est vrai.
# Il ne construit pas de listes intermédiaires pour chacune de ces étapes.

carres_pairs = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print(carres_pairs)
# Résultat : [4, 16, 36, 64, 100]

# Même traitement avec une boucle classique :
carres_pairs_classique = []
for x in range(1, 11):
    if x % 2 == 0:
        carres_pairs_classique.append(x ** 2)
print(carres_pairs_classique)
# Résultat : [4, 16, 36, 64, 100]

# Le prédicat est FACULTATIF : en supprimant le if final, on calcule
# le carré de TOUS les nombres parcourus, pairs comme impairs.
carres_sans_filtre = [x ** 2 for x in range(1, 11)]
print(carres_sans_filtre)
# Résultat : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# 9.5. CHOISIR une valeur de sortie : if...else À GAUCHE
# ----------------------------------------------------------------------------
# La condition du if...else est aussi un prédicat, mais elle sert ici
# à choisir la valeur produite, sans filtrer les éléments.
# ATTENTION : ce n'est PAS un filtre ! Tous les nombres sont conservés,
# mais ils sont remplacés par « EVEN » (pair) ou « ODD » (impair).
# La syntaxe est : [valeur_si_vrai if condition else valeur_si_faux
#                   for variable in iterable]

# Version avec boucle for :
liste_etiquettes_classique = []
for x in liste_a:
    if x % 2 == 0:
        liste_etiquettes_classique.append('EVEN')
    else:
        liste_etiquettes_classique.append('ODD')
print(liste_etiquettes_classique)
# Résultat : ['ODD', 'EVEN', 'ODD', 'EVEN', 'ODD',
#             'EVEN', 'ODD', 'EVEN', 'ODD', 'EVEN']

# Version avec compréhension de liste :
liste_e = ['EVEN' if x % 2 == 0 else 'ODD' for x in liste_a]
print(liste_e)
# Résultat : ['ODD', 'EVEN', 'ODD', 'EVEN', 'ODD',
#             'EVEN', 'ODD', 'EVEN', 'ODD', 'EVEN']

# À RETENIR :
# _ [x ** 2 for x in nombres]              -> TRANSFORMER chaque valeur.
# _ [x for x in nombres if condition]     -> FILTRER des valeurs.
# _ [a if condition else b for x in ...]  -> CHOISIR la valeur produite.
# _ Le prédicat de filtrage (if final) est FACULTATIF.
# _ Une compréhension crée une NOUVELLE liste ; elle ne modifie pas
#   automatiquement la liste parcourue.
# _ Si la logique devient longue ou difficile à lire, préférer une boucle for.
