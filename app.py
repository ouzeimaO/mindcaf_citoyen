"""
app.py — Version autonome "Espace Citoyen" pour démonstration / soutenance
----------------------------------------------------------------------------
Version publique déployable sur Streamlit Community Cloud, à faire scanner
par le jury via QR code. Ne contient QUE l'espace citoyen (CUc1, CUc2) —
l'espace Archiviste reste volontairement en dehors de ce déploiement public.
"""

import streamlit as st
import os
from datetime import datetime

from modules.ocr import extraire_texte
from modules.classification import classifier_document
from modules.conformity_checker import verifier_conformite
from modules.report_generator import generer_rapport_citoyen
from modules.branding import afficher_bandeau, injecter_styles

st.set_page_config(page_title="MINDCAF - Espace Citoyen", page_icon="🧑", layout="wide")

UPLOADS_DIR = "uploads_demo"
os.makedirs(UPLOADS_DIR, exist_ok=True)

injecter_styles()
st.markdown("""
<style>
.bandeau-demo {
    background-color: #fff4e5; border: 1px solid #f0c878; padding: 10px 14px;
    border-radius: 6px; font-size: 13px; color: #7a5200; margin-bottom: 14px;
}
@media (max-width: 640px) {
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }
    div.stButton > button, div.stDownloadButton > button {
        width: 100%;
        font-size: 14px;
    }
}
</style>
""", unsafe_allow_html=True)

afficher_bandeau("MINDCAF — Espace Citoyen Camerounais", theme="citoyen")

st.markdown(
    "<div class='bandeau-demo'>🎓 <b>Version de démonstration</b> — présentée dans le cadre "
    "d'une soutenance de stage IAI-Cameroun. Aucune donnée réelle du MINDCAF n'est utilisée ici.</div>",
    unsafe_allow_html=True,
)
st.caption("Digitalisation et sécurisation du patrimoine foncier — Délégation Régionale du Nord")

tab_verif, tab_portail, tab_actus, tab_faq = st.tabs([
    "🔍 CUc1 - Soumettre pour vérification", "📖 CUc2 - Guide d'information foncière",
    "📰 Actualités foncières", "❓ Questions fréquentes"
])

# ============================================================
# ONGLET 1 : CUc1
# ============================================================
with tab_verif:
    st.header("CUc1 — Soumettre un titre pour vérification de conformité administrative")
    st.write("Importez une photo de votre titre foncier, plan cadastral ou acte de vente. "
             "Le système analyse automatiquement les mentions administratives attendues.")

    photo = st.file_uploader("Importez une photo de votre document", type=["png", "jpg", "jpeg"])

    if photo is not None:
        nom_fichier = f"citoyen_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        chemin_image = os.path.join(UPLOADS_DIR, nom_fichier)
        with open(chemin_image, "wb") as f:
            f.write(photo.getbuffer())

        col_img, col_res = st.columns([1, 2])
        with col_img:
            st.image(chemin_image, use_container_width=True)

        with col_res:
            with st.spinner("Analyse du document en cours..."):
                texte_extrait = extraire_texte(chemin_image)
                classification = classifier_document(texte_extrait)
                resultat = verifier_conformite(texte_extrait)

            st.write(f"**Type de document détecté :** {classification['type_propose']}")
            st.write(f"**Score de conformité :** {resultat['score']} / 100")
            st.progress(resultat["score"] / 100)

            if resultat["conforme"]:
                st.markdown("<div class='alerte-verte'>✅ Votre document semble conforme aux "
                            "mentions administratives attendues.</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='alerte-rouge'>⚠️ Votre document présente des anomalies. "
                            "Consultez le détail ci-dessous.</div>", unsafe_allow_html=True)

            if resultat["mentions_manquantes"]:
                st.write("**Détail des anomalies :**")
                for m in resultat["mentions_manquantes"]:
                    icone = "🔴" if m["gravite"] == "critique" else "🟠"
                    st.write(f"{icone} **{m['gravite'].capitalize()}** — {m['explication']}")

        st.divider()
        st.subheader("📄 Télécharger mon rapport de vérification")
        pdf_bytes = generer_rapport_citoyen(texte_extrait, resultat, classification["type_propose"])
        st.download_button(
            "📄 Télécharger le rapport PDF",
            data=pdf_bytes,
            file_name=f"rapport_verification_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
            mime="application/pdf",
        )
    else:
        st.info("👆 Importez une photo pour lancer la vérification (ou une photo de n'importe "
                "quel document texte pour tester l'OCR pendant la démo).")

