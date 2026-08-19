# Déployer l'Espace Citoyen (démo soutenance)

Ce dossier est une version **autonome et publique** de l'Espace Citoyen,
prête à déployer sur Streamlit Community Cloud en ~10 minutes.

⚠️ Ne contient PAS l'espace Archiviste (volontairement, pour la confidentialité
des données du MINDCAF — voir le rapport, section sur les environnements de
déploiement).

## Étape 1 : Créer un compte GitHub (si vous n'en avez pas)
Allez sur https://github.com et créez un compte gratuit.

## Étape 2 : Créer un nouveau dépôt (repository)
1. Cliquez sur "New repository"
2. Nom : `mindcaf-citoyen-demo` (ou ce que vous voulez)
3. Cochez "Public"
4. Cliquez "Create repository"

## Étape 3 : Envoyer les fichiers de ce dossier sur GitHub
Option la plus simple (sans ligne de commande) :
1. Sur la page de votre nouveau dépôt, cliquez "uploading an existing file"
2. Glissez-déposez TOUS les fichiers et dossiers présents ici :
   - `app.py`
   - `config.py`
   - `requirements.txt`
   - `packages.txt`
   - le dossier `modules/` (avec ses 5 fichiers .py)
3. Cliquez "Commit changes"

## Étape 4 : Déployer sur Streamlit Community Cloud
1. Allez sur https://share.streamlit.io
2. Connectez-vous avec votre compte GitHub
3. Cliquez "New app"
4. Sélectionnez votre dépôt `mindcaf-citoyen-demo`
5. Fichier principal : `app.py`
6. Cliquez "Deploy"
7. Patientez 2-5 minutes (installation de Tesseract + dépendances)

## Étape 5 : Récupérer votre lien
Une fois déployé, votre app est accessible à une adresse du type :
```
https://mindcaf-citoyen-demo-xxxxx.streamlit.app
```

**Copiez ce lien** et donnez-le-moi (ou utilisez directement l'outil
"Générateur de QR Code" que je vous fournis séparément) pour créer le QR
code que le jury scannera.

## En cas d'erreur au déploiement
Copiez-collez-moi le message d'erreur affiché dans les logs Streamlit Cloud
(bouton "Manage app" > "Logs") — je vous dirai exactement quoi corriger.
