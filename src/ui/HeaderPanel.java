package ui;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;

/**
 * En-tête : logo football, titre centré « WHO'S THE PLAYER? »,
 * sous-titre vert, label « FOOTBALL MYSTERY / ROUND 01 » à droite
 * avec sa petite barre de progression.
 */
public class HeaderPanel extends JPanel {

    private static final int ROUND_COUNT = 5; // cinq joueurs au total

    private int round = 1;
    private final JProgressBar progress = new JProgressBar(0, ROUND_COUNT);
    private final JLabel roundLabel = new JLabel("FOOTBALL MYSTERY / ROUND 01", SwingConstants.RIGHT);

    public HeaderPanel() {
        setOpaque(false);
        setLayout(new GridBagLayout());
        setBorder(new EmptyBorder(16, 30, 8, 30));

        // --- Logo football dessiné (haut gauche) ---
        JPanel logoPanel = new JPanel(new GridBagLayout()) {
            @Override protected void paintComponent(Graphics g) {
                super.paintComponent(g);
                ((Graphics2D) g).setRenderingHint(RenderingHints.KEY_ANTIALIASING,
                        RenderingHints.VALUE_ANTIALIAS_ON);
            }
        };
        logoPanel.setOpaque(false);
        logoPanel.add(new JLabel(new Icon() {
            @Override public int getIconWidth() { return 42; }
            @Override public int getIconHeight() { return 42; }
            @Override public void paintIcon(Component c, Graphics g, int x, int y) {
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING,
                        RenderingHints.VALUE_ANTIALIAS_ON);
                g2.setColor(new Color(0xE8E4D6));
                g2.fillOval(x, y, 42, 42);
                g2.setColor(new Color(0x15221A));
                // Pentagone central simplifié (motif de ballon)
                int cx = x + 21, cy = y + 21, r = 9;
                int[] px = new int[5], py = new int[5];
                for (int i = 0; i < 5; i++) {
                    double a = -Math.PI / 2 + i * 2 * Math.PI / 5;
                    px[i] = (int) (cx + r * Math.cos(a));
                    py[i] = (int) (cy + r * Math.sin(a));
                }
                g2.fillPolygon(px, py, 5);
                for (int i = 0; i < 5; i++) {
                    int j = (i + 1) % 5;
                    g2.drawLine(px[i], py[i], px[j], py[j]);
                    g2.drawLine(px[i], py[i], x + 21 + (int) ((px[i] - cx) * 2.2),
                            y + 21 + (int) ((py[i] - cy) * 2.2));
                }
                g2.dispose();
            }
        }));

        // --- Titre et sous-titre centrés ---
        JPanel center = new JPanel(new GridBagLayout());
        center.setOpaque(false);
        JLabel title = new JLabel("WHO'S THE PLAYER?", SwingConstants.CENTER) {
            @Override
            protected void paintComponent(Graphics g) {
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING,
                        RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
                FontMetrics fm = g2.getFontMetrics(getFont());
                int w = fm.stringWidth(getText());
                int h = fm.getHeight();
                int x = (getWidth() - w) / 2;
                int y = (getHeight() - h) / 2 + fm.getAscent();
                g2.setFont(getFont());
                g2.setColor(getForeground());
                for (char c : getText().toCharArray()) {
                    g2.drawString(String.valueOf(c), x, y);
                    x += fm.charWidth(c) + 3;
                }
                g2.dispose();
            }

            @Override
            public Dimension getPreferredSize() {
                FontMetrics fm = getFontMetrics(getFont());
                // largeur dessinée = somme(charWidth+3), + marge de sécurité 12px
                int w = 12;
                for (char c : getText().toCharArray()) w += fm.charWidth(c) + 3;
                return new Dimension(w, fm.getHeight() + 4);
            }
        };
        title.setFont(Theme.TITLE);
        title.setForeground(Theme.CREAM);
        JLabel subtitle = new JLabel("SIX CLUES. ONE LEGEND.", SwingConstants.CENTER);
        subtitle.setFont(Theme.SUBTITLE);
        subtitle.setForeground(Theme.ACCENT);
        center.add(title, gbc(0, 0));
        // Largeur fixe : la préférée + marge de sécurité pour l'espacement des lettres.
        center.add(subtitle, gbc(0, 1));

        // --- Round + progression (haut droite) ---
        JPanel right = new JPanel();
        right.setOpaque(false);
        right.setLayout(new BoxLayout(right, BoxLayout.Y_AXIS));
        roundLabel.setFont(Theme.SUBTITLE);
        roundLabel.setForeground(Theme.CREAM);
        progress.setPreferredSize(new Dimension(160, 5));
        progress.setMaximumSize(new Dimension(160, 5));
        progress.setValue(1);
        progress.setForeground(Theme.ACCENT);
        progress.setBackground(new Color(0x24352B));
        progress.setBorderPainted(false);
        progress.setFocusable(false);
        right.add(roundLabel);
        right.add(Box.createVerticalStrut(5));
        right.add(progress);

        GridBagConstraints logoC = new GridBagConstraints();
        logoC.gridx = 0; logoC.gridy = 0; logoC.weightx = 1;
        logoC.anchor = GridBagConstraints.WEST;
        GridBagConstraints centerC = new GridBagConstraints();
        centerC.gridx = 1; centerC.gridy = 0; centerC.weightx = 2;
        GridBagConstraints rightC = new GridBagConstraints();
        rightC.gridx = 2; rightC.gridy = 0; rightC.weightx = 1;
        rightC.anchor = GridBagConstraints.EAST;

        add(logoPanel, logoC);
        add(center, centerC);
        add(right, rightC);
        // Empêche le clipping du titre : largeur minimale = texte + espacement
        setMinimumSize(new Dimension(
                title.getPreferredSize().width + 220, getPreferredSize().height));
    }

    private GridBagConstraints gbc(int x, int y) {
        GridBagConstraints c = new GridBagConstraints();
        c.gridx = x; c.gridy = y;
        return c;
    }

    /** Met à jour le numéro de tour et la barre de progression. */
    public void setRound(int n) {
        this.round = n;
        roundLabel.setText(String.format("FOOTBALL MYSTERY / ROUND %02d", n));
        progress.setValue(Math.min(n, ROUND_COUNT));
    }

    public int getRound() { return round; }
}
