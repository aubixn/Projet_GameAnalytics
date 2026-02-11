#!/bin/bash

# 1. Création des dossiers
echo "Création de l'arborescence..."
mkdir -p data/raw
mkdir -p data/processed
mkdir -p src
mkdir -p logs
mkdir -p docker

# 2. Déplacement des fichiers CSV s'ils sont présents
# On vérifie si les fichiers existent avant de les déplacer [cite: 84]
if [ -f "Players.csv" ]; then
    mv Players.csv data/raw/
    echo "Fichier Players.csv déplacé dans data/raw/"
fi

if [ -f "Scores.csv" ]; then
    mv Scores.csv data/raw/
    echo "Fichier Scores.csv déplacé dans data/raw/"
fi

# 3. Création de l'environnement virtuel Python [cite: 213]
echo "Création de l'environnement virtuel..."
# On essaie python3 ou python selon le système
if command -v python3 &> /dev/null; then
    python3 -m venv .venv
else
    python -m venv .venv
fi

# 4. Création des fichiers vides pour le code source
touch src/__init__.py src/config.py src/database.py src/etl.py src/main.py
touch .env .gitignore requirements.txt README.md docker/Dockerfile docker/docker-compose.yml

echo "Initialisation terminée avec succès !"