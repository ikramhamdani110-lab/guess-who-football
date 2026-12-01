package ui;

import javax.imageio.ImageIO;
import javax.swing.*;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.InputStream;

/**
 * Fond d'écran : image du stade chargée depuis resources/background.jpg,
 * mise à l'échelle pour couvrir toute la fenêtre, avec un voile sombre
 * translucide pour garantir la lisibilité du texte.
 * Si le fichier est absent, un dégradé sombre de secours est dessiné.
 */
public class BackgroundPanel extends JPanel {

    private static final Color OVERLAY = new Color(10, 16, 12, 160); // voile sombre
    private static final Color EDGE_SHADE = new Color(0, 0, 0, 90);  // assombrissement des bords

    private BufferedImage image;

    public BackgroundPanel() {
        setOpaque(false);
        loadImage();
    }

    private void loadImage() {
        // 1) Essai depuis le classpath (JAR)
        try (InputStream in = getClass().getResourceAsStream("/background.jpg")) {
            if (in != null) {
                image = ImageIO.read(in);
                return;
            }
        } catch (Exception ignored) {
        }
        // 2) Essai depuis le disque (exécution directe depuis le projet)
        try {
            File f = new File("resources/background.jpg");
            if (f.exists()) {
                image = ImageIO.read(f);
            }
        } catch (Exception ignored) {
        }
        if (image == null) {
            System.err.println("AVERTISSEMENT : resources/background.jpg introuvable — "
                    + "fond de secours (dégradé sombre) utilisé.");
        }
    }

    @Override
    protected void paintComponent(Graphics g0) {
        super.paintComponent(g0);
        Graphics2D g = (Graphics2D) g0.create();
        int w = getWidth(), h = getHeight();

        if (image == null) {
            // Fond de secours : dégradé sombre « pelouse de nuit »
            g.setPaint(new GradientPaint(0, 0, new Color(0x0D1A12), 0, h, new Color(0x1A2A1E)));
        } else {
            // « Cover » : mise à l'échelle proportionnelle pour couvrir tout le panneau
            double scale = Math.max((double) w / image.getWidth(),
                    (double) h / image.getHeight());
            int iw = (int) (image.getWidth() * scale);
            int ih = (int) (image.getHeight() * scale);
            g.setRenderingHint(RenderingHints.KEY_INTERPOLATION,
                    RenderingHints.VALUE_INTERPOLATION_BILINEAR);
            g.drawImage(image, (w - iw) / 2, (h - ih) / 2, iw, ih, null);
        }

        // Voile sombre uniforme pour la lisibilité
        g.setColor(OVERLAY);
        g.fillRect(0, 0, w, h);

        // Assombrissement doux des bords (vignettage)
        g.setPaint(new GradientPaint(0, 0, EDGE_SHADE, 0, h / 3, new Color(0, 0, 0, 0)));
        g.fillRect(0, 0, w, h / 3);
        g.setPaint(new GradientPaint(0, h, EDGE_SHADE, 0, h * 2 / 3, new Color(0, 0, 0, 0)));
        g.fillRect(0, h * 2 / 3, w, h / 3);

        g.dispose();
    }
}
