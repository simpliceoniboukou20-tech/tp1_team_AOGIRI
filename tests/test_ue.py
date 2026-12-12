import pytest

from gestnotes.ue import EC, UE, Semestre


# ............R5................

def test_ec_refuse_coefficient_nul_ou_negatif():
    with pytest.raises(ValueError):
        EC("Algo", 0, 12)
    with pytest.raises(ValueError):
        EC("Algo", -2, 12)


def test_ec_refuse_note_invalide():
    with pytest.raises(ValueError):
        EC("Algo", 2, -1)
    with pytest.raises(ValueError):
        EC("Algo", 2, 21)


def test_ue_refuse_liste_ecs_vide():
    with pytest.raises(ValueError):
        UE("TEST101", 5, [])


def test_ue_refuse_credits_nuls_ou_negatifs():
    ec = EC("EC1", 1, 12)
    with pytest.raises(ValueError):
        UE("TEST101", 0, [ec])
    with pytest.raises(ValueError):
        UE("TEST101", -3, [ec])




def test_r5_regle1_moyenne_suffisante_sans_note_eliminatoire():
    ue = UE("TEST101", 5, [EC("EC1", 1, 12), EC("EC2", 1, 14)])
    assert ue.moyenne() == 13.0
    assert ue.est_validee() is True


def test_r5_regle2_moyenne_suffisante_avec_note_eliminatoire():
    ue = UE("TEST101", 5, [EC("EC1", 1, 4), EC("EC2", 1, 18)])
    assert ue.moyenne() == 11.0
    assert ue.est_validee() is False


def test_r5_regle3_moyenne_insuffisante_sans_note_eliminatoire():
    ue = UE("TEST101", 5, [EC("EC1", 1, 8), EC("EC2", 1, 9)])
    assert ue.moyenne() == 8.5
    assert ue.est_validee() is False


def test_r5_regle4_moyenne_insuffisante_avec_note_eliminatoire():
    ue = UE("TEST101", 5, [EC("EC1", 1, 3), EC("EC2", 1, 8)])
    assert ue.moyenne() == 5.5
    assert ue.est_validee() is False




def test_ue_moyenne_exactement_10_est_validee():
    ue = UE("MATH101", 5, [EC("EC1", 1, 10), EC("EC2", 1, 10)])
    assert ue.moyenne() == 10
    assert ue.est_validee() is True


def test_note_ec_exactement_5_n_est_pas_eliminatoire():
    # Révèle l'anomalie : la note 5 est traitée comme éliminatoire (<= 5 au lieu de < 5)
    ue = UE("MATH102", 5, [EC("EC1", 1, 5), EC("EC2", 1, 15)])
    assert ue.est_validee() is True


def test_note_ec_499_est_eliminatoire():
    ue = UE("MATH103", 5, [EC("EC1", 1, 4.99), EC("EC2", 1, 15.01)])
    assert ue.moyenne() == 10
    assert ue.est_validee() is False


#..........R6............

def test_semestre_refuse_liste_ues_vide():
    with pytest.raises(ValueError):
        Semestre([])


def test_semestre_valide_tous_les_credits_sont_obtenus(ue_mathematiques, ue_informatique):
    semestre = Semestre([ue_mathematiques, ue_informatique])
    assert semestre.est_valide() is True
    assert semestre.credits_obtenus() == 11


def test_semestre_valide_par_compensation_tous_les_credits_sont_obtenus():
    ue1 = UE("UE101", 5, [EC("EC1", 1, 8), EC("EC2", 1, 8)])
    ue2 = UE("UE102", 5, [EC("EC3", 1, 12), EC("EC4", 1, 12)])
    semestre = Semestre([ue1, ue2])

    assert semestre.moyenne() == 10
    assert semestre.est_valide() is True
    assert semestre.credits_obtenus() == 10


def test_semestre_refuse_si_une_ue_est_sous_8():
    ue1 = UE("UE101", 2, [EC("EC1", 1, 7), EC("EC2", 1, 7)])
    ue2 = UE("UE102", 8, [EC("EC3", 1, 14), EC("EC4", 1, 14)])
    semestre = Semestre([ue1, ue2])

    assert semestre.moyenne() == 12.6
    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 8


def test_semestre_refuse_pour_moyenne_insuffisante():
    ue1 = UE("UE101", 5, [EC("EC1", 1, 9), EC("EC2", 1, 9)])
    ue2 = UE("UE102", 5, [EC("EC3", 1, 9), EC("EC4", 1, 9)])
    semestre = Semestre([ue1, ue2])

    assert semestre.moyenne() == 9
    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 0