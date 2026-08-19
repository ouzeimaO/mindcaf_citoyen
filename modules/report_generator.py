"""
report_generator.py
--------------------
Correspond à la Fonctionnalité 10 ("Impression du Rapport Citoyen").

Dans la première version, le rapport était un simple fichier .txt.
Ici, on génère un vrai PDF mis en forme avec reportlab, présentable
et téléchargeable par le citoyen.
"""

import io
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER


def generer_rapport_citoyen(texte_extrait: str, resultat_conformite: dict,
                             type_document: str = "Non déterminé") -> bytes:
    """
    Construit un rapport PDF de vérification citoyenne et le retourne
    sous forme de bytes (utilisable directement dans st.download_button).
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4,
                             topMargin=2*cm, bottomMargin=2*cm,
                             leftMargin=2*cm, rightMargin=2*cm)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('T', parent=styles['Title'], fontSize=16, alignment=TA_CENTER)
    body_style = ParagraphStyle('B', parent=styles['Normal'], fontSize=10.5, leading=15)

    story = []
    story.append(Paragraph("Rapport de Vérification Citoyenne", title_style))
    story.append(Paragraph("MINDCAF — Plateforme de Digitalisation Foncière", styles['Normal']))
    story.append(Spacer(1, 20))

    conforme = resultat_conformite["conforme"]
    couleur_statut = colors.HexColor("#1a7a1a") if conforme else colors.HexColor("#c0392b")
    statut_texte = "✅ DOCUMENT CONFORME" if conforme else "⚠️ DOCUMENT NON CONFORME"

    statut_style = ParagraphStyle('S', parent=styles['Normal'], fontSize=13,
                                   textColor=colors.white, backColor=couleur_statut,
                                   borderPadding=8, alignment=TA_CENTER)
    story.append(Paragraph(statut_texte, statut_style))
    story.append(Spacer(1, 16))

    infos = [
        ["Date de vérification", datetime.now().strftime("%d/%m/%Y %H:%M")],
        ["Type de document détecté", type_document],
        ["Score de conformité", f"{resultat_conformite['score']} / 100"],
    ]
    t = Table(infos, colWidths=[6*cm, 10*cm])
    t.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#eef2f7')),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 16))

    if resultat_conformite["mentions_manquantes"]:
        story.append(Paragraph("Mentions manquantes ou anomalies détectées :", styles['Heading3']))
        for m in resultat_conformite["mentions_manquantes"]:
            gravite = "🔴 Critique" if m["gravite"] == "critique" else "🟠 Important"
            story.append(Paragraph(f"{gravite} — {m['explication']}", body_style))
        story.append(Spacer(1, 12))

    story.append(Paragraph("Recommandation :", styles['Heading3']))
    if conforme:
        recommandation = ("Votre document présente les mentions administratives attendues. "
                           "Conservez-en une copie et rapprochez-vous du MINDCAF pour toute "
                           "démarche officielle nécessitant l'original.")
    else:
        recommandation = ("Votre document présente des anomalies. Il est recommandé de vous "
                           "rapprocher du service des domaines le plus proche pour faire "
                           "vérifier ou régulariser ce document avant toute transaction.")
    story.append(Paragraph(recommandation, body_style))
    story.append(Spacer(1, 20))

    story.append(Paragraph("Ce rapport est généré automatiquement à titre indicatif et ne "
                            "remplace pas une vérification officielle auprès du MINDCAF.",
                            ParagraphStyle('note', parent=styles['Normal'], fontSize=8,
                                           textColor=colors.grey)))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
