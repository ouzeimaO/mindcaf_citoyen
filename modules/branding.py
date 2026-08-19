"""
branding.py
-----------
Bandeau visuel partagé par toutes les pages, pour que l'interface Streamlit
respecte EXACTEMENT la charte du prototype PowerPoint de soutenance :
  - Bandeau tricolore (vert / rouge / or) en haut de chaque écran
  - En-tête vert pour l'Espace Archiviste et le Super Admin
  - En-tête rouge terre cuite pour l'Espace Citoyen
  - Liseré or sous l'en-tête
"""

import streamlit as st
from config import COULEUR_PRIMARY, COULEUR_CITOYEN, COULEUR_GOLD


def afficher_bandeau(titre: str, theme: str = "archiviste"):
    """
    Affiche le bandeau de marque en haut de la page.
    theme : "archiviste" (vert), "citoyen" (rouge), ou "superadmin" (vert).
    Responsive : la taille du texte s'adapte automatiquement à la largeur
    de l'écran (PC comme mobile) grâce à clamp().
    """
    couleur_header = COULEUR_CITOYEN if theme == "citoyen" else COULEUR_PRIMARY

    st.markdown(f"""
    <div style="display:flex; height:6px; border-radius:4px 4px 0 0; overflow:hidden; margin-bottom:0;">
        <div style="flex:1; background:{COULEUR_PRIMARY};"></div>
        <div style="flex:1; background:{COULEUR_CITOYEN};"></div>
        <div style="flex:1; background:{COULEUR_GOLD};"></div>
    </div>
    <div style="background:{couleur_header}; padding:clamp(10px,3vw,16px) clamp(12px,4vw,20px); border-radius:0;">
        <span style="color:white; font-size:clamp(15px,4.2vw,22px); font-weight:700; line-height:1.3; word-break:break-word;">🏛️ {titre}</span>
    </div>
    <div style="height:4px; background:{COULEUR_GOLD}; border-radius:0 0 4px 4px; margin-bottom:20px;"></div>
    """, unsafe_allow_html=True)


def injecter_styles():
    """CSS commun (alertes, boutons) réutilisé par toutes les pages."""
    st.markdown(f"""
    <style>
    .alerte-rouge {{
        background-color: #fdecea; border-left: 6px solid #c0392b;
        padding: 14px; border-radius: 6px; color: #641e16; font-weight: 600;
    }}
    .alerte-verte {{
        background-color: #eafaf1; border-left: 6px solid #1a7a1a;
        padding: 14px; border-radius: 6px; color: #145a32; font-weight: 600;
    }}
    .alerte-or {{
        background-color: #fff8e1; border-left: 6px solid {COULEUR_GOLD};
        padding: 14px; border-radius: 6px; color: #7a5c00; font-weight: 600;
    }}
    .bloc-ocr {{
        background-color: #e8f0fe; padding: 14px; border-radius: 6px;
        white-space: pre-wrap; font-family: monospace;
    }}
    div.stButton > button {{
        border-radius: 6px;
    }}
    @media (max-width: 640px) {{
        .block-container {{
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }}
        div.stButton > button, div.stDownloadButton > button {{
            width: 100%;
            font-size: 14px;
        }}
    }}
    </style>
    """, unsafe_allow_html=True)
