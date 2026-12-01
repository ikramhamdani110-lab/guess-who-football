package ui;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;

/**
 * Grand panneau de réponse : titre « WHO AM I? », champ de saisie,
 * bouton SUBMIT GUESS (crème) et bouton NEW CHALLENGE (contour),
 * puis la ligne d'aide « USE THE SIX CLUES TO FIND THE PLAYER. »
 */
public class AnswerPanel extends JPanel {

    /** Interface de rappel vers la fenêtre principale. */
    public interface Listener {
        void onSubmit();
        void onNewChallenge();
    }

    private final JTextField field = new JTextField(18);
    private final JButton submit = new JButton("SUBMIT GUESS");
    private final JButton newChallenge = new JButton("NEW CHALLENGE");

    public AnswerPanel(Listener listener) {
        setOpaque(false);
        setLayout(new BoxLayout(this, BoxLayout.Y_AXIS));
        setBorder(new EmptyBorder(14, 60, 12, 60));

        // Titre centré
        JLabel title = new JLabel("WHO AM I?", SwingConstants.CENTER);
        title.setFont(Theme.SECTION);
        title.setForeground(Theme.CREAM);
        title.setAlignmentX(Component.CENTER_ALIGNMENT);

        // Ligne de contrôle : champ + deux boutons
        JPanel controls = new JPanel();
        controls.setOpaque(false);
        controls.setLayout(new BoxLayout(controls, BoxLayout.X_AXIS));
        controls.setBorder(new EmptyBorder(10, 0, 8, 0));

        field.setFont(Theme.INPUT);
        field.setForeground(Theme.CREAM);
        field.setBackground(new Color(0x1A2620));
        field.setCaretColor(Theme.CREAM);
        field.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(Theme.LINE, 1),
                new EmptyBorder(14, 16, 14, 16)));
        field.setMaximumSize(new Dimension(Integer.MAX_VALUE, 52));
        field.getActions(); // noop, garde l'éditor kit par défaut
        setPlaceholder(field, "ENTER PLAYER NAME...");

        submit.setFont(Theme.BUTTON);
        submit.setBackground(Theme.CREAM);
        submit.setForeground(new Color(0x15221A));
        submit.setFocusPainted(false);
        submit.setBorder(new EmptyBorder(15, 32, 15, 32));
        submit.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        submit.addActionListener(e -> listener.onSubmit());
        hover(submit, new Color(0xF7F3E6), Theme.CREAM);

        newChallenge.setFont(Theme.BUTTON_SMALL);
        newChallenge.setForeground(Theme.CREAM);
        newChallenge.setOpaque(false);
        newChallenge.setContentAreaFilled(false);
        newChallenge.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(Theme.CREAM, 1),
                new EmptyBorder(14, 26, 14, 26)));
        newChallenge.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        newChallenge.addActionListener(e -> listener.onNewChallenge());
        hoverOutline(newChallenge);

        Dimension fieldPref = new Dimension(460, 52);
        field.setPreferredSize(fieldPref);
        controls.add(field);
        controls.add(Box.createHorizontalStrut(14));
        controls.add(submit);
        controls.add(Box.createHorizontalStrut(14));
        controls.add(newChallenge);

        // Ligne d'aide
        JLabel help = new JLabel("USE THE SIX CLUES TO FIND THE PLAYER.", SwingConstants.CENTER);
        help.setFont(Theme.BODY);
        help.setForeground(Theme.MUTED);
        help.setAlignmentX(Component.CENTER_ALIGNMENT);

        title.setAlignmentX(Component.CENTER_ALIGNMENT);
        controls.setAlignmentX(Component.CENTER_ALIGNMENT);
        help.setAlignmentX(Component.CENTER_ALIGNMENT);

        add(title);
        add(controls);
        add(help);
    }

    public JTextField getField() { return field; }
    public JButton getSubmitButton() { return submit; }

    /** Efface le champ et remet le placeholder. */
    public void clear() {
        field.setText("");
        setPlaceholder(field, "ENTER PLAYER NAME...");
    }

    // --- placeholder manuel (sans bibliothèque) ---
    private static void setPlaceholder(JTextField f, String placeholder) {
        javax.swing.text.JTextComponent c = f;
        c.putClientProperty("placeholder", placeholder);
        if (f.getText().isEmpty()) {
            f.setForeground(Theme.MUTED);
            f.setText(placeholder);
            f.putClientProperty("showingPlaceholder", Boolean.TRUE);
        }
        f.addFocusListener(new java.awt.event.FocusAdapter() {
            @Override public void focusGained(java.awt.event.FocusEvent e) {
                if (Boolean.TRUE.equals(f.getClientProperty("showingPlaceholder"))) {
                    f.setText("");
                    f.setForeground(Theme.CREAM);
                    f.putClientProperty("showingPlaceholder", Boolean.FALSE);
                }
            }
            @Override public void focusLost(java.awt.event.FocusEvent e) {
                if (f.getText().isEmpty()) {
                    f.setText(placeholder);
                    f.setForeground(Theme.MUTED);
                    f.putClientProperty("showingPlaceholder", Boolean.TRUE);
                }
            }
        });
    }

    private static void hover(JButton b, Color hover, Color normal) {
        b.addMouseListener(new java.awt.event.MouseAdapter() {
            @Override public void mouseEntered(java.awt.event.MouseEvent e) { b.setBackground(hover); }
            @Override public void mouseExited(java.awt.event.MouseEvent e) { b.setBackground(normal); }
        });
    }

    private static void hoverOutline(JButton b) {
        b.addMouseListener(new java.awt.event.MouseAdapter() {
            @Override public void mouseEntered(java.awt.event.MouseEvent e) {
                b.setBorder(BorderFactory.createCompoundBorder(
                        BorderFactory.createLineBorder(Theme.ACCENT, 1),
                        new EmptyBorder(14, 26, 14, 26)));
            }
            @Override public void mouseExited(java.awt.event.MouseEvent e) {
                b.setBorder(BorderFactory.createCompoundBorder(
                        BorderFactory.createLineBorder(Theme.CREAM, 1),
                        new EmptyBorder(14, 26, 14, 26)));
            }
        });
    }
}
