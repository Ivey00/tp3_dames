"""Commandes de sauvegarde et erreurs de saisie dans le terminal."""
import json

import pytest

import main
from dames import Partie


def simuler(monkeypatch, saisies):
    reponses = iter(saisies)
    monkeypatch.setattr("builtins.input", lambda invite="": next(reponses))


def test_sauver_et_reprendre(monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(tmp_path)
    simuler(monkeypatch, ["d4 e5", "sauver", "e7 d6", "reprendre", "e7 d6", "quitter"])
    assert main.main() == 0
    donnees = json.loads((tmp_path / "partie.json").read_text(encoding="utf-8"))
    assert donnees["trait"] == "noir"
    assert donnees["pieces"]["e5"] == "P"
    sortie = capsys.readouterr().out
    assert "Partie sauvegardée" in sortie
    assert "Partie reprise" in sortie
    assert "2. e7-d6" in sortie
    assert "1. e7-d6" in sortie  # L'historique n'est pas enregistré dans le format du TP.
    assert "Refusé" not in sortie


@pytest.mark.parametrize("contenu", [None, "pas du JSON", '{"trait": "vert", "pieces": {}}',
                                     '{"trait": "noir", "pieces": {"a1": "?"}}'])
def test_reprise_invalide_garde_la_partie(monkeypatch, tmp_path, capsys, contenu):
    monkeypatch.chdir(tmp_path)
    if contenu is not None:
        (tmp_path / "partie.json").write_text(contenu, encoding="utf-8")
    simuler(monkeypatch, ["d4 e5", "reprendre", "e7 d6", "quitter"])
    assert main.main() == 0
    sortie = capsys.readouterr().out
    assert "Refusé" in sortie
    assert "2. e7-d6" in sortie


def test_fin_entree(monkeypatch, capsys):
    def fin(invite=""):
        raise EOFError

    monkeypatch.setattr("builtins.input", fin)
    assert main.main() == 0
    assert capsys.readouterr().out.rstrip().endswith("Partie abandonnée.")


def test_case_invalide_ne_modifie_pas_la_partie():
    partie = Partie()
    avant = partie.plateau.vers_dict()
    with pytest.raises(ValueError):
        partie.jouer("d4", "z11")
    assert partie.plateau.vers_dict() == avant
    assert partie.trait == "blanc"
    assert partie.historique == []
