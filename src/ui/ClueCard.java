package ui;

import model.Player;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;

/**
 * Une carte d'indice (les six panneaux « BOX 01..06 »).
 * Reproduit la référence : fond sombre translucide, bordure vert sourd,
 * accent de coin vert, identifiant numéroté, grand titre crème,
 * texte d'indice clair, point ambre décoratif.
 */
public class ClueCard extends JPanel {

    private static final Color CARD_BG = new Color(28, 40, 32, 200);
    private static final Color CARD_LINE = new Color(0x4A6B52);
    private static final Color CORNER = new Color(0x8FBF6F);

    private final String number; // "01".."06"
    private final String label;  // ex. "BOX 01 — NAME LENGTH"

    public ClueCard(String number, String label) {
        this.number = number;
        this.label = label;
        setOpaque(false);
        setLayout(new BorderLayout());
        setBorder(new EmptyBorder(16, 20, 14, 20));
        setPreferredSize(new Dimension(400, 190));
    }

    /** Remplit la carte avec les valeurs issues du joueur courant. */
    public void setPlayer(Player p, int index) {
        removeAll();
        JLabel boxLabel = new JLabel(label.toUpperCase());
        boxLabel.setFont(Theme.BOX_LABEL);
        boxLabel.setForeground(Theme.MUTED);
        add(boxLabel, BorderLayout.NORTH);

        JPanel center = new JPanel();
        center.setOpaque(false);
        center.setLayout(new BoxLayout(center, BoxLayout.Y_AXIS));

        String value;   // information principale (grande, crème, gras)
        String sub;     // sous-titre (petites capitales, vert sourd)
        String text;    // description (petite, blanc doux)
        switch (index) {
            case 0 -> { // NAME LENGTH
                value = String.valueOf(p.getNameLength());
                sub = "LETTERS";
                text = "Letters in the player's commonly used name.";
            }
            case 1 -> { // STARTS WITH
                value = p.getFirstLetter();
                sub = "FIRST LETTER";
                text = "The player's name begins with this letter.";
            }
            case 2 -> { // AGE
                value = String.valueOf(p.getAge());
                sub = "YEARS OLD";
                text = "Born in " + p.getBirthYear() + ".";
            }
            case 3 -> { // NATIONALITY
                value = p.getNationality();
                sub = "NATIONALITY";
                text = "Represented by the national flag.";
            }
            case 4 -> { // PLAYS AS
                value = shortPosition(p.getPosition());
                sub = "POSITION";
                text = p.getPosition() + ".";
            }
            default -> { // KNOWN FOR
                value = "RECORD";
                sub = "CAREER HIGHLIGHT";
                text = p.getKnownFor();
            }
        }

        JLabel valueLabel = new JLabel(value);
        valueLabel.setFont(Theme.CARD_VALUE);
        valueLabel.setForeground(Theme.CREAM);
        valueLabel.setAlignmentX(Component.LEFT_ALIGNMENT);

        JLabel subLabel = new JLabel(sub);
        subLabel.setFont(Theme.CARD_SUB);
        subLabel.setForeground(Theme.ACCENT);
        subLabel.setAlignmentX(Component.LEFT_ALIGNMENT);

        JLabel textLabel = new JLabel(
                "<html><div style='width:330px;line-height:135%'>" + text + "</div></html>");
        textLabel.setFont(Theme.CARD_TEXT);
        textLabel.setForeground(Theme.TEXT);
        textLabel.setAlignmentX(Component.LEFT_ALIGNMENT);

        if (index == 3) { // NATIONALITY : drapeau + pays sur la même ligne
            JPanel nat = new JPanel();
            nat.setOpaque(false);
            nat.setLayout(new BoxLayout(nat, BoxLayout.X_AXIS));
            JLabel flag = new JLabel(Flags.get(p.getFlagCode()));
            flag.setAlignmentY(Component.CENTER_ALIGNMENT);
            nat.add(flag);
            nat.add(Box.createHorizontalStrut(8));
            nat.add(valueLabel);
            nat.setAlignmentX(Component.LEFT_ALIGNMENT);
            center.add(nat);
        } else {
            center.add(valueLabel);
        }
        center.add(Box.createVerticalStrut(2));
        center.add(subLabel);
        center.add(Box.createVerticalStrut(5));
        center.add(textLabel);
        add(center, BorderLayout.CENTER);

        revalidate();
        repaint();
    }

    /** Poste abrégé pour la ligne principale (ex. "FORWARD" pour "Forward / Right Winger"). */
    private static String shortPosition(String position) {
        int slash = position.indexOf('/');
        return (slash > 0 ? position.substring(0, slash) : position)
                .trim().toUpperCase();
    }

    /** Peinture personnalisée : fond translucide, bordure, coin vert, point ambre, numéro. */
    @Override
    protected void paintComponent(Graphics g0) {
        super.paintComponent(g0);
        Graphics2D g = (Graphics2D) g0.create();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        int w = getWidth(), h = getHeight();

        // fond translucide
        g.setColor(CARD_BG);
        g.fillRect(0, 0, w, h);
        // bordure
        g.setColor(CARD_LINE);
        g.drawRect(0, 0, w - 1, h - 1);
        // accent de coin vert (petit triangle haut-gauche)
        g.setColor(CORNER);
        int s = 10;
        int[] xs = {0, s, 0};
        int[] ys = {0, 0, s};
        g.fillPolygon(xs, ys, 3);
        // numéro de boîte dans un petit cercle (haut-droite)
        g.setColor(new Color(0x8FBF6F));
        g.fillOval(w - 24, 8, 17, 17);
        g.setColor(new Color(0x15221A));
        FontMetrics fm = g.getFontMetrics(Theme.BADGE);
        String n = number;
        int tx = w - 22 + (16 - fm.stringWidth(n)) / 2;
        int ty = 6 + (16 - fm.getHeight()) / 2 + fm.getAscent();
        g.setFont(Theme.BADGE);
        g.drawString(n, tx, ty);

        // point ambre décoratif en bas à gauche
        g.setColor(Theme.AMBER);
        g.fillOval(12, h - 16, 7, 7);

        g.dispose();
    }
}
