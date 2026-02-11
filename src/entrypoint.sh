#!/bin/bash

# On arrête le script si une commande échoue
set -e

echo "⏳ Attente de la base de données..."
# (Optionnel : on pourrait ajouter un script wait-for-it, mais le depends_on de Docker aide déjà)

echo "🚀 Lancement du Pipeline ETL..."
python -m src.main

echo "✅ ETL terminé. Lancement du Dashboard..."
exec streamlit run src/dashboard.py --server.port=8501 --server.address=0.0.0.0