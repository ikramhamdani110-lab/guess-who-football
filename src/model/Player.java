package model;
import java.time.LocalDate;
/**
 * Représente un joueur de football avec les six indices du jeu.
 * L'âge est calculé dynamiquement à partir de l'année de naissance.
 */
public class Player {

    private final String name;        // nom complet utilisé (ex: "Lionel Messi")
    private final int nameLength;     // nombre de lettres (sans espaces)
    private final String firstLetter; // première lettre du nom
    private final int birthYear;      // année de naissance
    private final String nationality; // nationalité (ex: "Argentine")
    private final String flagCode;    // code du drapeau (voir ui/Flags.java)
    private final String position;    // poste
    private final String knownFor;    // fait marquant

    private final int birthMonth;
    private final int birthDay;
    public Player(String name, int nameLength, String firstLetter, int birthYear,
                  int birthMonth, int birthDay,
                  String nationality, String flagCode, String position, String knownFor) {
        this.name = name;
        this.nameLength = nameLength;
        this.firstLetter = firstLetter;
        this.birthYear = birthYear;
        this.birthMonth = birthMonth;
        this.birthDay = birthDay;
        this.nationality = nationality;
        this.flagCode = flagCode;
        this.position = position;
        this.knownFor = knownFor;
    }

    /** Âge actuel calculé à partir de l'année de naissance (jamais codé en dur). */
    public int getAge() {
        LocalDate birth = LocalDate.of(birthYear, birthMonth, birthDay);
        LocalDate today = LocalDate.now();
        int age = today.getYear() - birthYear;
        if (today.isBefore(birth.withYear(today.getYear()))) age--;
        return age;
    }

    public String getAgeText() {
        return getAge() + " YEARS OLD / BORN " + birthYear + ".";
    }

    public int getBirthYear()      { return birthYear; }
    public String getName()        { return name; }
    public int getNameLength()     { return nameLength; }
    public String getFirstLetter() { return firstLetter; }
    public String getNationality() { return nationality; }
    public String getFlagCode()    { return flagCode; }
    public String getPosition()    { return position; }
    public String getKnownFor()    { return knownFor; }
}
