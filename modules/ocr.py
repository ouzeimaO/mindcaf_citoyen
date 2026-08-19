"""
ocr.py
------
Fait partie du MOTEUR IA (OCR) décrit dans votre architecture :
"L'Interface envoie l'image au Moteur IA. Le Moteur IA extrait le
texte et le renvoie à l'Interface."

Rôle : transformer une image (pixels) en texte réellement exploitable
par le programme (chaîne de caractères Python).
"""

import pytesseract
from PIL import Image
from config import TESSERACT_CMD

pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def extraire_texte(chemin_image: str, langue: str = "fra") -> str:
    """
    Lit une image et retourne le texte qu'elle contient.

    Args:
        chemin_image: chemin de l'image (idéalement déjà améliorée)
        langue: langue attendue dans le document ("fra" = français,
                "eng" = anglais). Le Cameroun étant bilingue, on peut
                aussi utiliser "fra+eng" pour reconnaître les deux.

    Returns:
        Le texte extrait (chaîne de caractères). Chaîne vide si rien
        n'a pu être lu.
    """
    image = Image.open(chemin_image)
    try:
        texte = pytesseract.image_to_string(image, lang=langue)
    except pytesseract.TesseractError:
        # Si la langue demandée n'est pas installée, on retente en anglais
        texte = pytesseract.image_to_string(image, lang="eng")
    return texte.strip()


def extraire_champs(texte: str) -> dict:
    """
    Essaie de repérer des informations précises dans le texte brut
    extrait par l'OCR (ex. numéro de parcelle).

    NOTE PEDAGOGIQUE : ceci est une version simple basée sur la
    recherche de mots-clés. Dans un projet plus avancé, on utiliserait
    des expressions régulières (regex) ou un modèle NLP plus robuste.
    """
    champs = {"numero_parcelle": None, "proprietaire": None}

    for ligne in texte.split("\n"):
        ligne_lower = ligne.lower()
        if "parcelle" in ligne_lower or "titre" in ligne_lower:
            champs["numero_parcelle"] = ligne.strip()
        if "propriétaire" in ligne_lower or "nom" in ligne_lower:
            champs["proprietaire"] = ligne.strip()

    return champs
