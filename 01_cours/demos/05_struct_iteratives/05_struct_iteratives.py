# -*- coding: utf-8 -*-
"""
BTS SIO 1 - Cours : structures itératives en Python (for et while)
Fichier pédagogique exécutable, exemples commentés.
Aucune fonction personnelle (def), aucun assert, aucune exception.
Les exemples interactifs sont commentés pour ne pas bloquer le cours.
"""

# ============================================================================
# 1. TERMINOLOGIE : STRUCTURE ITÉRATIVE, BOUCLE, RÉPÉTITION, ITÉRATION
# ============================================================================
# Une structure itérative permet d'exécuter plusieurs fois un bloc de code.
# Une boucle est le mécanisme qui organise cette répétition.
# Une répétition est le fait de recommencer une action.
# Une itération est UN passage dans le corps de la boucle.
# Le corps de boucle correspond aux instructions indentées sous for ou while.
# Une variable de boucle reçoit successivement les valeurs parcourues.
# Exemple : 5 itérations, donc 5 affichages.
for i in range(5):
    print("Bonjour", i)

# Deux structures principales :
# for   : POUR CHAQUE élément d'un objet itérable.
# while : TANT QUE la condition est vraie.
# Attention : for ne sert PAS uniquement lorsque le nombre de tours est connu.

# ============================================================================
# 2. BOUCLE for : PARCOURS D'UN ITÉRABLE
# ============================================================================
# Syntaxe :
# for element in iterable:
#     instruction_1
#     instruction_2
#
# Un itérable est un objet qui permet de parcourir ses éléments successivement.
# Exemples : liste, chaîne, tuple, dictionnaire, ensemble, range.

# 2.1 - for avec une LISTE
adresses_ip = ["192.168.1.1", "192.168.1.10", "192.168.1.20"]
for adresse_ip in adresses_ip:
    print("Adresse IP :", adresse_ip)
# Tour 1 : adresse_ip vaut "192.168.1.1" ; tour 2 : "192.168.1.10" ; etc.
# On s'arrête après le dernier élément, sans compteur manuel.

# 2.2 - for avec une CHAÎNE
for caractere in "PYTHON":
    print(caractere)  # P puis Y puis T puis H puis O puis N

# Les listes sont simplement évoquées dans ce cours : leur étude détaillée
# sera réalisée ultérieurement.

# ============================================================================
# 3. range() : UN OBJET range, PAS UNE LISTE NI UN GÉNÉRATEUR PYTHON
# ============================================================================
# range(start, stop, step) représente une suite régulière d'entiers.
# start : première valeur incluse ; stop : borne EXCLUE ; step : pas non nul.
# Avec step positif : start <= nombre < stop, intervalle [start, stop[.
# Avec step négatif : stop < nombre <= start (parcours descendant).
# Attention : l'écriture [start,stop[ décrit les bornes, pas le pas.
# Exemple : range(2,11,2) visite 2, 4, 6, 8, 10 dans [2,11[.
for n in range(2, 11, 2):
    print("Pair :", n)

# 3.1 - range() n'est PAS une liste.
# Il représente une suite de nombres sans mémoriser tous ses éléments
# dans une liste complète. On peut le parcourir avec for.
# C'est un objet ITÉRABLE (que l'on peut parcourir).
# Ce n'est ni une liste, ni directement un itérateur, ni un générateur.
# Ces distinctions techniques seront étudiées plus tard.
for valeur in range(0, 5):
    print("Valeur du range :", valeur)

# 3.2 - Écritures équivalentes
# range(start, stop, step) : forme complète.
# range(start, stop) équivaut à range(start, stop, 1).
# Les deux boucles suivantes produisent les mêmes valeurs : 3, 4, 5, 6.
for n in range(3, 7):
    print(n)
for n in range(3, 7, 1):
    print(n)
# range(stop) équivaut à range(0, stop, 1).
# Les deux boucles suivantes produisent 0, 1, 2, 3, 4.
for n in range(5):
    print(n)
for n in range(0, 5, 1):
    print(n)
# Pour range(5), valeurs : 0, 1, 2, 3, 4, pas 5.
# On ne peut pas omettre start tout en donnant explicitement step :
# écrire range(0, 10, 2), pas range(10, 2) si l'on veut les pairs.

# 3.3 - Un pas négatif permet un compte à rebours
for n in range(10, 0, -2):
    print("Rebours :", n)  # 10, 8, 6, 4, 2 ; 0 exclu
