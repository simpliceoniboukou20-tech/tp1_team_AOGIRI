"""Gestion des notes de rattrapage (règle R9 du cahier des charges)."""

from gestnotes.notes import valider_note


#............etape 1............


def note_apres_rattrapage(note_s1, note_r=None):

   "calcul de la note finale apres ratttrapage(eventuellement)"
   return note_s1



#............etape 2............
"""Gestion des notes de rattrapage (règle R9 du cahier des charges)."""

from gestnotes.notes import valider_note


def note_apres_rattrapage(note_s1, note_r=None):
    """Calcule la note finale après une éventuelle session de rattrapage."""
    valider_note(note_s1)
    if note_r is not None:
        valider_note(note_r)
    return note_s1



#...........etape 3............
def note_apres_rattrapage(note_s1, note_r=None):
    """Calcule la note finale après une éventuelle session de rattrapage."""
    valider_note(note_s1)
    if note_r is not None:
        valider_note(note_r)
        if note_s1 >= 10:
            raise ValueError(
                "Un étudiant ayant au moins 10 en session 1 ne peut pas passer le rattrapage"
            )
    return note_s1




#.............etape 4............
SEUIL_VALIDATION = 10
def note_apres_rattrapage(note_s1, note_r=None):
    valider_note(note_s1)
    if note_r is None:
        return note_s1
    valider_note(note_r)
    if note_s1 >= SEUIL_VALIDATION:
        raise ValueError(
            "Un étudiant ayant au moins 10 en session 1 ne peut pas passer le rattrapage"
        )
    return max(note_s1, note_r)