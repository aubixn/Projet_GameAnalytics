import streamlit as st
import pandas as pd
from src.database import get_connection

# Configuration de la page (titre, largeur...)
st.set_page_config(page_title="Game Analytics Dashboard", layout="wide")

st.title("🎮 Game Analytics Dashboard")
st.markdown("Suivi des performances des joueurs et des scores.")

# Fonction pour charger les données depuis MySQL
def load_data():
    conn = get_connection()
    if conn:
        # On lit les tables avec Pandas directement depuis la BDD
        df_players = pd.read_sql("SELECT * FROM players", conn)
        df_scores = pd.read_sql("SELECT * FROM scores", conn)
        conn.close()
        return df_players, df_scores
    else:
        return None, None

# Chargement
df_players, df_scores = load_data()

if df_players is not None and df_scores is not None:
    # --- 1. Indicateurs Clés (KPIs) ---
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Joueurs Inscrits", len(df_players))
    
    with col2:
        st.metric("Total Parties Jouées", len(df_scores))
        
    with col3:
        # Score moyen global
        avg_score = df_scores['score'].mean()
        st.metric("Score Moyen", f"{avg_score:.2f}")

    st.divider()

    # --- 2. Graphiques et Analyses ---
    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("🏆 Top 5 des Meilleurs Scores")
        # On joint les tables pour avoir le pseudo du joueur
        # Merge (jointure) pandas équivalent à un JOIN SQL
        top_scores = df_scores.merge(df_players, on='player_id')
        top_scores = top_scores[['nickname', 'game_name', 'score', 'played_at']]
        top_scores = top_scores.sort_values(by='score', ascending=False).head(5)
        st.dataframe(top_scores, hide_index=True)

    with col_right:
        st.subheader("📊 Popularité des Jeux")
        # Compte le nombre de parties par jeu
        games_count = df_scores['game_name'].value_counts()
        st.bar_chart(games_count)

    st.divider()

    # --- 3. Données Brutes (avec filtre) ---
    st.subheader("🔍 Explorer les données")
    show_raw = st.checkbox("Afficher la table complète des joueurs")
    if show_raw:
        st.dataframe(df_players)

else:
    st.error("Impossible de se connecter à la base de données.")