# range(2, 10, -1) est vide : le pas descend dans la mauvaise direction.
# for n in range(2, 10, -1):
#     print(n)  # aucun affichage, car cette suite est vide
# range(0, 5, 0) est INTERDIT : ValueError (le pas ne peut valoir zéro).
# Une plage vide exécute zéro itération.

# ============================================================================
# 4. BOUCLES for IMBRIQUÉES : LIGNES, COLONNES, TABLEAUX, MATRICES
# ============================================================================
# La boucle extérieure choisit une ligne ; la boucle intérieure parcourt
# toutes les colonnes de cette ligne. À chaque nouvelle ligne, elle repart.
for ligne in range(3):
    for colonne in range(4):
        print(f"Case (ligne={ligne}, colonne={colonne})")
# Déroulement : (0,0) (0,1) (0,2) (0,3), puis (1,0) ... puis (2,3).
# 3 lignes x 4 colonnes = 12 exécutions du print intérieur.

# 4.1 - Illustration d’un tableau (listes simplement évoquées)
matrice = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
]
for ligne in matrice:              # sélection d'une sous-liste
    for valeur in ligne:           # parcours de ses cellules
        print(valeur)
# Ordre : 10,20,30, puis 40,50,60, puis 70,80,90.

# 4.2 - Exemple SISR : combinaisons de sous-réseaux et machines fictives
for sous_reseau in range(1, 3):
    for hote in range(1, 4):
        print(f"192.168.{sous_reseau}.{hote}")
# Ici on CONSTRUIT des adresses ; on n'analyse ni ne contacte le réseau.
# Applications : grilles de jeux, tableaux 2D, pixels, calcul matriciel,
# combinaisons de paramètres, tests logiciels.

# ============================================================================
# 5. BOUCLE while : RÉPÉTER TANT QU'UNE CONDITION EST VRAIE
# ============================================================================
# Syntaxe :
# while condition:
#     instructions
# Test effectué AVANT chaque itération : zéro tour est possible.
# Cas typiques : saisie jusqu'à validité, état variable, seuil, évènement.
# PSEUDO-CODE :
# compteur <- 0
# TANT QUE compteur < 5 FAIRE
#     AFFICHER compteur
#     compteur <- compteur + 1
# FIN TANT QUE
# PYTHON :
compteur = 0                 # (1) INITIALISATION
while compteur < 5:          # (2) CONDITION de poursuite
    print("Compteur :", compteur)
    compteur += 1            # (3) ÉVOLUTION
# Lorsque compteur atteint 5, la condition est fausse : arrêt.
# Si la condition est fausse dès le début, le bloc ne s'exécute jamais.

# 5.1 - DANGERS : boucle infinie et condition d'arrêt non atteignable
# Exemple 1 (NE PAS EXÉCUTER) : variable non modifiée.
# x = 0
# while x < 3:
#     print(x)               # x reste égal à 0 : infini
# Exemple 2 (NE PAS EXÉCUTER) : évolution dans le mauvais sens.
# x = 0
# while x < 3:
#     x -= 1                 # la condition reste vraie
# Exemple 3 (NE PAS EXÉCUTER) : objectif sauté par le pas.
# x = 0
# while x != 5:
#     x += 2                 # x vaut 0,2,4,6,... : jamais 5
# Une variable qui évolue ne garantit donc PAS à elle seule l'arrêt.
# Vérifier : initialisation, condition, progression, possibilité d'atteindre
# l'arrêt, et comportement avec des valeurs limites ou saisies imprévues.
# Dans un programme réel, prévoir éventuellement limite d'essais/timeout.

# 5.2 - while True + break : sortie contrôlée
# Une boucle volontairement sans condition de poursuite explicite est
# acceptable lorsque le test d'arrêt se fait AU MILIEU du bloc.
# Exemple interactif à décommenter pour le tester séparément :
# while True:
#     commande = input("Commande ('quit' pour arrêter) : ")
#     if commande == "quit":
#         break
#     print("Commande reçue :", commande)


# ============================================================================
# 6. REPEAT / UNTIL (RÉPÉTER / JUSQU'À) : ÉQUIVALENT EN PYTHON
# ============================================================================
# En algorithmique :
# RÉPÉTER
#     LIRE note
# JUSQU'À (0 <= note <= 20)
# Le corps est réalisé AU MOINS UNE FOIS, puis la condition est vérifiée.
# Python ne possède pas d'instruction native repeat/until.
# Équivalent idiomatique : while True puis if condition_arret: break.
# Exemple de saisie simple (à décommenter pour essayer) :
# while True:
#     note = float(input("Note comprise entre 0 et 20 : "))
#     if 0 <= note <= 20:
#         break
# print("Note acceptée :", note)
# Ici, on suppose que la personne saisit un nombre : les erreurs de saisie
# non numériques seront étudiées plus tard (gestion des exceptions).
# Pour visualiser SANS saisie le principe d'un test après le traitement :
nombre = 0
while True:
    nombre += 1
    print("Essai :", nombre)
    if nombre == 3:
        break
