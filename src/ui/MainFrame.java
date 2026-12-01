package ui;

import model.GameLogic;
import model.Player;
import model.PlayerDatabase;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;

/**
 * Fenêtre principale : assemble l'en-tête, les six cartes d'indices,
 * la zone de réponse et le panneau de feedback, par-dessus le fond « stade ».
 */
public class MainFrame extends JFrame {

    private final GameLogic logic = new GameLogic(new PlayerDatabase());
    private final HeaderPanel header = new HeaderPanel();
    private final ClueCard[] cards = new ClueCard[6];
    private final AnswerPanel answerPanel = new AnswerPanel(new AnswerPanel.Listener() {
        @Override public void onSubmit() { handleSubmit(); }
        @Override public void onNewChallenge() { handleNewChallenge(); }
    });
    private final FeedbackPanel feedbackPanel = new FeedbackPanel();
    private int round = 1;

    public MainFrame() {
        super("WHO'S THE PLAYER? — Football Mystery");

        // Fond : image du stade
        BackgroundPanel background = new BackgroundPanel();
        background.setLayout(new BorderLayout());
        background.setBorder(BorderFactory.createLineBorder(Theme.DARK, 8));

        // ---- En-tête ----
        header.setAlignmentX(Component.CENTER_ALIGNMENT);
        background.add(header, BorderLayout.NORTH);

        // ---- Six cartes d'indices : 3 colonnes x 2 lignes ----
        JPanel clues = new JPanel(new GridLayout(2, 3, 20, 18));
        clues.setOpaque(false);
        String[] labels = {
                "BOX 01 — NAME LENGTH", "BOX 02 — STARTS WITH", "BOX 03 — AGE",
                "BOX 04 — NATIONALITY", "BOX 05 — PLAYS AS", "BOX 06 — KNOWN FOR"
        };
        for (int i = 0; i < 6; i++) {
            cards[i] = new ClueCard(String.format("%02d", i + 1), labels[i]);
            clues.add(cards[i]);
        }
        // Grille dominante verticalement : les cartes s'étirent, peu d'espace vide.
        JPanel center = new JPanel(new BorderLayout(0, 8));
        center.setOpaque(false);
        center.setBorder(new EmptyBorder(12, 48, 10, 48));
        center.add(clues, BorderLayout.CENTER);
        background.add(center, BorderLayout.CENTER);

        // ---- Zone de réponse + feedback ----
        JPanel south = new JPanel();
        south.setOpaque(false);
        south.setLayout(new BoxLayout(south, BoxLayout.Y_AXIS));
        south.setBorder(new EmptyBorder(10, 0, 6, 0));
        answerPanel.setAlignmentX(Component.CENTER_ALIGNMENT);
        feedbackPanel.setAlignmentX(Component.CENTER_ALIGNMENT);
        south.add(answerPanel);
        south.add(feedbackPanel);
        background.add(south, BorderLayout.SOUTH);

        setContentPane(background);

        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setMinimumSize(new Dimension(1000, 640));
        // Cible 1440x900, mais s'adapte si l'écran est plus petit
        Dimension screen = GraphicsEnvironment.getLocalGraphicsEnvironment()
                .getMaximumWindowBounds().getSize();
        setSize(new Dimension(Math.min(1440, screen.width),
                Math.min(900, screen.height)));
        setLocationRelativeTo(null);   // centré sur l'écran
        setExtendedState(getExtendedState() | MAXIMIZED_BOTH);

        // ENTRÉE dans le champ = VALIDER
        getRootPane().setDefaultButton(answerPanel.getSubmitButton());

        showNewChallenge(true);
    }

    /** Charge un nouveau joueur : indices, champ, feedback et round mis à jour. */
    private void showNewChallenge(boolean initial) {
        Player p = logic.pickRandomPlayer();
        for (int i = 0; i < 6; i++) {
            cards[i].setPlayer(p, i);
        }
        if (!initial) {
            round++;
            header.setRound(round);
        }
        answerPanel.clear();
        feedbackPanel.clear();
        answerPanel.getField().requestFocusInWindow();
        // Recalcule la mise en page après le changement d'indices.
        for (ClueCard c : cards) c.revalidate();
        answerPanel.revalidate();
    }

    private void handleSubmit() {
        String guess = answerPanel.getField().getText();
        // Ignore le texte du placeholder si le champ n'a jamais été rempli
        if (Boolean.TRUE.equals(answerPanel.getField()
                .getClientProperty("showingPlaceholder"))) {
            guess = "";
        }
        switch (logic.checkGuess(guess)) {
            case "CORRECT" -> feedbackPanel.showCorrect(logic.getCurrentPlayer().getName());
            case "WRONG" -> feedbackPanel.showWrong();
            default -> feedbackPanel.showEmpty();
        }
    }

    private void handleNewChallenge() {
        showNewChallenge(false);
    }
}
