import javax.swing.SwingUtilities;
import javax.swing.UIManager;
import ui.MainFrame;

/**
 * Point d'entrée du jeu « WHO'S THE PLAYER? ».
 * Lance l'interface sur l'EDT (Event Dispatch Thread).
 */
public class Main {

    public static void main(String[] args) {
        // Neutralise la mise à l'échelle DPI de Windows (sinon l'interface
        // est rendue deux fois trop grande sur les écrans en 150/200 %).
        System.setProperty("sun.java2d.uiScale", "1.0");
        SwingUtilities.invokeLater(() -> {
            try {
                // Supprime les effets visuels par défaut de Swing
                UIManager.setLookAndFeel(UIManager.getCrossPlatformLookAndFeelClassName());
            } catch (Exception ignored) {
            }
            new MainFrame().setVisible(true);
        });
    }
}