# Le corps a été exécuté avant le test : au moins une itération.
# ATTENTION TERMINOLOGIQUE : REPEAT / UNTIL = jusqu'à condition vraie.
# "RÉPÉTER ... TANT QUE condition" n'a pas exactement le même sens :
# cela ressemble plutôt à un post-test qui CONTINUE tant que c'est vrai.
# while : test AVANT, 0 tour possible.
# repeat/until : test APRÈS, au moins 1 tour.

# ============================================================================
# 7. INSTRUCTIONS DE CONTRÔLE : break, continue, pass
# ============================================================================
# break    : arrête immédiatement la boucle la plus proche.
# continue : saute le RESTE du corps et passe au test/tour suivant.
# pass     : instruction vide ; la suite du corps continue normalement.
for n in range(1, 7):
    if n == 2:
        pass                  # ne fait rien, l'affichage peut avoir lieu
    if n == 3:
        continue              # on saute l'affichage de 3
    if n == 5:
        break                 # on n'affiche ni 5 ni 6
    print("n vaut", n)       # affiche 1, 2, 4
# En while, continue doit laisser la possibilité de progresser vers l'arrêt.
x = 0
while x < 5:
    x += 1                    # progression AVANT continue
    if x == 3:
        continue
    print("while :", x)
# IMPORTANT : break ne sort que de la boucle la plus intérieure.

# ============================================================================
# 8. else SUR for OU while : UTILITÉ, LIMITES ET ÉQUIVALENTS
# ============================================================================
# ATTENTION : else ne signifie PAS "sinon, si le if est faux" !
# Avec for ou while, else s'exécute quand la boucle se termine
# SANS rencontrer break. Cela vaut même pour une boucle à zéro itération.
# Si break est exécuté, le else est ignoré.
# continue ne supprime PAS le else : il saute seulement un tour.
#
# 8.1 - for ... else : recherche d'un élément (liste seulement évoquée)
machines = ["PC01", "WEB01", "DNS01"]
cherchee = "BDD01"
for machine in machines:
    if machine == cherchee:
        print("Machine trouvée")
        break
else:
    print("Machine absente")  # Aucune interruption par break.

# 8.2 - Écriture ÉQUIVALENTE sans else : un indicateur booléen
trouvee = False
for machine in machines:
    if machine == cherchee:
        trouvee = True
        print("Machine trouvée")
        break
if not trouvee:
    print("Machine absente")
# L'indicateur (True ou False) mémorise ce qui s'est produit dans la boucle.
# Cet équivalent est parfois plus facile à comprendre pour débuter.

# 8.3 - while ... else : exemple SANS liste
compteur = 0
while compteur < 3:
    print("Contrôle n°", compteur)
    compteur += 1
else:
    print("Tous les contrôles ont été effectués")
# Ici, la condition devient fausse sans break : else est exécuté.

# 8.4 - Écriture ÉQUIVALENTE sans else pour ce while
compteur = 0
while compteur < 3:
    print("Contrôle n°", compteur)
    compteur += 1
print("Tous les contrôles ont été effectués")
# Équivalence ici SEULEMENT parce qu'aucun break n'existe.
# Avec un break éventuel, utiliser un indicateur pour distinguer les cas.

# 8.5 - while avec sortie anticipée : le else n'est PAS exécuté
essai = 0
while essai < 5:
    essai += 1
    if essai == 2:
        print("Arrêt anticipé")
        break
else:
    print("Fin normale")  # Ne s'affiche pas dans cet exemple.

# AVANTAGES de for/while ... else :
# - Écriture concise et expressive pour "aucun break n'a eu lieu".
# - Évite parfois la création d'une variable indicatrice (trouvee = False).
# - Pratique pour rechercher un élément ou confirmer un parcours complet.
# INCONVÉNIENTS :
# - Peu intuitif : beaucoup pensent à tort à un if/else.
# - Compréhension plus difficile lorsque le break est loin du else.
# - Inutile si aucun break n'est possible : un code APRES la boucle suffit.
# - Dans des boucles complexes, l'indicateur booléen est parfois plus lisible.
# CONSEIL : connaître else, mais ne pas l'utiliser systématiquement.

