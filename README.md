# WHO'S THE PLAYER? — Football Mystery

Jeu de devinette en Java Swing realise pour le TP dIHM.
Un joueur mystere est choisi parmi **cinq** legendes du football ; six indices
(name length, starts with, age, nationality, plays as, known for) permettent
de le trouver.

## Joueurs inclus (base de donnees uniquement)

1. Lionel Messi
2. Cristiano Ronaldo
3. Riyad Mahrez
4. Jude Bellingham
5. Mohamed Salah

Lage est **calcule dynamiquement** a partir de lannee de naissance
(`java.time.Year.now()`), jamais code en dur.

---

## Comment compiler et lancer

### Option A - JAR pret a lemploi (le plus simple)

```powershell
cd C:\Users\pc\CodeGPT\guess-who-football
java -jar GuessWhoFootball.jar
```

### Option B - Compiler depuis les sources

```powershell
cd C:\Users\pc\CodeGPT\guess-who-football
javac -encoding UTF-8 -d build (Get-ChildItem src -Recurse -Filter *.java | Select-Object -ExpandProperty FullName)
java -cp build Main
```

> Java 17 ou plus recent est requis.
> Limage de fond doit etre presente dans `resources/background.jpg`
> (elle est aussi integree dans le JAR). Si le fichier est absent, un
> degrade sombre de secours est affiche et un avertissement apparait
> dans la console.

## Structure du projet

```
guess-who-football/
├── src/
│   ├── Main.java                  Point dentree (SwingUtilities.invokeLater)
│   ├── TestGame.java              Tests fonctionnels de la logique (sans interface)
│   ├── model/
│   │   ├── Player.java            Un joueur : nom, longueur, initiale, annee, poste...
│   │   ├── PlayerDatabase.java    Les cinq joueurs imposes
│   │   └── GameLogic.java         Tirage aleatoire + verification de la reponse
│   └── ui/
│       ├── MainFrame.java         Fenetre principale, assemblage des panneaux
│       ├── BackgroundPanel.java   Fond « stade » (image + voile sombre)
│       ├── HeaderPanel.java       Logo, titre, sous-titre, round + progression
│       ├── ClueCard.java          Une carte dindice (les six boites 01..06)
│       ├── Flags.java             Petits drapeaux dessines (Arg, Por, Alg, Ang, Eg)
│       ├── AnswerPanel.java       Champ + SUBMIT GUESS + NEW CHALLENGE
│       ├── FeedbackPanel.java     CORRECT! / NOT QUITE! / PLEASE ENTER A NAME.
│       └── Theme.java             Palette de couleurs et typographie
├── resources/
│   └── background.jpg             Image du stade fournie par lutilisateur
├── screenshots/                   Captures de lapplication en cours dexecution
├── GuessWhoFootball.jar           JAR executable
└── README.md                      Ce fichier
```

## Regles du jeu

- **SUBMIT GUESS** ou la touche **ENTREE** valide la saisie.
- La reponse est comparee **sans tenir compte de la casse** ni des espaces
  superflus.
- Champ vide -> « PLEASE ENTER A NAME. » (prevention derreur).
- **NEW CHALLENGE** tire un autre joueur (jamais deux fois le meme de
  suite si possible), vide le champ et reinitialise le feedback.
- Le compteur « ROUND » en haut a droite progresse a chaque defi.

## Principes IHM appliques

- **Visibilite** : les six indices, les boutons et le feedback sont toujours visibles.
- **Feedback** : chaque action produit une reponse claire et coloree (vert / rouge / ambre).
- **Prevention derreur** : champ vide detecte, placeholder explicite.
- **Controle utilisateur** : nouvelle partie a volonte, saisie libre, touche ENTREE.
- **Coherence** : meme typographie, memes couleurs et memes espacements partout.
- **Simplicite** : pas de menus, pas decran de connexion, pas de modes supplementaires.

## Tests effectues

`java -cp build TestGame` verifie :

- la base contient exactement cinq joueurs avec les bonnes donnees ;
- lage calcule correspond a lannee courante moins lannee de naissance ;
- la longueur du nom (sans espaces) et la premiere lettre ;
- la reponse accepte la casse et les espaces differents, refuse une reponse
  fausse et detecte le champ vide ;
- « nouveau defi » change bien de joueur.
