import pytest
from gestnotes.etudiant import Etudiant



def test_creation_valide_avec_email():
    etudiant = Etudiant("ETU123456", "Awa Diallo", "awa@univ.edu")
    assert etudiant.matricule == "ETU123456"
    assert etudiant.nom == "Awa Diallo"
    assert etudiant.email == "awa@univ.edu"


def test_creation_valide_sans_email():
    etudiant = Etudiant("ETU123456", "Awa Diallo")
    assert etudiant.email is None


def test_espaces_autour_du_nom_sont_supprimes():
    etudiant = Etudiant("ETU123456", "  Awa Diallo  ")
    assert etudiant.nom == "Awa Diallo"



@pytest.mark.parametrize(
 "matricule", 
[
    "ETU12345",     # trop court (5 chiffres)
    "ETU1234567",   # trop long (7 chiffres)
    "etu123456",    # minuscules
    "ABC123456",    # mauvais préfixe
    "ETU12A456",    # lettre au milieu
    "ETU123456X",   # caractère en trop à la fin
    " ETU123456",   # espace au début
    "",             # vide
    None,           # absent
    123456,         # mauvais type
])
def test_matricule_invalide_est_refuse(matricule):
    with pytest.raises(ValueError):
        Etudiant(matricule, "Awa Diallo")



@pytest.mark.parametrize(
        "nom_invalide", 
         [
             "", 
             "   ",
             "\t\n", 
             None, 
             123
        ]
        )
def test_nom_invalide_est_refuse(nom_invalide):
    with pytest.raises(ValueError):
        Etudiant("ETU123456", nom_invalide)