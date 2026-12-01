package model;

import java.util.ArrayList;
import java.util.List;

/**
 * Base de donnÃ©es contenant UNIQUEMENT les cinq joueurs imposÃ©s par le TP.
 */
public class PlayerDatabase {

    private final List<Player> players = new ArrayList<Player>();


    public PlayerDatabase() {
        players.add(new Player(
                "Lionel Messi", 11, "L", 1987, 6, 24,
                "Argentine", "AR", "Forward / Right Winger",
                "Winning the 2022 FIFA World Cup and a record eight Ballon d'Or awards."));

        players.add(new Player(
                "Cristiano Ronaldo", 16, "C", 1985, 2, 5,
                "Portuguese", "PT", "Forward / Striker",
                "Five UEFA Champions League titles and his exceptional goal-scoring record."));

        players.add(new Player(
                "Riyad Mahrez", 11, "R", 1991, 2, 21,
                "Algerian", "DZ", "Right Winger",
                "Winning the Premier League with Leicester City in the historic 2015-16 season."));

        players.add(new Player(
                "Jude Bellingham", 14, "J", 2003, 6, 29,
                "English", "EN", "Midfielder / Attacking Midfielder",
                "His outstanding performances for Real Madrid and winning the UEFA Champions League in 2024."));

        players.add(new Player(
                "Mohamed Salah", 12, "M", 1992, 6, 15,
                "Egyptian", "EG", "Right Winger / Forward",
                "Becoming one of Liverpool's greatest goal scorers and winning the Premier League."));
    }

    public List<Player> getPlayers() { return players; }

    public Player get(int index) { return players.get(index); }

    public int size() { return players.size(); }
}



