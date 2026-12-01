package ui;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;

/**
 * Petit panneau de feedback centré sous la zone de réponse.
 * Trois états : CORRECT (vert), NOT QUITE (rouge), PLEASE ENTER A NAME (ambre).
 */
public class FeedbackPanel extends JPanel {

    private final JPanel card = new JPanel();
    private final JLabel title = new JLabel(" ", SwingConstants.CENTER);
    private final JLabel detail = new JLabel(" ", SwingConstants.CENTER);

    public FeedbackPanel() {
        setOpaque(false);
        // Taille fixe : le message n'apparaît ni ne disparaît, seuls les textes changent,
        // ce qui évite tout saut de mise en page (layout stable).
        setPreferredSize(new Dimension(0, 66));
        setLayout(new GridBagLayout()); // centrage vertical + horizontal

        card.setOpaque(false);
        card.setLayout(new BoxLayout(card, BoxLayout.Y_AXIS));
        card.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(Theme.LINE, 1),
                new EmptyBorder(11, 60, 11, 60)));

        title.setFont(Theme.FEED_TITLE);
        title.setForeground(Theme.OK_FG);
        title.setAlignmentX(Component.CENTER_ALIGNMENT);

        detail.setFont(Theme.FEED_TEXT);
        detail.setForeground(Theme.OK_FG);
        detail.setAlignmentX(Component.CENTER_ALIGNMENT);

        card.add(title);
        card.add(detail);
        card.add(Box.createVerticalStrut(1));

        add(card);
    }

    private void show(String t, String d, Color fg, Color border) {
        title.setText(t);
        detail.setText(d);
        title.setForeground(fg);
        detail.setForeground(fg);
        card.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(border, 1),
                new EmptyBorder(11, 60, 11, 60)));
        revalidate();
        repaint();
    }

    public void showCorrect(String playerName) {
        show("CORRECT!", "YOU FOUND THE PLAYER — " + playerName.toUpperCase() + ".",
                Theme.OK_FG, Theme.LINE);
    }

    public void showWrong() {
        show("NOT QUITE!", "TRY AGAIN.", Theme.BAD_FG, Theme.BAD_BG);
    }

    public void showEmpty() {
        show("PLEASE ENTER A NAME.", "THE FIELD CANNOT BE EMPTY.", Theme.WARN_FG, Theme.WARN_BG);
    }

    /** Réinitialise le panneau : le cadre reste en place, sans texte. */
    public void clear() {
        title.setText(" ");
        detail.setText(" ");
        title.setForeground(Theme.MUTED);
        detail.setForeground(Theme.MUTED);
        revalidate();
        repaint();
    }
}
