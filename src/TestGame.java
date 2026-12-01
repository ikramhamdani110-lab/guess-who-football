import model.GameLogic;
import model.Player;
import model.PlayerDatabase;

/**
 * Test fonctionnel sans interface : vérifie la base de données,
 * le calcul d'âge, la sélection aléatoire et la vérification des réponses.
 */
public class TestGame {

    public static void main(String[] args) {
        PlayerDatabase db = new PlayerDatabase();
        GameLogic logic = new GameLogic(db);

        // 1) Cinq joueurs exactement
        check("database size == 5", db.size() == 5);

        // 2) Âges calculés dynamiquement (2026 - année de naissance)
        String[] names = {"Lionel Messi", "Cristiano Ronaldo", "Riyad Mahrez",
                          "Jude Bellingham", "Mohamed Salah"};
        int[] births = {1987, 1985, 1991, 2003, 1992};
        for (int i = 0; i < db.size(); i++) {
            Player p = db.get(i);
            check("name " + i, p.getName().equals(names[i]));
            check("age " + p.getName(),
                    p.getAge() == java.time.Year.now().getValue() - births[i]);
        }
        check("Messi age text", db.get(0).getAgeText().equals("39 YEARS OLD / BORN 1987."));

        // 3) Longueurs de nom (sans espaces) et premières lettres
        check("Messi length 11", db.get(0).getNameLength() == 11);
        check("Ronaldo length 16", db.get(1).getNameLength() == 16);
        check("Bellingham length 14", db.get(3).getNameLength() == 14);
        check("Messi first letter", db.get(0).getFirstLetter().equals("L"));

        // 4) Réponses : correcte / casse ignorée / espaces / vide / fausse
        logic.pickRandomPlayer();
        Player current = logic.getCurrentPlayer();
        check("correct exact", logic.checkGuess(current.getName()).equals("CORRECT"));
        check("correct case", logic.checkGuess(current.getName().toUpperCase()).equals("CORRECT"));
        check("correct spaces", logic.checkGuess("  " + current.getName() + "  ").equals("CORRECT"));
        check("empty", logic.checkGuess("   ").equals("EMPTY"));
        check("empty null", logic.checkGuess(null).equals("EMPTY"));
        check("wrong", logic.checkGuess("Kylian Mbappe").equals("WRONG"));

        // 5) Nouveau défi : joueur différent du précédent (sur plusieurs tirages)
        boolean changed = false;
        for (int i = 0; i < 20; i++) {
            Player before = logic.getCurrentPlayer();
            logic.pickRandomPlayer();
            if (!logic.getCurrentPlayer().getName().equals(before.getName())) {
                changed = true;
                break;
            }
        }
        check("new challenge changes player", changed);

        System.out.println("Tous les tests sont passes.");
    }

    private static void check(String label, boolean ok) {
        System.out.println((ok ? "[OK]   " : "[FAIL] ") + label);
        if (!ok) System.exit(1);
    }
}
