package ui;

import javax.swing.*;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.util.HashMap;
import java.util.Map;

/**
 * Petits drapeaux circulaires dessinés à la main (sans bibliothèque externe).
 * Chaque drapeau est un BufferedImage mis en cache.
 */
final class Flags {

    private static final Map<String, ImageIcon> CACHE = new HashMap<>();

    private Flags() {
    }

    /** Retourne l'icône du drapeau correspondant au code pays, ou null si inconnu. */
    static ImageIcon get(String code) {
        return CACHE.computeIfAbsent(code, Flags::draw);
    }

    private static ImageIcon draw(String code) {
        int size = 22;
        BufferedImage img = new BufferedImage(size, size, BufferedImage.TYPE_INT_ARGB);
        Graphics2D g = img.createGraphics();
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);

        switch (code) {
            case "AR" -> { // Argentine : bleu ciel / blanc / bleu ciel
                g.setColor(new Color(0x74ACDF));
                g.fillRect(0, 0, size, size);
                g.setColor(Color.WHITE);
                g.fillRect(0, size / 3, size, size / 3);
                g.setColor(new Color(0xF6B40E));
                g.fillOval(size / 2 - 3, size / 2 - 3, 6, 6);
            }
            case "PT" -> { // Portugal : vert / rouge
                g.setColor(new Color(0x046A38));
                g.fillRect(0, 0, size * 2 / 5, size);
                g.setColor(new Color(0xDA291C));
                g.fillRect(size * 2 / 5, 0, size - size * 2 / 5, size);
                g.setColor(new Color(0xFFDF00));
                g.fillOval(size * 2 / 5 - 4, size / 2 - 4, 8, 8);
            }
            case "DZ" -> { // Algérie : vert / blanc avec croissant et étoile rouges
                g.setColor(new Color(0x006233));
                g.fillRect(0, 0, size / 2, size);
                g.setColor(Color.WHITE);
                g.fillRect(size / 2, 0, size / 2, size);
                // croissant : grand disque rouge puis disque de fond par-dessus
                g.setColor(new Color(0xD21034));
                g.fillOval(size / 2 - 6, size / 2 - 5, 10, 10);
                g.setColor(new Color(0x006233)); // moitié gauche du croissant
                g.fillOval(size / 2 - 3, size / 2 - 5, 10, 10);
                // petite étoile au centre du croissant
                g.setColor(new Color(0xD21034));
                g.fillRect(size / 2 + 1, size / 2 - 1, 3, 2);
            }
            case "EN" -> { // Angleterre : croix de saint George
                g.setColor(Color.WHITE);
                g.fillRect(0, 0, size, size);
                g.setColor(new Color(0xCE1124));
                g.fillRect(size / 2 - 3, 0, 6, size);
                g.fillRect(0, size / 2 - 3, size, 6);
            }
            case "EG" -> { // Égypte : rouge / blanc / noir avec aigle doré simplifié
                g.setColor(new Color(0xCE1126));
                g.fillRect(0, 0, size, size / 3);
                g.setColor(Color.WHITE);
                g.fillRect(0, size / 3, size, size / 3);
                g.setColor(Color.BLACK);
                g.fillRect(0, size * 2 / 3, size, size / 3);
                g.setColor(new Color(0xC09300));
                g.fillOval(size / 2 - 3, size / 2 - 2, 6, 5);
            }
            default -> {
                g.setColor(new Color(0x4A6B52));
                g.fillRect(0, 0, size, size);
            }
        }

        // Contour circulaire
        g.setColor(new Color(0x2E3D33));
        g.drawOval(0, 0, size - 1, size - 1);
        g.dispose();
        return new ImageIcon(img);
    }
}