# ============================================================================
# 9. AUTRES CONCEPTS UTILES
# ============================================================================
# 9.1 - COMPTEUR : comptabilise des évènements.
nb_pairs = 0
for nombre in range(1, 11):
    if nombre % 2 == 0:
        nb_pairs += 1
print("Nombre de pairs :", nb_pairs)  # 5

# 9.2 - ACCUMULATEUR : construit un résultat au fil des tours.
somme = 0
for nombre in range(1, 6):
    somme += nombre
print("Somme :", somme)            # 15

# 9.3 - COÛT ALGORITHMIQUE : EXPLICATION SIMPLE
# Le coût algorithmique décrit comment la quantité de travail augmente
# quand la taille des données (notée n) augmente.
# Ici, on compte des passages dans des boucles, PAS des secondes exactes.
# Les durées réelles dépendent aussi de l'ordinateur et des instructions.
#
# A) Coût CONSTANT, noté O(1) : quelques instructions, indépendantes de n.
# Exemple :
valeur = 10
print("Valeur :", valeur)
#
# B) Coût LINÉAIRE, noté O(n) : le travail augmente comme n.
# 10 valeurs -> environ 10 passages ; 100 valeurs -> environ 100.
for i in range(5):
    print("Une seule boucle :", i)
# Si n est multiplié par 10, les passages sont multipliés par 10.
#
# C) Coût QUADRATIQUE, noté O(n²) : pour CHAQUE passage de la boucle
# extérieure, la boucle intérieure effectue n passages.
# Exemple : 3 lignes x 3 colonnes = 9 passages intérieurs.
for ligne in range(3):
    for colonne in range(3):
        print("Case :", ligne, colonne)
# Si n = 10 : 10 x 10 = 100 passages.
# Si n = 100 : 100 x 100 = 10 000 passages.
# Si n = 1 000 : 1 000 x 1 000 = 1 000 000 passages.
# Quand n DOUBLE, n² est multiplié par QUATRE !
#
# Comparaison visuelle (passages du corps le plus intérieur) :
#   n       O(n)      O(n²)
#  10         10         100
# 100        100      10 000
# 1000      1000   1 000 000
#
# D) ATTENTION : deux boucles successives ne sont PAS quadratiques :
for i in range(3):
    print("Première boucle :", i)
for j in range(3):
    print("Deuxième boucle :", j)
# Travail : 3 + 3 = 6, et non 3 x 3 = 9.
# Pour deux boucles successives de taille n : environ 2n, donc O(n).
#
# E) Toutes les boucles imbriquées ne sont PAS automatiquement O(n²).
# Exemple : 3 passages extérieurs et n passages intérieurs -> O(n).
# Une boucle peut aussi s'arrêter plus tôt avec break.
# La notation O(...) décrit une tendance de croissance, pas un chronomètre.
# Règle pratique : identifier quelles boucles dépendent de n, puis
# comprendre si elles se succèdent (addition) ou s'imbriquent (produit).

# Les opérations avancées sur les listes seront étudiées plus tard.

# 9.4 - Le nom '_' est parfois utilisé si la valeur du tour n'est pas utile.
for _ in range(3):
    print("Test répété")

# ============================================================================
# 10. CHOISIR ENTRE for ET while : SYNTHÈSE
# ============================================================================
# for element in liste   : traiter chaque élément d'une collection.
# for i in range(n)      : répéter n fois (i varie de 0 à n-1).
# for + for              : parcourir lignes/colonnes, paires de valeurs.
# while condition        : répéter tant qu'une condition reste vraie.
# while True + break     : reproduire un post-test / REPEAT ... UNTIL.
# break                  : sortie anticipée ; continue : tour suivant.
# else (for/while)       : fin normale sans break, parfois remplaçable
#                           par un indicateur booléen ou du code après la boucle.
# O(n) / O(n²)           : croissance linéaire / quadratique du travail.
# Toujours analyser les cas limites : zéro itération, bornes exclues,
# liste vide, pas négatif, condition d'arrêt, boucles imbriquées.

# EXERCICES ORAUX CONSEILLÉS
# 1. Prédire la sortie de range(2, 12, 3).
# 2. Expliquer pourquoi range(5) ne contient pas 5.
# 3. Suivre les 6 premières cases parcourues d'une matrice 3 x 4.
# 4. Détecter une boucle while infinie et corriger sa condition.
# 5. Traduire un RÉPÉTER/JUSQU'À en Python avec while True/break.
# 6. Comparer le coût de deux boucles successives et deux boucles imbriquées.
# 7. Réécrire un for/else avec une variable booléenne.
