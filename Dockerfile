# 1. On part d'une version légère de Python
FROM python:3.11-slim

# 2. On empêche Python de créer des fichiers cache (.pyc) et on force l'affichage des logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. On crée le dossier de travail dans le conteneur
WORKDIR /app

# 4. On installe les dépendances système nécessaires pour MySQL
RUN apt-get update && apt-get install -y \
    pkg-config \
    default-libmysqlclient-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 5. On copie le fichier des dépendances Python
COPY requirements.txt .

# 6. On installe les librairies Python (pandas, mysql-connector, streamlit...)
RUN pip install --no-cache-dir -r requirements.txt

# 7. On copie tout le reste du projet dans le conteneur
COPY . .

# On donne la permission d'exécution au script
RUN chmod +x src/entrypoint.sh

# On lance le script bash
ENTRYPOINT ["src/entrypoint.sh"]