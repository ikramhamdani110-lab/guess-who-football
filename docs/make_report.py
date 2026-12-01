# -*- coding: utf-8 -*-
"""Génère Rapport_TP_GuessWho.docx (français, 9 sections requises)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
NAVY = RGBColor(0x0D, 0x1B, 0x2A)
PITCH = RGBColor(0x2E, 0x7D, 0x4F)
AMBER = RGBColor(0xE8, 0xA1, 0x3D)

doc = Document()

# styles de base
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)

for lvl, size, color in (('Heading 1', 16, NAVY), ('Heading 2', 13, PITCH), ('Heading 3', 11, AMBER)):
    st = doc.styles[lvl]
    st.font.name = 'Calibri'
    st.font.size = Pt(size)
    st.font.color.rgb = color
    st.font.bold = True

def p(text, bold=False, italic=False, align=None):
    par = doc.add_paragraph()
    r = par.add_run(text)
    r.bold = bold; r.italic = italic
    if align: par.alignment = align
    return par

def bullet(text):
    doc.add_paragraph(text, style='List Bullet')

# ============ 1. PAGE DE GARDE ============
p('', align=WD_ALIGN_PARAGRAPH.CENTER)
t = p('GUESS WHO ? — THE FOOTBALL CHALLENGE', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
t.runs[0].font.size = Pt(24); t.runs[0].font.color.rgb = NAVY
s = p('TP d’Interface Homme-Machine — Jeu de devinettes « Guess Who is the Player? Or the Team? »',
      italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
s.runs[0].font.size = Pt(13)
doc.add_paragraph()
for line in ('Nom et prénom : ______________________',
             'Groupe : ______________________',
             'Module : Interface Homme-Machine (IHM)',
             'Titre du TP : Guess Who is the Player? Or the Team?',
             'Année universitaire : ____________'):
    p(line)
doc.add_page_break()

# ============ 2. PRÉSENTATION GÉNÉRALE ============
doc.add_heading('2. Présentation générale du jeu', level=1)
p('L’application « GUESS WHO ? — THE FOOTBALL CHALLENGE » est un jeu de devinettes '
  'sur le thème du football, développé en Java avec la bibliothèque graphique Swing. '
  'Le principe est simple : l’application choisit aléatoirement un joueur ou une équipe '
  'de football connus et affiche entre 3 et 5 indices le décrivant. Le joueur saisit sa '
  'réponse dans un champ de texte, la valide avec le bouton VALIDER (ou la touche Entrée), '
  'et l’application indique immédiatement si la réponse est correcte ou non. Le bouton '
  'RECOMMENCER permet de tirer une nouvelle question à tout moment.')
p('L’objectif pédagogique du TP est de concevoir une interface graphique ergonomique en '
  'respectant un cahier des charges précis (zones de titre, d’indices, de saisie, de '
  'résultat et de redémarrage), puis de la réaliser avec les composants Swing, tout en '
  'appliquant les huit principes ergonomiques étudiés en cours.')
p('La base de données du jeu est entièrement statique : 17 questions (9 joueurs et 8 équipes) '
  'sont stockées en mémoire dans la classe QuestionBank. L’application ne dépend donc ni '
  'd’une connexion Internet, ni d’une API externe, ni d’une base de données.')

# ============ 3. SPÉCIFICATIONS ============
doc.add_heading('3. Spécifications de l’interface', level=1)
p('Le cahier des charges du TP impose les éléments suivants, tous présents dans l’application :')
bullet('Une zone de titre identifiant le jeu (logo « GUESS WHO ? », sous-titre '
       '« THE FOOTBALL CHALLENGE », étiquette « MATCHDAY / 01 »).')
bullet('Une zone affichant plusieurs indices sur un joueur ou une équipe de football '
       '(feuille d’indices numérotés 01 à 05).')
bullet('Un champ de saisie pour la réponse de l’utilisateur, avec étiquette et texte d’invite.')
bullet('Un bouton VALIDER qui vérifie la réponse.')
bullet('Une zone de résultat indiquant si la réponse est correcte, incorrecte ou vide.')
bullet('Un bouton RECOMMENCER qui relance une nouvelle question.')
bullet('La validation des réponses vides : un message d’avertissement est affiché.')
bullet('Un indicateur de catégorie (JOUEUR ou ÉQUIPE) dans la barre de question.')

# ============ 4. CONCEPTION GRAPHIQUE ============
doc.add_heading('4. Conception graphique de l’interface', level=1)
doc.add_heading('4.1 La maquette (conception préalable)', level=2)
p('Conformément aux consignes, la maquette a été réalisée AVANT l’implémentation. Elle '
  'définit la composition des six zones de l’interface, la palette de couleurs, la '
  'typographie et les trois états du feedback. L’image ci-dessous montre la maquette '
  'validée :')
try:
    doc.add_picture(os.path.join(ROOT, 'docs', 'maquette.png'), width=Cm(15))
except Exception as e:
    p('(Image de la maquette : docs/maquette.png)', italic=True)
p('Fichier source : docs/maquette.html — image : docs/maquette.png.', italic=True)

doc.add_heading('4.2 Organisation de l’interface finale', level=2)
p('L’interface finale reproduit fidèlement la maquette, de haut en bas :')
bullet('En-tête navy foncé : logo « GUESS WHO ? » (ballon dessiné + typographie), sous-titre, '
       'étiquette « MATCHDAY / 01 », filet vert de séparation.')
bullet('Barre de catégorie : pastille verte « QUESTION 01 », catégorie « JOUEUR » ou '
       '« ÉQUIPE », et pastilles de score décoratives.')
bullet('Feuille d’indices : surface crème avec filet vert supérieur, titrée '
       '« INDICES — FEUILLE DE MATCH », indices numérotés séparés par des pointillés.')
bullet('Zone de réponse : champ étiqueté « VOTRE RÉPONSE » sur panneau navy moyen, bouton '
       'vert VALIDER, bouton contour ambre RECOMMENCER.')
bullet('Barre de feedback collée en bas : couleur et barre latérale selon l’état '
       '(vert = succès, rouge = erreur, ambre = champ vide, neutre = pas encore de réponse).')
bullet('Pied de page discret avec le nom du projet et la mention « PROJET IHM · JAVA SWING ».')

# ============ 5. COMPOSANTS GRAPHIQUES ============
doc.add_heading('5. Description des composants graphiques utilisés', level=1)
table = doc.add_table(rows=1, cols=2)
table.style = 'Light Grid Accent 1'
hdr = table.rows[0].cells
hdr[0].text = 'Composant Swing / classe'
hdr[1].text = 'Rôle dans l’application'
rows = [
    ('JFrame (MainFrame)', 'Fenêtre principale ; taille minimale 940×640, centrée, '
                           'fermeture par croix (EXIT_ON_CLOSE).'),
    ('JPanel', 'Conteneurs de chaque section : HeaderPanel, CategoryBar, CluePanel, '
               'AnswerPanel, FeedbackPanel ; composition BorderLayout + BoxLayout.'),
    ('JLabel', 'Titres, étiquettes, indices (texte HTML pour l’habillage), feedback.'),
    ('JTextField (custom HintTextField)', 'Champ de réponse ; dessine lui-même son texte '
                                          'd’invite gris quand il est vide.'),
    ('JButton', 'VALIDER (fond vert) et RECOMMENCER (contour ambre) ; ActionListener '
                'branché sur chacun.'),
    ('JScrollPane', 'Barres de défilement automatiques si la fenêtre est réduite '
                    '(jamais de barre horizontale).'),
    ('JSeparator / JSeparator mat', 'Filets pointillés entre les indices, filets de séparation '
                                     'des sections (matte border).'),
    ('Graphique AWT (Graphics2D)', 'Ballon de football du logo et pastilles dessinés à la main '
                                    '(antialiasing activé).'),
    ('Classe Theme', 'Centralise la palette (navy, crème, vert pelouse, ambre) et les polices '
                      'Segoe UI avec repli automatique.'),
]
for a, b in rows:
    r = table.add_row().cells
    r[0].text = a; r[1].text = b
doc.add_paragraph()
p('Les polices utilisées sont Segoe UI (présente sur tous les Windows récents), avec repli '
  'automatique sur la police sans-serif générique du système si elle est absente.')

# ============ 6. CHOIX ERGONOMIQUES ============
doc.add_heading('6. Choix ergonomiques et visuels', level=1)
doc.add_heading('6.1 Couleurs, typographie et hiérarchie', level=2)
bullet('Fond marine minuit (#0D1B2A) : ambiance « stade de nuit », contrastée pour la lecture.')
bullet('Surface crème (#F2EDE3) réservée à la feuille d’indices : la zone la plus importante '
       'est aussi la plus lisible (fort contraste texte/encre #101820).')
bullet('Vert pelouse (#2E7D4F) comme accent principal : filets, bouton VALIDER, états positifs.')
bullet('Ambre (#E8A13D) en petites touches : numéro des indices, contour RECOMMENCER, '
       'avertissements.')
bullet('Typographie Segoe UI : 30 pt pour le titre, 12–14 pt pour le corps, 10 pt espacé pour '
       'les étiquettes ; hiérarchie claire en trois niveaux.')
bullet('Numérotation éditoriale (« QUESTION 01 », « 01…05 », « MATCHDAY / 01 ») inspirée des '
       'affiches de journée de championnat.')
doc.add_heading('6.2 Les huit principes ergonomiques', level=2)
table2 = doc.add_table(rows=1, cols=2)
table2.style = 'Light Grid Accent 1'
h = table2.rows[0].cells
h[0].text = 'Principe'; h[1].text = 'Mise en œuvre concrète'
ergo = [
    ('1. Simplicité', 'Seules les informations nécessaires sont affichées : une question, '
                      'ses indices, un champ, deux boutons, un feedback.'),
    ('2. Lisibilité', 'Contrastes forts (crème/encre, crème/navy), tailles de police '
                      'généreuses, texte d’invite gris clair mais lisible.'),
    ('3. Cohérence', 'Palette unique (Theme.java), même langage visuel dans toutes les '
                     'sections, boutons aux styles réutilisés.'),
    ('4. Visibilité', 'VALIDER est le bouton le plus visible (plein vert) ; RECOMMENCER a un '
                      'contour ambre identifiable ; la catégorie est affichée en permanence.'),
    ('5. Feedback utilisateur', 'Chaque action produit une réaction visible : succès (vert), '
                                 'erreur (rouge), champ vide (ambre), nouvelle question (zone '
                                 'réinitialisée).'),
    ('6. Prévention des erreurs', 'Une réponse vide ne peut pas être acceptée : le bouton '
                                   'VALIDER affiche un avertissement ambre au lieu d’un '
                                   'résultat erroné.'),
    ('7. Contrôle utilisateur', 'Le bouton RECOMMENCER est toujours disponible : l’utilisateur '
                                 'peut abandonner une question à tout moment.'),
    ('8. Organisation', 'Regroupement clair : identité en haut, question au centre, action et '
                         'résultat en bas ; alignements et espacements constants (28 px de '
                         'marges latérales).'),
]
for a, b in ergo:
    r = table2.add_row().cells
    r[0].text = a; r[1].text = b

# ============ 7. CAPTURES D'ÉCRAN ============
doc.add_heading('7. Captures d’écran de l’application finale', level=1)
p('Les captures ci-dessous sont de véritables captures de l’application en cours '
  'd’exécution, générées par le harnais de test (src/ui/TestHarness.java).')
shots = [
    ('test-1-initial.png', 'Écran initial : question chargée, champ vide, feedback neutre.'),
    ('test-2-empty.png', 'Validation d’une réponse vide : avertissement ambre.'),
    ('test-3-wrong.png', 'Validation d’une mauvaise réponse : message rouge.'),
    ('test-4-correct.png', 'Validation de « LIONEL messi » (casse et espaces libres) : message vert.'),
    ('test-5-restarted.png', 'Après RECOMMENCER : nouvelle question, champ et feedback réinitialisés.'),
]
for fname, caption in shots:
    path = os.path.join(ROOT, 'shots', fname)
    if os.path.exists(path):
        doc.add_picture(path, width=Cm(14))
        c = p(caption, italic=True)
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ============ 8. FONCTIONNEMENT ============
doc.add_heading('8. Fonctionnement des principales fonctionnalités', level=1)
doc.add_heading('8.1 Validation de la réponse', level=2)
p('Quand l’utilisateur clique sur VALIDER (ou appuie sur Entrée, le bouton étant le bouton '
  'par défaut du JRootPane), la méthode GameLogic.checkAnswer() est appelée. La réponse est '
  'd’abord normalisée : suppression des espaces de début et de fin, conversion en minuscules. '
  'Elle est ensuite comparée à la réponse principale et à chaque variante acceptée de la '
  'question (ex. « messi », « leo messi », « CR7 »). Trois verdicts sont possibles : CORRECT, '
  'WRONG ou EMPTY.')
doc.add_heading('8.2 Gestion du champ vide', level=2)
p('Si le champ est vide ou ne contient que des espaces, la validation refuse la réponse et '
  'affiche un avertissement ambre : « Veuillez entrer une réponse avant de valider. » '
  'Aucun verdict faux n’est produit.')
doc.add_heading('8.3 Feedback', level=2)
p('La barre de feedback en bas de fenêtre change de couleur, de barre latérale et de texte '
  'selon le verdict. En cas de succès, la réponse attendue est rappelée dans le message.')
doc.add_heading('8.4 Redémarrage', level=2)
p('RECOMMENCER incrémente le numéro de question, tire une nouvelle question aléatoire '
  '(jamais deux fois la même d’affilée si possible), met à jour les indices et la catégorie, '
  'vide le champ et remet le feedback à l’état neutre. La fonction a été testée 20 fois de '
  'suite sans instabilité.')
doc.add_heading('8.5 Résultats des tests', level=2)
table3 = doc.add_table(rows=1, cols=3)
table3.style = 'Light Grid Accent 1'
hh = table3.rows[0].cells
hh[0].text = 'Test'; hh[1].text = 'Résultat attendu'; hh[2].text = 'Résultat obtenu'
tests = [
    ('Réponse correcte', 'Message de succès', 'PASS — message vert affiché'),
    ('Réponse incorrecte', 'Message d’erreur', 'PASS — message rouge affiché'),
    ('Réponse vide', 'Avertissement', 'PASS — avertissement ambre affiché'),
    ('Redémarrage', 'Nouvelle question + champs vidés', 'PASS — question et champ changés'),
    ('20 redémarrages successifs', 'Application stable', 'PASS — aucune erreur'),
    ('Casse différente (« LIONEL messi »)', 'Reconnu comme correct', 'PASS'),
    ('Espaces superflus («  LIONEL messi  »)', 'Reconnu comme correct', 'PASS'),
    ('Touche Entrée', 'Valide la réponse', 'PASS'),
]
for a, b, c in tests:
    r = table3.add_row().cells
    r[0].text = a; r[1].text = b; r[2].text = c

# ============ 9. CONCLUSION ============
doc.add_heading('9. Conclusion', level=1)
p('Ce TP a permis de concevoir puis de réaliser une interface graphique complète en Java '
  'Swing, en suivant un processus en deux temps : d’abord une maquette définissant la '
  'composition, les couleurs et la typographie, ensuite l’implémentation fidèle à cette '
  'maquette. La séparation du code en trois couches (modèle, logique, interface) rend le '
  'projet lisible et maintenable.')
p('Les huit principes ergonomiques ont été appliqués de manière concrète et vérifiable dans '
  'l’interface, et non simplement mentionnés. Les scénarios de test imposés (réponse correcte, '
  'incorrecte, vide, redémarrage, casse, espaces) ont tous été exécutés avec succès.')
p('Les principales compétences travaillées : organisation d’une interface avec les gestionnaires '
  'de mise en page Swing (BorderLayout, BoxLayout), peinture personnalisée avec Graphics2D, '
  'gestion des événements (ActionListener, bouton par défaut), accessibilité (accessibleName), '
  'et démarche de conception centrée utilisateur.')

out_path = os.path.join(ROOT, 'Rapport_TP_GuessWho.docx')
doc.save(out_path)
print('OK ->', out_path)
