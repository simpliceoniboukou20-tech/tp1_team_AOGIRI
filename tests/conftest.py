import pytest
from gestnotes.etudiant import Etudiant
from gestnotes.ue import EC, UE, Semestre


@pytest.fixture
def ue_mathematiques():
    # 6 crédits
    return UE(
        "MATH101",
        6,
        [
            EC("Algèbre", 2, 14),
            EC("Analyse", 1, 12),
        ],
    )


@pytest.fixture
def ue_informatique():
    # 5 crédits (6 + 5 = 11 crédits au total)
    return UE(
        "INFO101",
        5,
        [
            EC("Algorithmique", 3, 15),
            EC("Programmation", 2, 11),
        ],
    )


@pytest.fixture
def etudiant_valide():
    return Etudiant("ETU123456", "Awa Diallo", "awa@univ.edu")


@pytest.fixture
def etudiant_sans_email():
    return Etudiant("ETU654321", "Koffi Mensah")