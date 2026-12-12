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