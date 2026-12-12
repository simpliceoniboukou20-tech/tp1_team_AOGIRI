import pytest
from gestnotes.rattrapage import note_apres_rattrapage


#............etape 1............

def test_rattrapage_sans_note_conserve_session_1():
    assert note_apres_rattrapage(8.5) == 8.5


#............etape 2............

@pytest.mark.parametrize("note_invalide", [-1, 21, "10", None, True])
def test_rattrapage_refuse_note_s1_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_invalide)


@pytest.mark.parametrize("note_invalide", [-0.5, 20.5, "12", False])
def test_rattrapage_refuse_note_r_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(8.0, note_invalide)


#.........etape 3............


"""Tests unitaires de la règle R9 (rattrapage)."""


def test_rattrapage_sans_note_conserve_session_1():
    assert note_apres_rattrapage(8.5) == 8.5


def test_rattrapage_sans_note_avec_session_1_validee_conserve_session_1():
    assert note_apres_rattrapage(14.0) == 14.0


@pytest.mark.parametrize("note_invalide", [-1, 21, "10", None, True])
def test_rattrapage_refuse_note_s1_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_invalide)


@pytest.mark.parametrize("note_invalide", [-0.5, 20.5, "12", False])
def test_rattrapage_refuse_note_r_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(8.0, note_invalide)


@pytest.mark.parametrize("note_s1_admise", [10, 10.0, 12.5, 19.0])
def test_rattrapage_refuse_si_session_1_deja_validee(note_s1_admise):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1_admise, 15.0)






#...........etape4..............
"""Tests unitaires de la règle R9 (rattrapage)."""
def test_rattrapage_sans_note_conserve_session_1():
    assert note_apres_rattrapage(8.5) == 8.5


def test_rattrapage_sans_note_avec_session_1_validee_conserve_session_1():
    assert note_apres_rattrapage(14.0) == 14.0


@pytest.mark.parametrize("note_invalide", [-1, 21, "10", None, True])
def test_rattrapage_refuse_note_s1_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_invalide)


@pytest.mark.parametrize("note_invalide", [-0.5, 20.5, "12", False])
def test_rattrapage_refuse_note_r_invalide(note_invalide):
    with pytest.raises(ValueError):
        note_apres_rattrapage(8.0, note_invalide)


@pytest.mark.parametrize("note_s1_admise", [10, 10.0, 12.5, 19.0])
def test_rattrapage_refuse_si_session_1_deja_validee(note_s1_admise):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1_admise, 15.0)


def test_rattrapage_retient_meilleure_note_si_rattrapage_superieur():
    assert note_apres_rattrapage(7.5, 13.0) == 13.0


def test_rattrapage_retient_session_1_si_rattrapage_inferieur():
    assert note_apres_rattrapage(9.99, 6.0) == 9.99