package ui;

import java.awt.*;

/**
 * Palette et typographie globales - identite visuelle
 * Â« WHO'S THE PLAYER? Â» (reference : IMAGE 1).
 */
final class Theme {

    // Couleurs de fond et de fenetre
    static final Color DARK = new Color(0x0E1A14);        // fond le plus sombre
    static final Color PANEL = new Color(0x24352B, true); // fond des cartes (translucide)
    static final Color PANEL_SOLID = new Color(0x1E2C24); // fallback opaque
    static final Color LINE = new Color(0x4A6B52);        // filets vert sourd
    static final Color ACCENT = new Color(0x8FBF6F);      // vert clair
    static final Color CREAM = new Color(0xEFEAD8);       // titres creme
    static final Color TEXT = new Color(0xD9D6C9);        // texte des indices
    static final Color MUTED = new Color(0x8FA18F);       // labels secondaires
    static final Color AMBER = new Color(0xE0A458);       // point ambre decoratif

    // Couleurs de feedback
    static final Color OK_FG = new Color(0x9BD9B4);
    static final Color BAD_FG = new Color(0xF0A79A);
    static final Color WARN_FG = new Color(0xF2D39B);
    static final Color BAD_BG = new Color(0x3A2424);
    static final Color WARN_BG = new Color(0x3A3024);

    // Typographie (condensee, style sportif) - rendu a l'echelle 100 %
    // (uiScale force a 1.0 dans Main pour neutraliser le zoom Windows).
    static final Font TITLE = font("Segoe UI", Font.BOLD, 30);
    static final Font SUBTITLE = font("Segoe UI", Font.BOLD, 12);
    static final Font BOX_LABEL = font("Segoe UI", Font.BOLD, 10);
    static final Font CARD_TITLE = font("Segoe UI", Font.BOLD, 20);
    static final Font CARD_VALUE = font("Segoe UI", Font.BOLD, 26);
    static final Font CARD_SUB = font("Segoe UI", Font.BOLD, 10);
    static final Font CARD_TEXT = font("Segoe UI", Font.PLAIN, 12);
    static final Font BADGE = font("Segoe UI", Font.BOLD, 9);
    static final Font SECTION = font("Segoe UI", Font.BOLD, 19);
    static final Font BODY = font("Segoe UI", Font.PLAIN, 11);
    static final Font INPUT = font("Segoe UI", Font.PLAIN, 14);
    static final Font BUTTON = font("Segoe UI", Font.BOLD, 14);
    static final Font BUTTON_SMALL = font("Segoe UI", Font.BOLD, 12);
    static final Font FEED_TITLE = font("Segoe UI", Font.BOLD, 13);
    static final Font FEED_TEXT = font("Segoe UI", Font.PLAIN, 10);

    private static Font font(String family, int style, int size) {
        // Segoe UI est present sur tous les Windows recents ; fallback Dialog.
        for (String f : GraphicsEnvironment.getLocalGraphicsEnvironment()
                .getAvailableFontFamilyNames()) {
            if (f.equalsIgnoreCase(family)) return new Font(family, style, size);
        }
        return new Font(Font.SANS_SERIF, style, size);
    }

    private Theme() {
    }
}
