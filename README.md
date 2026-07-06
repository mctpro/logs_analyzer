# Analyseur de logs Python

## Description

Ce projet est un script Python permettant d'analyser automatiquement un fichier de logs d'entreprise. 
Le script recherche les lignes contenant le mot **"Erreur"**, les affiche à l'écran, compte le nombre d'erreurs détectées et génère un rapport d'analyse dans mon dossier.
Ce projet a été réalisé dans le cadre de mon apprentissage du langage Python pendant mon BTS SIO SISR.

---

## Fonctionnalités

- Lecture d'un fichier de logs
- Détection des erreurs
- Comptage automatique des erreurs
- Affichage des erreurs détectées
- Génération d'un rapport (`rapport.txt`)
- Calcul du temps d'exécution
- Gestion de l'absence du fichier de logs (`FileNotFoundError`)

---

## Technologie utilisée

- Python 3

---

## Évolutions possibles

- Détection de plusieurs niveaux de gravité (INFO, WARNING, ERROR)
- Analyse de plusieurs fichiers de logs
- Interface graphique
- Export au format CSV ou PDF
- Utilisation de couleurs dans le terminal
- Recherche avec expressions régulières
