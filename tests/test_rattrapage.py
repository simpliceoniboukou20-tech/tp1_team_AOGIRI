import pytest
from gestnotes.rattrapage import note_apres_rattrapage


def test_rattrapage_sans_note_conserve_session_1():
    assert note_apres_rattrapage(8.5) == 8.5