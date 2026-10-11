"""Point d'accroche pour l'issue #237.

La création de la clé OpenRouter de l'abonné n'est pas implémentée.
``a_la_confirmation_du_paiement`` est appelé après l'écriture du forfait,
quand un paiement est confirmé : création, renouvellement ou changement
vers un autre forfait payant. La résiliation ne passe pas ici.

#237 branchera cet appel. Il doit rester idempotent : Stripe peut livrer
deux faits distincts pour le même paiement (session de paiement, puis
facture), et réessayer si la réponse HTTP s'est perdue.
"""

from __future__ import annotations


def a_la_confirmation_du_paiement(
    *,
    utilisateur_id: int,
    forfait: str,
    evenement: str,
) -> None:
    """Ne fait rien tant que l'issue #237 n'est pas branchée.

    ``evenement`` vaut ``creation``, ``renouvellement`` ou ``changement``.
    """
    del utilisateur_id, forfait, evenement
