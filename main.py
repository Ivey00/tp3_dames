"""Jouer aux dames à deux dans le terminal : chaque joueur tape son coup, comme c3 d4."""
from dames import Partie
from exceptions import ErreurDames


def lire_coup(texte: str) -> tuple[str, str]:
    """« c3 d4 », « c3-d4 » ou « d4xf6 » donnent ("c3", "d4"). Sinon ValueError."""
    morceaux = texte.replace("-", " ").replace("x", " ").split()
    if len(morceaux) != 2:
        raise ValueError("tapez deux cases, par exemple c3 d4")
    return morceaux[0], morceaux[1]


def main() -> int:
    partie = Partie()
    print("Dames : entrez un coup (d4 e5), sauver, reprendre ou quitter.")
    print(partie.plateau)
    while partie.gagnant is None:
        try:
            texte = input(f"{partie.trait} > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPartie abandonnée.")
            return 0
        if texte.lower() == "quitter":
            print("Partie abandonnée.")
            return 0
        try:
            if texte.lower() == "sauver":
                partie.sauvegarder("partie.json")
                print("Partie sauvegardée dans partie.json.")
                continue
            if texte.lower() == "reprendre":
                partie = Partie.charger("partie.json")
                print("Partie reprise depuis partie.json.")
            else:
                print(partie.jouer(*lire_coup(texte)))
            print(partie.plateau)
        except (ErreurDames, ValueError, OSError) as erreur:
            print(f"Refusé : {erreur}")
    print(f"Les {partie.gagnant}s gagnent !")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
