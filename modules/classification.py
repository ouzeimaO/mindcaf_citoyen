"""
classification.py
------------------
Correspond à la Fonctionnalité 6 ("Classification Documentaire").

Dans la première version, l'agent choisissait le type de document
manuellement. Ici, le système le PROPOSE automatiquement en analysant
les mots-clés présents dans le texte extrait par l'OCR — l'agent peut
ensuite corriger si besoin (l'IA propose, l'humain valide).
"""

# Mots-clés caractéristiques de chaque type de document
MOTS_CLES_PAR_TYPE = {
    "Titre foncier": ["titre foncier", "immatriculation", "livre foncier"],
    "Plan cadastral": ["plan cadastral", "cadastre", "bornage", "coordonnées"],
    "Acte de vente": ["acte de vente", "vendeur", "acheteur", "cession"],
    "Certificat de propriété": ["certificat de propriété", "atteste que"],
}


def classifier_document(texte_extrait: str) -> dict:
    """
    Analyse le texte extrait et propose un type de document avec un
    score de confiance basique (nombre de mots-clés trouvés).

    Returns:
        dict avec "type_propose" (str) et "confiance" (str: "Haute"/"Faible")
    """
    texte_lower = texte_extrait.lower()
    scores = {}

    for type_doc, mots_cles in MOTS_CLES_PAR_TYPE.items():
        score = sum(1 for mot in mots_cles if mot in texte_lower)
        if score > 0:
            scores[type_doc] = score

    if not scores:
        return {"type_propose": "Autre", "confiance": "Faible"}

    type_propose = max(scores, key=scores.get)
    confiance = "Haute" if scores[type_propose] >= 2 else "Faible"

    return {"type_propose": type_propose, "confiance": confiance}
