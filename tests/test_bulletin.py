from unittest.mock import Mock
from gestnotes.bulletin import Bulletin, classement
from gestnotes.etudiant import Etudiant
from gestnotes.ue import EC, UE, Semestre


def test_classement_liste_vide():
    assert classement([]) == []


def test_classement_simple():
    resultats = [
        ("ETU000002", 11.5),
        ("ETU000001", 16.0),
        ("ETU000003", 9.0),
    ]
    assert classement(resultats) == [
        (1, "ETU000001", 16.0),
        (2, "ETU000002", 11.5),
        (3, "ETU000003", 9.0),
    ]


def test_classement_ex_aequo_saute_le_rang_suivant():
    resultats = [
        ("ETU000004", 10.0),
        ("ETU000001", 15.0),
        ("ETU000002", 12.0),
        ("ETU000003", 12.0),
    ]
    
    assert classement(resultats) == [
        (1, "ETU000001", 15.0),
        (2, "ETU000002", 12.0),
        (2, "ETU000003", 12.0),
        (4, "ETU000004", 10.0),
    ]


def test_bulletin_contenu_valide():
    etu = Etudiant("ETU123456", "Awa Diallo", "awa@univ.edu")
    sem = Semestre([UE("UE1", 4, [EC("EC1", 1, 14.0)])])
    bul = Bulletin(etu, sem)

    contenu = bul.contenu()
    assert contenu == {
        "matricule": "ETU123456",
        "nom": "Awa Diallo",
        "moyenne": 14.0,
        "mention": "Bien",
        "decision": "Validé",
    }


def test_bulletin_contenu_non_valide():
    etu = Etudiant("ETU123457", "Moussa Traoré", "moussa@univ.edu")
    sem = Semestre([UE("UE1", 4, [EC("EC1", 1, 7.0)])])
    bul = Bulletin(etu, sem)

    contenu = bul.contenu()
    assert contenu == {
        "matricule": "ETU123457",
        "nom": "Moussa Traoré",
        "moyenne": 7.0,
        "mention": "Ajourné",
        "decision": "Non validé",
    }


def test_bulletin_publier_avec_email():
    etu = Etudiant("ETU123456", "Awa Diallo", "awa@univ.edu")
    sem = Semestre([UE("UE1", 4, [EC("EC1", 1, 13.0)])])
    bul = Bulletin(etu, sem)
    service_mail = Mock()

    res = bul.publier(service_mail)

    assert res is True
    service_mail.envoyer.assert_called_once_with(
        "awa@univ.edu",
        "Bulletin de notes - ETU123456",
        "Awa Diallo : moyenne 13.0/20, Assez bien, Validé",
    )


def test_bulletin_publier_sans_email():
    etu = Etudiant("ETU123458", "Saliou Koné", None)
    sem = Semestre([UE("UE1", 4, [EC("EC1", 1, 13.0)])])
    bul = Bulletin(etu, sem)
    service_mail = Mock()

    res = bul.publier(service_mail)

    assert res is False
    service_mail.envoyer.assert_not_called()