# ============================================================
# ONGLET 2 : CUc2 (enrichi avec recherche + nouvelles rubriques)
# ============================================================
with tab_portail:
    st.header("CUc2 — Consulter le guide d'information foncière")

    recherche_guide = st.text_input("🔎 Rechercher un sujet (ex: bornage, fraude, taxe, contact...)")

    rubriques = [
        ("🏠 Qu'est-ce qu'un titre foncier ?", """
        Le **titre foncier** est le document officiel qui atteste, de manière définitive et
        incontestable, qu'une personne est propriétaire d'une parcelle de terrain au Cameroun.
        Il est délivré par le MINDCAF après une procédure d'immatriculation et fait foi devant
        tous les tribunaux.
        """),
        ("📋 Comment l'obtenir ? — Étapes principales", """
        1. **Constitution du dossier** (demande timbrée, plan de situation, pièce d'identité).
        2. **Dépôt de la demande** au service des domaines.
        3. **Bornage contradictoire** en présence des voisins.
        4. **Enquête de commodo et incommodo** (période d'opposition).
        5. **Passage en Commission Consultative**.
        6. **Immatriculation et délivrance du titre foncier**.
        """),
        ("💰 Frais et taxes foncières", """
        - **Droits de timbre** sur la demande initiale
        - **Frais de bornage** (géomètre-expert)
        - **Taxe d'immatriculation** selon superficie et zone
        - **Taxe foncière annuelle** sur les propriétés immatriculées
        """),
        ("⚖️ Textes juridiques de référence", """
        - **Ordonnance n° 74-1 du 6 juillet 1974** (régime foncier)
        - **Ordonnance n° 74-2 du 6 juillet 1974** (régime domanial)
        - Décrets d'application précisant les procédures d'immatriculation
        """),
        ("🚩 Reconnaître un document frauduleux", """
        - Absence de cachet officiel du MINDCAF
        - Incohérences dans le numéro de parcelle
        - Document manuscrit non authentifié
        - Vendeur pressé refusant toute vérification
        - Prix largement en dessous du marché local
        """),
        ("⚠️ Le danger de la double vente", """
        Vendre la même parcelle à plusieurs acheteurs est l'une des fraudes foncières les plus
        fréquentes. Côté administration, un **Contrôleur de Sécurité** compare chaque nouvelle
        parcelle aux parcelles déjà enregistrées pour détecter ce type de fraude.
        """),
        ("📞 Contacts utiles — Délégation Régionale du Nord", """
        - Délégation Régionale du MINDCAF — Nord, Garoua
        - Service des Domaines de Garoua 1er
        - Conservation Foncière de Garoua

        *(Coordonnées à confirmer avant mise en production réelle.)*
        """),
    ]

    terme = recherche_guide.strip().lower()
    trouve = 0
    for titre, contenu in rubriques:
        if terme and terme not in titre.lower() and terme not in contenu.lower():
            continue
        trouve += 1
        with st.expander(titre, expanded=bool(terme)):
            st.write(contenu)

    glossaire = {
        "Terme": ["Immatriculation", "Bornage", "Livre foncier", "Cadastre", "Acte de vente"],
        "Définition": [
            "Inscription officielle d'une parcelle au registre foncier",
            "Délimitation physique et officielle des limites d'un terrain",
            "Registre officiel recensant tous les titres fonciers",
            "Ensemble des plans et documents décrivant les parcelles d'un territoire",
            "Document juridique constatant le transfert de propriété",
        ]
    }
    if not terme or "glossaire" in terme:
        trouve += 1
        with st.expander("📚 Glossaire des termes fonciers", expanded=bool(terme)):
            st.table(glossaire)

    if terme and trouve == 0:
        st.warning("Aucun résultat pour cette recherche. Essayez un autre mot-clé.")

# ============================================================
# ONGLET 3 : ACTUALITÉS
# ============================================================
with tab_actus:
    st.header("📰 Actualités foncières — Délégation Régionale du Nord")

    actualites = [
        {"date": "10 juillet 2026", "titre": "Campagne de sensibilisation contre la double vente",
         "resume": "La Délégation lance une campagne d'information dans les quartiers de Garoua 1er."},
        {"date": "22 juin 2026", "titre": "Numérisation des archives foncières en cours à Garoua",
         "resume": "Le processus de digitalisation des archives se poursuit à la Délégation Régionale."},
        {"date": "3 mai 2026", "titre": "Rappel : période d'opposition et bornage contradictoire",
         "resume": "La Délégation rappelle l'importance de l'enquête de commodo et incommodo."},
    ]
    for actu in actualites:
        with st.container(border=True):
            st.caption(actu["date"])
            st.markdown(f"**{actu['titre']}**")
            st.write(actu["resume"])

# ============================================================
# ONGLET 4 : FAQ
# ============================================================
with tab_faq:
    st.header("❓ Questions fréquentes")

    faq = [
        ("Cette vérification remplace-t-elle une vérification officielle ?",
         "Non. Cet outil donne une première indication automatisée. Pour toute transaction "
         "importante, une vérification officielle auprès du MINDCAF reste indispensable."),
        ("Mes documents importés sont-ils conservés ?",
         "Non, l'image n'est utilisée que pour l'analyse ponctuelle de cette démonstration."),
        ("Que faire si mon document est signalé comme non conforme ?",
         "Reprenez la photo avec un meilleur éclairage, ou rapprochez-vous du service des domaines."),
    ]
    for question, reponse in faq:
        with st.expander(question):
            st.write(reponse)

st.divider()
st.caption("Prototype académique — IAI-Cameroun — Stage MINDCAF Délégation Régionale du Nord, 2026.")
