import pytest
from gestnotes.notes import moyenne_ponderee, valider_note, mention


        #.......... R1 .........




@pytest.mark.parametrize(
    "note",
    [0, 0.0, 0.01, 10, 12.5, 19.99, 20, 20.0]
)
def test_valider_note_accepte_nombres_dans_intervalle(note):
    assert valider_note(note) == note

@pytest.mark.parametrize(
    "note_hors_limites",
    [-0.01, -1, -15.5, 20.01, 21, 45]
)
def test_valider_note_refuse_nombres_hors_intervalle(note_hors_limites):
    with pytest.raises(ValueError):
        valider_note(note_hors_limites)


@pytest.mark.parametrize(
      "type_invalide",
      [
          True,
          False,
          "12",
          "dix",
          "",
          None,
          [10],
          (12,),
          {"note": 15},
          float("nan"),
          float("inf"),
          float("-inf"),
      ],
  )
def test_valider_note_refuse_types_incorrects(type_invalide):
    with pytest.raises(ValueError):
        valider_note(type_invalide)


       #..........R2 .........


def test_moyenne_ponderee_cas_nominal():
    assert moyenne_ponderee([10, 14], [1,1]) == 12.0

def test_moyenne_ponderee_coefficients_differents():
    # (10*1 + 16*3) / (1+3) = 58/4 = 14.5
    assert moyenne_ponderee([10, 16], [1, 3]) == 14.5

def test_moyenne_ponderee_une_seule_note():
    assert moyenne_ponderee([15], [3]) == 15.0

def test_moyenne_ponderee_coefficients_decimaux():
    assert moyenne_ponderee([12, 16],[0.5, 1.5]) == 15.0

def test_moyenne_ponderee_arrondi_deux_decimales():
    assert moyenne_ponderee([10, 11, 11], [1, 1, 1]) == 10.67 


@pytest.mark.parametrize(
    "notes, coefficients",
    [
        ([], []),               #listes vides
        ([12, 14],[1]),         #longueurs différentes (notes plus longues)
        ([12], [1, 2]),         #longueurs différentes (coefficients plus longs)
        ([-1, 15], [1, 1]),     #note negative (invalide par R1)
        ([12, 21], [1, 1]),     #note > 20 (invalide par R1)
        (["12", 15], [1, 1]),   #note de type texte (invalide par R1)
        ([True, 15], [1, 1]),   #note de type booléen (invalide par R1)
        ([12, 15], [1, 0]),     #coefficient nul (invalide par R2)
        ([12, 15], [1, -1]),    #coefficient negatif (invalide par R2)
        ([12, 15], [1, "2"]),   #coefficient de type texte (invalide par R2)
        ([12, 15], [1, None]),  #coefficient de type None (invalide par R2)

    ],
)

def test_moyenne_ponderee_cas_erreurs(notes, coefficients):
    with pytest.raises(ValueError):
        moyenne_ponderee(notes, coefficients)





#................R3...................


@pytest.mark.parametrize(
    "moyenne, mention_attendue",
    [
        (0, "Ajourné"),
        (9.99, "Ajourné"),
        (10, "Passable"),
        (11.99, "Passable"),
        (12, "Assez bien"),
        (13.99, "Assez bien"),
        (14, "Bien"),
        (15.99, "Bien"),
        (16, "Très bien"),
        (20, "Très bien"),
    ],
)
def test_mention_valeurs_limitea(moyenne, mention_attendue):
    assert mention(moyenne) == mention_attendue