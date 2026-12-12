import pytest

from gestnotes.bulletin import classement


def test_classement_ex_aequo():
    """R7 : moyennes 15, 12, 12, 10 -> rangs 1, 2, 2, 4."""
    resultats = [("A", 15), ("B", 12), ("C", 12), ("D", 10)]
    assert classement(resultats) == [
        (1, "A", 15),
        (2, "B", 12),
        (2, "C", 12),
        (4, "D", 10),
    ]


def test_classement_ex_aequo_ne_depend_pas_de_l_ordre_d_entree():
    """R7 : deux étudiants à égalité ont le même rang, quel que soit l'ordre."""
    rangs = [rang for rang, _, _ in classement([("C", 12), ("A", 15), ("B", 12)])]
    assert rangs == [1, 2, 2]


@pytest.mark.parametrize("resultats, rangs_attendus", [
    ([("A", 14), ("B", 14), ("C", 14)], [1, 1, 1]),
    ([("A", 16), ("B", 16), ("C", 10)], [1, 1, 3]),
])
def test_classement_plusieurs_ex_aequo(resultats, rangs_attendus):
    """R7 : le rang suivant un groupe d'ex aequo est sauté."""
    rangs = [rang for rang, _, _ in classement(resultats)]
    assert rangs == rangs_attendus
