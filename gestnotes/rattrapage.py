"""Gestion des notes de rattrapage (règle R9 du cahier des charges)."""

from gestnotes.notes import valider_note



SEUIL_VALIDATION = 10
def note_apres_rattrapage(note_s1, note_r=None):

   "calcul de la note finale apres ratttrapage(eventuellement)"
   return note_s1