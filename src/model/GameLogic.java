package model;

import java.util.Random;

/**
 * Logique du jeu : sélection aléatoire d'un joueur parmi les cinq,
 * et vérification de la réponse de l'utilisateur.
 * Évite de choisir deux fois le même joueur consécutivement.
 */
public class GameLogic {

    private final PlayerDatabase database;
    private final Random random = new Random();
    private int currentIndex = -1;
    private int previousIndex = -1;

    public GameLogic(PlayerDatabase database) {
        this.database = database;
    }

    /** Choisit un joueur au hasard, différent du précédent si possible. */
    public Player pickRandomPlayer() {
        int n = database.size();
        int choice;
        do {
            choice = random.nextInt(n);
        } while (n > 1 && choice == previousIndex);
        previousIndex = currentIndex;
        currentIndex = choice;
        return database.get(choice);
    }

    /**
     * Vérifie la réponse de l'utilisateur.
     * Espaces superflus retirés, casse ignorée.
     * @return "EMPTY", "CORRECT" ou "WRONG"
     */
    public String checkGuess(String guess) {
        if (guess == null) return "EMPTY";
        String cleaned = guess.trim();
        if (cleaned.isEmpty()) return "EMPTY";

        Player current = database.get(currentIndex);
        String answer = current.getName().replaceAll("\\s+", " ").toLowerCase();
        String attempt = cleaned.replaceAll("\\s+", " ").toLowerCase();
        return attempt.equals(answer) ? "CORRECT" : "WRONG";
    }

    public Player getCurrentPlayer() {
        return currentIndex < 0 ? null : database.get(currentIndex);
    }
}
