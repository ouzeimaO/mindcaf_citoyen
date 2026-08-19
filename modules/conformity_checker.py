"""
conformity_checker.py
----------------------
Correspond à la méthode verifierConformite() de la classe ModuleIA,
et à la Fonctionnalité 8 ("Vérificateur de Conformité Administrative").

Rôle : analyser le texte extrait d'un document et vérifier la présence
de mentions obligatoires (cachets, mentions légales) pour alerter le
citoyen si son document semble incomplet.

NOTE PEDAGOGIQUE : la détection visuelle d'un VRAI cachet/tampon sur
l'image nécessiterait de la vision par ordinateur (détection de forme
circulaire, template matching avec OpenCV). Ce n'est pas fait ici afin
de garder un MVP réalisable en 10 semaines de stage — c'est un axe
d'évolution possible à mentionner dans vos "Perspectives". Ici, on
vérifie la présence textuelle des mentions légales attendues, avec un
niveau de gravité par mention (une mention "critique" absente rend le
document automatiquement non conforme).
"""

# Chaque mention a un niveau de gravité :
# - "critique"  : son absence rend le document non conforme à elle seule
# - "important" : son absence baisse le score mais n'est pas bloquante seule
MENTIONS_ATTENDUES = [
    {"texte": "république du cameroun", "gravite": "critique",
     "explication": "En-tête officiel obligatoire sur tout document administratif"},
    {"texte": "ministère des domaines", "gravite": "critique",
     "explication": "Identifie l'autorité émettrice (MINDCAF)"},
    {"texte": "titre foncier", "gravite": "important",
     "explication": "Mention du type d'acte foncier"},
    {"texte": "signature", "gravite": "important",
     "explication": "Présence d'une zone de signature (souvent citée en toutes lettres)"},
]


def verifier_conformite(texte_extrait: str) -> dict:
    """
    Vérifie la présence des mentions obligatoires dans le texte extrait
    et calcule un score de conformité.

    Returns:
        dict avec :
        - "conforme" (bool)
        - "score" (int, 0-100)
        - "mentions_manquantes" (liste de dict : texte, gravite, explication)
        - "mentions_presentes" (liste de str)
    """
    texte_lower = texte_extrait.lower()

    mentions_manquantes = []
    mentions_presentes = []

    for mention in MENTIONS_ATTENDUES:
        if mention["texte"] in texte_lower:
            mentions_presentes.append(mention["texte"])
        else:
            mentions_manquantes.append(mention)

    nb_total = len(MENTIONS_ATTENDUES)
    score = round(100 * len(mentions_presentes) / nb_total) if nb_total else 0

    # Non conforme si au moins une mention CRITIQUE manque
    a_une_mention_critique_manquante = any(
        m["gravite"] == "critique" for m in mentions_manquantes
    )

    return {
        "conforme": not a_une_mention_critique_manquante and score >= 75,
        "score": score,
        "mentions_manquantes": mentions_manquantes,
        "mentions_presentes": mentions_presentes,
    }
