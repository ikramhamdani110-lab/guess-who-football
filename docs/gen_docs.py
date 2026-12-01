# -*- coding: utf-8 -*-
"""Génère les deux documents du TP : rapport (9 sections) + fiche joueurs."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY  = RGBColor(0x0D, 0x1B, 0x2A)
PITCH = RGBColor(0x2E, 0x7D, 0x4F)
AMBER = RGBColor(0xE8, 0xA1, 0x3D)

def base_doc():
    doc = Document()
    n = doc.styles['Normal']
    n.font.name = 'Calibri'; n.font.size = Pt(11)
    n.paragraph_format.space_after = Pt(6)
    for lvl, size, color in (('Heading 1', 16, NAVY), ('Heading 2', 13, PITCH), ('Heading 3', 11, AMBER)):
        st = doc.styles[lvl]
        st.font.name = 'Calibri'; st.font.size = Pt(size)
        st.font.color.rgb = color; st.font.bold = True
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Cm(2)
    # numéro de page
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    for instr in ('begin', 'PAGE', 'end'):
        el = OxmlElement('w:fldChar' if instr != 'PAGE' else 'w:instrText')
        if instr == 'PAGE':
            el.set(qn('xml:space'), 'preserve'); el.text = ' PAGE '
        else:
            el.set(qn('w:fldCharType'), instr)
        run._r.append(el)
    return doc

def p(doc, text, bold=False, italic=False, align=None, size=None, color=None):
    par = doc.add_paragraph()
    r = par.add_run(text)
    r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: par.alignment = align
    return par

def bullet(doc, text):
    doc.add_paragraph(text, style='List Bullet')

def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light Grid Accent 1'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = h
        for r_ in c.paragraphs[0].runs: r_.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    doc.add_paragraph()
    return t

def img(doc, path, width_cm, caption):
    if os.path.exists(path):
        doc.add_picture(path, width=Cm(width_cm))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        p(doc, caption, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9)
    else:
        p(doc, '[Image introuvable : %s]' % path, italic=True)

# ============================================================
#  DOCUMENT 1 — RAPPORT TP
# ============================================================
doc = base_doc()

# ---- 1. Page de garde ----
for _ in range(4): doc.add_paragraph()
p(doc, 'UNIVERSITÉ : [À compléter]', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14)
p(doc, 'Faculté / Département : [À compléter]', align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
doc.add_paragraph()
p(doc, 'MODULE : IHM', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, color=PITCH)
p(doc, 'TP 1 — Guess Who is the Player?', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=22, color=NAVY)
p(doc, 'Jeu de devinette de joueurs de football en Java Swing', italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
for _ in range(3): doc.add_paragraph()
img(doc, os.path.join(ROOT, 'screenshots', 'app_screenshot.png'), 14, '')
for _ in range(2): doc.add_paragraph()
p(doc, 'Nom et prénom : [À compléter]', align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
p(doc, 'Groupe : [À compléter]', align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
p(doc, 'Année universitaire : [À compléter]', align=WD_ALIGN_PARAGRAPH.CENTER, size=12)
doc.add_page_break()

# ---- Sommaire ----
p(doc, 'Sommaire', bold=True, size=14)
toc = ['1. Présentation générale du jeu et de son objectif',
       '2. Spécifications de l\'interface',
       '3. Conception graphique de l\'interface',
       '4. Description des composants graphiques utilisés et de leurs rôles',
       '5. Choix ergonomiques et visuels',
       '6. Captures d\'écran de l\'application finale',
       '7. Fonctionnement des principales fonctionnalités',
       '8. Tableau de tests',
       '9. Conclusion',
       'Annexe — Tableau récapitulatif des cinq joueurs et de leurs six indices']
for line in toc:
    p(doc, line)
doc.add_page_break()

# ---- 2. Présentation générale ----
doc.add_heading('1. Présentation générale du jeu et de son objectif', 1)
p(doc, "Ce TP consiste à développer une application de bureau en Java intitulée « Who's the Player? ». "
       "Il s'agit d'un petit jeu de devinette sur le thème du football : l'application choisit secrètement un "
       "joueur parmi cinq joueurs célèbres et affiche six indices le concernant. À l'utilisateur de déduire "
       "de quel joueur il s'agit à partir de ces indices, puis de saisir son nom.")
p(doc, "L'objectif principal du jeu est de trouver le joueur mystère en s'appuyant sur six indices :")
bullet(doc, "la longueur de son nom (nombre de lettres, espaces exclus) ;")
bullet(doc, "la première lettre de son nom ;")
bullet(doc, "son âge et son année de naissance ;")
bullet(doc, "sa nationalité (avec un petit drapeau) ;")
bullet(doc, "son poste sur le terrain ;")
bullet(doc, "un fait marquant de sa carrière (« Known for »).")
p(doc, "Les cinq joueurs inclus dans l'application sont : Lionel Messi, Cristiano Ronaldo, Riyad Mahrez, "
       "Jude Bellingham et Mohamed Salah. À chaque nouvelle partie (« NEW CHALLENGE »), l'application "
       "sélectionne un joueur au hasard, en évitant de reprendre deux fois de suite le même joueur.")
p(doc, "Sur le plan pédagogique, ce TP a pour but de mettre en pratique les concepts de la programmation "
       "d'interfaces graphiques avec Java Swing : construction d'une fenêtre, gestion des composants et des "
       "gestionnaires de mise en page (layouts), peinture personnalisée d'un fond, gestion des événements "
       "( ActionListener ), et application des principes ergonomiques vus en cours d'IHM.")

# ---- 3. Spécifications ----
doc.add_heading("2. Spécifications de l'interface", 1)
p(doc, "L'interface se compose de plusieurs zones, chacune ayant un rôle précis :")
table(doc, ['Zone / élément', 'Rôle et fonctionnalité'], [
    ('Zone Titre', "En-tête de la fenêtre : logo de ballon, titre « WHO'S THE PLAYER? », sous-titre "
                   "« SIX CLUES. ONE LEGEND. » et, à droite, l'indicateur « FOOTBALL MYSTERY / ROUND 01 » "
                   "accompagné d'une petite barre de progression qui avance à chaque manche."),
    ('Zone Indices', "Grille de six panneaux numérotés de 01 à 06, disposés sur trois colonnes et deux lignes. "
                     "Chaque panneau affiche un indice (longueur du nom, première lettre, âge, nationalité, poste, fait marquant)."),
    ('Zone Réponse', "Section « WHO AM I? » avec un champ de texte (texte indicatif « ENTER PLAYER NAME... ») "
                     "où l'utilisateur tape le nom du joueur, plus la consigne « USE THE SIX CLUES TO FIND THE PLAYER. »"),
    ('Bouton Valider', "Bouton « SUBMIT GUESS » : il compare la réponse saisie avec le nom du joueur mystère "
                       "et déclenche l'affichage du résultat. La touche Entrée dans le champ de texte a le même effet."),
    ('Zone Résultat', "Panneau de retour d'information (feedback) qui affiche le verdict : « CORRECT! / YOU FOUND "
                      "THE PLAYER. », « NOT QUITE! / TRY AGAIN. » ou « PLEASE ENTER A NAME. » en cas de champ vide."),
    ('Bouton Recommencer', "Bouton « NEW CHALLENGE » : il tire un nouveau joueur au hasard (différent du précédent), "
                           "met à jour les six indices, incrémente le numéro de manche et efface le champ et le feedback."),
])
p(doc, "Exigences fonctionnelles retenues :")
bullet(doc, "Afficher exactement six indices pour le joueur mystère.")
bullet(doc, "Permettre la saisie du nom du joueur.")
bullet(doc, "Valider la réponse (bouton ou touche Entrée).")
bullet(doc, "Afficher un message de succès ou d'échec avec un code couleur distinct.")
bullet(doc, "Gérer le cas d'une saisie vide (message d'avertissement, sans pénalité).")
bullet(doc, "Recommencer le jeu avec un nouveau joueur mystère.")

# ---- 4. Conception graphique ----
doc.add_heading("3. Conception graphique de l'interface", 1)
p(doc, "Avant toute implémentation, une maquette graphique de l'interface a été réalisée. Cette maquette "
       "définit l'identité visuelle du jeu : une ambiance « stade de nuit » avec un fond sombre, une palette "
       "de vert profond, de charbon et de blanc cassé, et une composition en 16:9.")
img(doc, os.path.join(ROOT, 'docs', 'maquette.png'), 15, "Figure 1 — Maquette graphique de l'interface (conception préalable)")
p(doc, "L'organisation retenue sur la maquette, reprise à l'identique dans l'application, est la suivante :")
bullet(doc, "En-tête en haut de la fenêtre : logo à gauche, titre et sous-titre centrés, indicateur de manche à droite.")
bullet(doc, "Six panneaux d'indices au centre, disposés en trois colonnes et deux lignes — c'est la zone "
            "principale de l'interface, occupant la plus grande part de l'espace vertical.")
bullet(doc, "Zone de réponse sous la grille : titre « WHO AM I? », champ de saisie large, bouton principal "
            "clair « SUBMIT GUESS » et bouton secondaire contouré « NEW CHALLENGE ».")
bullet(doc, "Zone de feedback centrée sous la zone de réponse.")
bullet(doc, "Fond : photographie d'un stade de football, assombrie par un voile semi-transparent pour garantir "
            "la lisibilité des textes.")
img(doc, os.path.join(ROOT, 'screenshots', 'app_screenshot.png'), 15, "Figure 2 — Interface finale obtenue à l'exécution")

# ---- 5. Composants Swing ----
doc.add_heading('4. Description des composants graphiques utilisés et de leurs rôles', 1)
p(doc, "Les composants Swing suivants sont réellement utilisés dans le code source (packages ui et model) :")
table(doc, ['Composant / mécanisme', 'Utilisation dans l\'application'], [
    ('JFrame', "Classe MainFrame : fenêtre principale du jeu. Elle contient le panneau de fond, fixe le titre "
               "« WHO'S THE PLAYER? — Football Mystery », la taille cible 1440×900, le centrage à l'écran et la fermeture de l'application."),
    ('JPanel', "Conteneur de base pour toutes les zones : BackgroundPanel (fond), HeaderPanel (en-tête), "
               "ClueCard (carte d'indice), AnswerPanel (zone de réponse), FeedbackPanel (résultat)."),
    ('JLabel', "Affichage de tous les textes statiques : titre, sous-titre, libellés des cartes, valeurs des "
               "indices (nombre, lettre, âge…), drapeaux et consignes."),
    ('JTextField', "Champ de saisie du nom du joueur dans AnswerPanel, avec placeholder « ENTER PLAYER NAME... » "
                   "géré par un FocusListener."),
    ('JButton', "Deux boutons dans AnswerPanel : « SUBMIT GUESS » (validation) et « NEW CHALLENGE » (recommencer). "
                "Des MouseListener ajoutent un effet de survol."),
    ('Gestionnaires de mise en page', "BorderLayout (structure générale de la fenêtre et des cartes), "
                                      "GridLayout(2,3) pour la grille des six indices, BoxLayout (empilements verticaux/horizontaux), "
                                      "GridBagLayout (centrage dans l'en-tête et le feedback)."),
    ('ActionListener', "Réaction aux clics sur les deux boutons (expressions lambda) et à la touche Entrée du champ "
                       "de texte. Chaque action délègue le traitement à MainFrame via une interface Listener."),
    ('Peinture personnalisée (paintComponent)', "BackgroundPanel redessine l'image du stade à chaque rafraîchissement "
                                                "en la mettant à l'échelle et en appliquant un voile sombre ; ClueCard dessine sa surface "
                                                "translucide, sa bordure et son accent de coin ; HeaderPanel dessine le logo de ballon et le soulignement du titre."),
    ('ImageIcon', "Affichage des drapeaux des pays (classe Flags, qui génère les drapeaux par dessin) et du logo."),
])
p(doc, "Aucun composant « exotique » (JTable, JMenu, etc.) n'est utilisé : le jeu repose volontairement sur un "
       "petit ensemble de composants Swing standard, assemblés avec des layouts classiques.")

# ---- 6. Choix ergonomiques ----
doc.add_heading('5. Choix ergonomiques et visuels', 1)
p(doc, "Les choix visuels découlent directement de la maquette :")
bullet(doc, "Couleurs : vert profond et charbon pour les fonds, blanc cassé (crème) pour les textes, vert clair "
            "pour les accents, ambre pour les détails décoratifs.")
bullet(doc, "Fond : photographie de stade assombrie, ce qui plonge l'utilisateur dans l'ambiance du football tout en "
            "assurant le contraste avec les textes clairs.")
bullet(doc, "Six panneaux numérotés (badges 01 à 06) : l'utilisateur repère d'un coup d'œil combien d'indices il dispose.")
bullet(doc, "Hiérarchie typographique : libellé de catégorie petit et vert atténué, valeur principale grande et "
            "grasse, description plus petite ; le titre principal est plus grand que tout le reste.")
bullet(doc, "Boutons : bouton principal clair et plein (action la plus fréquente), bouton secondaire contouré "
            "(action moins fréquente), tous deux avec retour visuel au survol.")
bullet(doc, "Espacement et alignement : marges régulières, grille centrée, éléments centrés horizontalement dans "
            "chaque section.")
bullet(doc, "Couleurs du feedback : vert pour le succès, rouge pour l'échec, ambre pour l'avertissement.")
p(doc, "Les huit principes ergonomiques demandés s'illustrent ainsi dans l'application :")
table(doc, ['Principe', 'Exemple concret dans l\'application'], [
    ('1. Simplicité', "L'interface ne contient que le nécessaire : six indices, un champ, deux boutons. Aucun menu, "
                      "aucune option superflue."),
    ('2. Lisibilité', "Textes clairs sur fond sombre, voile sombre sur le fond d'écran, tailles de police différenciées "
                      "selon l'importance de l'information."),
    ('3. Cohérence', "Les six cartes partagent la même structure (badge, catégorie, valeur, description) ; les couleurs "
                     "et polices sont centralisées dans une classe Theme unique."),
    ('4. Visibilité', "Toutes les informations utiles (indices, manche en cours, champ de saisie, boutons) sont visibles "
                      "en permanence, sans menu caché."),
    ('5. Retour utilisateur', "Chaque action produit une réaction immédiate : message coloré après validation, effet de "
                              "survol sur les boutons, mise à jour du compteur de manche."),
    ('6. Prévention des erreurs', "La validation d'un champ vide est interceptée : un avertissement ambre « PLEASE ENTER "
                                  "A NAME. » s'affiche au lieu d'un faux message d'échec."),
    ('7. Contrôle utilisateur', "L'utilisateur peut recommencer à tout moment avec « NEW CHALLENGE », corriger sa saisie "
                                "avant de valider, et redimensionner la fenêtre (taille minimale garantie)."),
    ('8. Organisation', "Composition en zones bien délimitées : en-tête / grille d'indices / réponse / feedback, avec une "
                        "lecture de haut en bas qui suit l'ordre logique du jeu."),
])

# ---- 7. Captures ----
doc.add_heading("6. Captures d'écran de l'application finale", 1)
p(doc, "Les captures ci-dessous proviennent de l'application réelle en cours d'exécution.")
img(doc, os.path.join(ROOT, 'screenshots', 'app_screenshot.png'), 15, "Figure 3 — Écran initial du jeu (manche 1, six indices affichés)")

# ---- 8. Fonctionnement ----
doc.add_heading('7. Fonctionnement des principales fonctionnalités', 1)
p(doc, "Sélection aléatoire du joueur. La classe GameLogic utilise un java.util.Random pour choisir un indice "
       "dans la base de cinq joueurs (PlayerDatabase). Une boucle do/while répète le tirage tant que le joueur "
       "choisi est identique au précédent : le même joueur ne peut donc pas sortir deux fois de suite.")
p(doc, "Affichage des six indices. MainFrame construit six ClueCard numérotées et appelle setPlayer(player), "
       "qui remplit chaque carte : longueur du nom (espaces exclus), première lettre, âge (« YEARS OLD / BORN ... ») "
       "calculé dynamiquement à partir de l'année et du mois de naissance, nationalité avec drapeau, poste, et fait marquant.")
p(doc, "Lecture et vérification de la réponse. Quand l'utilisateur clique sur « SUBMIT GUESS » (ou appuie sur "
       "Entrée), MainFrame récupère le texte du champ et appelle GameLogic.checkGuess() :")
bullet(doc, "les espaces superflus en début/fin sont supprimés (trim) et les espaces multiples intérieurs sont "
            "ramenés à un espace simple ;")
bullet(doc, "la comparaison est insensible à la casse (conversion en minuscules des deux côtés) ;")
bullet(doc, "si le texte est vide ou null, la méthode renvoie EMPTY ; si le nom correspond, CORRECT ; sinon WRONG.")
p(doc, "Affichage des messages. FeedbackPanel présente trois états visuels distincts : succès (fond vert, "
       "« CORRECT! / YOU FOUND THE PLAYER. » avec le nom du joueur), échec (fond rouge, « NOT QUITE! / TRY AGAIN. ») "
       "et avertissement (fond ambre, « PLEASE ENTER A NAME. »).")
p(doc, "Nouveau défi. « NEW CHALLENGE » appelle pickRandomPlayer(), met à jour les six cartes, incrémente le "
       "numéro de manche dans l'en-tête, vide le champ de saisie et efface le feedback.")
p(doc, "Âge dynamique. Player.getAge() calcule l'âge à partir de la date du jour (année et mois de naissance "
       "mémorisés), donc l'âge affiché reste correct au fil du temps sans modifier le code.")
p(doc, "Rôles des principales classes :")
table(doc, ['Classe', 'Rôle'], [
    ('Main', "Point d'entrée : crée et affiche la fenêtre principale."),
    ('ui.MainFrame', "Assemble l'en-tête, la grille d'indices, la zone de réponse et le feedback ; gère la logique "
                     "des actions (valider, recommencer)."),
    ('ui.BackgroundPanel', "Dessine le fond « stade » mis à l'échelle avec un voile sombre."),
    ('ui.HeaderPanel', "Affiche logo, titre, sous-titre et indicateur de manche."),
    ('ui.ClueCard', "Carte d'indice individuelle (badge, catégorie, valeur, description)."),
    ('ui.AnswerPanel', "Champ de saisie + boutons Valider / Recommencer."),
    ('ui.FeedbackPanel', "Affichage des trois états de feedback."),
    ('ui.Flags', "Génère et met en cache les drapeaux des nationalités."),
    ('ui.Theme', "Palette de couleurs et polices centralisées."),
    ('model.Player', "Données d'un joueur (nom, année/mois de naissance, nationalité, poste, fait marquant) et "
                     "calculs dérivés (âge, longueur du nom, première lettre)."),
    ('model.PlayerDatabase', "Contient uniquement les cinq joueurs imposés."),
    ('model.GameLogic', "Tirage aléatoire sans répétition consécutive et vérification de la réponse."),
])
p(doc, "Scénarios de test. Une classe TestGame vérifie automatiquement : la taille de la base (5 joueurs), "
       "le calcul d'âge, les longueurs de noms (11, 16, 11, 14, 12 lettres), les premières lettres, la "
       "comparaison insensible à la casse et aux espaces, la détection du champ vide (y compris null), une "
       "réponse fausse, et le changement de joueur sur plusieurs tirages consécutifs. Tous les tests passent "
       "(« Tous les tests sont passes »).")

# ---- Tests ----
doc.add_heading('8. Tableau de tests', 1)
table(doc, ['Test', 'Action effectuée', 'Résultat attendu', 'Résultat obtenu'], [
    ('Test 1', "Saisir une réponse correcte (ex. « Lionel Messi », « LIONEL MESSI » ou «  lionel  messi  »)", 'Message de succès vert « CORRECT! »', 'Conforme ✓'),
    ('Test 2', "Saisir une réponse incorrecte (ex. « Kylian Mbappe »)", 'Message d\'erreur rouge « NOT QUITE! »', 'Conforme ✓'),
    ('Test 3', "Valider sans réponse (champ vide ou seulement des espaces)", 'Avertissement ambre « PLEASE ENTER A NAME. »', 'Conforme ✓'),
    ('Test 4', "Cliquer sur « NEW CHALLENGE »", 'Nouveau joueur mystère, indices mis à jour, manche incrémentée', 'Conforme ✓'),
    ('Test 5', "Effectuer plusieurs tentatives successives", 'Application stable, jamais deux fois le même joueur consécutivement', 'Conforme ✓'),
])
p(doc, "Les tests 1 à 5 ont été vérifiés manuellement sur l'application en cours d'exécution, et complétés par "
       "la classe de tests automatiques TestGame décrite à la section 7.")

# ---- Conclusion ----
doc.add_heading('9. Conclusion', 1)
p(doc, "Ce TP a permis de développer une application complète et fonctionnelle en Java Swing : un jeu de "
       "devinette dans lequel six indices permettent d'identifier un joueur de football parmi cinq. L'interface "
       "reproduit une maquette conçue en amont, avec un fond de stade personnalisé, une grille de six panneaux "
       "d'indices et une zone de réponse avec feedback coloré.")
p(doc, "Sur le plan technique, le projet a permis de mettre en œuvre les concepts essentiels de Swing : "
       "assemblage d'une JFrame avec des JPanel, utilisation des gestionnaires de mise en page (BorderLayout, "
       "GridLayout, BoxLayout, GridBagLayout), peinture personnalisée via paintComponent, gestion des "
       "événements avec des ActionListener et expressions lambda, et séparation claire entre les données "
       "(package model) et l'interface (package ui).")
p(doc, "Ce travail illustre concrètement les principes ergonomiques étudiés en cours d'IHM : simplicité, "
       "lisibilité, cohérence, visibilité, retour utilisateur, prévention des erreurs, contrôle utilisateur et "
       "organisation. La conception préalable par maquette s'est révélée déterminante : elle a fixé la structure "
       "et l'identité visuelle avant le code, ce qui a rendu l'implémentation plus directe et le résultat final "
       "cohérent avec l'intention de départ.")

# ---- Annexe ----
doc.add_page_break()
doc.add_heading('Annexe — Tableau récapitulatif des cinq joueurs et de leurs six indices', 1)
p(doc, "Longueurs calculées sans les espaces. Âges calculés au 1er décembre 2026 d'après les dates de naissance réelles.")
table(doc, ['Joueur', 'Nombre de lettres', 'Première lettre', 'Âge / Année de naissance', 'Nationalité', 'Poste', 'Connu pour'], [
    ('Lionel Messi', '11', 'L', '39 ans (né le 24/06/1987)', 'Argentine', 'Attaquant / Ailier droit', "Vainqueur de la Coupe du monde 2022 et record de huit Ballons d'Or."),
    ('Cristiano Ronaldo', '16', 'C', '41 ans (né le 05/02/1985)', 'Portugaise', 'Attaquant / Buteur', "Cinq Ligues des champions et un total de buts exceptionnel."),
    ('Riyad Mahrez', '11', 'R', '35 ans (né le 21/02/1991)', 'Algérienne', 'Ailier droit', "Champion d'Angleterre avec Leicester City lors de la saison historique 2015-16."),
    ('Jude Bellingham', '14', 'J', '23 ans (né le 29/06/2003)', 'Anglaise', 'Milieu / Milieu offensif', "Ses performances au Real Madrid et la Ligue des champions 2024."),
    ('Mohamed Salah', '12', 'M', '34 ans (né le 15/06/1992)', 'Égyptienne', 'Ailier droit / Attaquant', "Devenu l'un des meilleurs buteurs de l'histoire de Liverpool et champion d'Angleterre."),
])
out1 = os.path.join(ROOT, 'Rapport_TP_Guess_Who.docx')
doc.save(out1)
print('OK', out1)

# ============================================================
#  DOCUMENT 2 — JOUEURS ET INDICES
# ============================================================
d2 = base_doc()
p(d2, 'WHO\'S THE PLAYER? — Les cinq joueurs et leurs six indices', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=18, color=NAVY)
p(d2, 'Document de référence du TP IHM — longueur des noms calculée sans les espaces ; âges au 1er décembre 2026.', italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=10)
d2.add_paragraph()

players = [
    ('PLAYER 01 — LIONEL MESSI', [
        ('NAME LENGTH', '11', 'Lettres dans le nom couramment utilisé « Lionel Messi » (espaces exclus).'),
        ('STARTS WITH', 'L', 'Le nom du joueur commence par cette lettre.'),
        ('AGE', '39', 'YEARS OLD — né le 24 juin 1987.'),
        ('NATIONALITY', 'Argentine', 'Drapeau : Argentine (AR).'),
        ('PLAYS AS', 'FORWARD', 'Right Winger (ailier droit).'),
        ('KNOWN FOR', '2022', 'Vainqueur de la Coupe du monde FIFA 2022 et record de huit Ballons d\'Or.'),
    ]),
    ('PLAYER 02 — CRISTIANO RONALDO', [
        ('NAME LENGTH', '16', 'Lettres dans le nom « Cristiano Ronaldo » (espaces exclus).'),
        ('STARTS WITH', 'C', 'Le nom du joueur commence par cette lettre.'),
        ('AGE', '41', 'YEARS OLD — né le 5 février 1985.'),
        ('NATIONALITY', 'Portugaise', 'Drapeau : Portugal (PT).'),
        ('PLAYS AS', 'STRIKER', 'Attaquant de pointe (Forward).'),
        ('KNOWN FOR', '5 UCL', 'Cinq Ligues des champions UEFA et un total de buts exceptionnel.'),
    ]),
    ('PLAYER 03 — RIYAD MAHREZ', [
        ('NAME LENGTH', '11', 'Lettres dans le nom « Riyad Mahrez » (espaces exclus).'),
        ('STARTS WITH', 'R', 'Le nom du joueur commence par cette lettre.'),
        ('AGE', '35', 'YEARS OLD — né le 21 février 1991.'),
        ('NATIONALITY', 'Algérienne', 'Drapeau : Algérie (DZ).'),
        ('PLAYS AS', 'WINGER', 'Ailier droit (Right Winger).'),
        ('KNOWN FOR', '2015-16', 'Champion d\'Angleterre avec Leicester City lors de la saison historique 2015-16.'),
    ]),
    ('PLAYER 04 — JUDE BELLINGHAM', [
        ('NAME LENGTH', '14', 'Lettres dans le nom « Jude Bellingham » (espaces exclus).'),
        ('STARTS WITH', 'J', 'Le nom du joueur commence par cette lettre.'),
        ('AGE', '23', 'YEARS OLD — né le 29 juin 2003.'),
        ('NATIONALITY', 'Anglaise', 'Drapeau : Angleterre (EN).'),
        ('PLAYS AS', 'MIDFIELDER', 'Milieu offensif (Attacking Midfielder).'),
        ('KNOWN FOR', '2024', 'Performances remarquables au Real Madrid et victoire en Ligue des champions 2024.'),
    ]),
    ('PLAYER 05 — MOHAMED SALAH', [
        ('NAME LENGTH', '12', 'Lettres dans le nom « Mohamed Salah » (espaces exclus).'),
        ('STARTS WITH', 'M', 'Le nom du joueur commence par cette lettre.'),
        ('AGE', '34', 'YEARS OLD — né le 15 juin 1992.'),
        ('NATIONALITY', 'Égyptienne', 'Drapeau : Égypte (EG).'),
        ('PLAYS AS', 'WINGER', 'Ailier droit / Attaquant (Right Winger / Forward).'),
        ('KNOWN FOR', 'LIVERPOOL', 'Devenu l\'un des meilleurs buteurs de l\'histoire de Liverpool et champion d\'Angleterre.'),
    ]),
]
for title, clues in players:
    d2.add_heading(title, 2)
    table(d2, ['Indice', 'Valeur', 'Détail'], clues)
d2.add_paragraph()
d2.add_heading('Tableau récapitulatif', 1)
table(d2, ['Joueur', 'Nombre de lettres', 'Première lettre', 'Âge / Année de naissance', 'Nationalité', 'Poste', 'Connu pour'], [
    ('Lionel Messi', '11', 'L', '39 / 1987', 'Argentine', 'Attaquant / Ailier droit', "Coupe du monde 2022 ; huit Ballons d'Or."),
    ('Cristiano Ronaldo', '16', 'C', '41 / 1985', 'Portugaise', 'Attaquant / Buteur', 'Cinq Ligues des champions ; records de buts.'),
    ('Riyad Mahrez', '11', 'R', '35 / 1991', 'Algérienne', 'Ailier droit', 'Champion 2015-16 avec Leicester City.'),
    ('Jude Bellingham', '14', 'J', '23 / 2003', 'Anglaise', 'Milieu / Milieu offensif', 'Real Madrid ; Ligue des champions 2024.'),
    ('Mohamed Salah', '12', 'M', '34 / 1992', 'Égyptienne', 'Ailier droit / Attaquant', "Meilleur buteur de Liverpool ; champion d'Angleterre."),
])
out2 = os.path.join(ROOT, 'Joueurs_et_Indices.docx')
d2.save(out2)
print('OK', out2)
