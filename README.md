# 🎮 Projet Game Analytics

Ce projet est une solution complète de Data Engineering visant à analyser les performances de joueurs de jeux vidéo. Il déploie une architecture conteneurisée comprenant une base de données MySQL, un pipeline ETL automatisé et un Dashboard de visualisation.

## 📋 Fonctionnalités

1.  **Infrastructure Docker** : Déploiement complet via Docker Compose.
2.  **Base de Données** : MySQL 8.0 avec persistance des données.
3.  **Pipeline ETL (Extract-Transform-Load)** :
    * Nettoyage des données (suppression des doublons, gestion des NULL, conversion des types).
    * Gestion de l'intégrité référentielle (filtrage des scores orphelins).
    * Automatisation via script Bash au démarrage.
4.  **Rapport & Visualisation** : Dashboard interactif (Streamlit) affichant les KPIs et classements.

## 🚀 Installation et Lancement

Prérequis : Avoir **Docker Desktop** installé et lancé.

1.  Cloner le projet ou télécharger les sources.
2.  Créer un fichier `.env` à la racine avec le contenu suivant :
    ```ini
    DB_HOST=db
    DB_PORT=3306
    DB_NAME=game_analytics
    DB_USER=root
    DB_PASSWORD=root
    ```
3.  Lancer le projet avec la commande unique :
    ```bash
    cd docker
    docker compose up --build
    ```

Une fois le terminal affichant les logs, ouvrez votre navigateur sur :
👉 **http://localhost:8501**

## 📂 Structure du Projet

* `src/` : Code source Python (ETL, Database, Dashboard).
* `data/raw/` : Fichiers CSV sources (Players.csv, Scores.csv).
* `docker/` : Configuration Docker (Dockerfile, docker-compose.yml).
* `requirements.txt` : Dépendances Python.

## 📊 Rapport de Synthèse

Les statistiques sont générées automatiquement à chaque lancement via le pipeline ETL.
Vous pouvez consulter le rapport dynamique sur le Dashboard :
* **KPIs** : Nombre de joueurs, Score moyen.
* **Classement** : Top 5 des meilleurs joueurs.
* **Analyse** : Répartition des jeux populaires.

## 👤 Auteur
Projet réalisé dans le cadre du mini projet automatisation et test en programmation