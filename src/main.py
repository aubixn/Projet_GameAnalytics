import os
import pandas as pd  # Nécessaire pour le filtrage
from src.database import init_db
from src.etl import (
    extract_data, 
    transform_players, 
    transform_scores, 
    load_players, 
    load_scores
)

def main():
    print("🚀 Démarrage du pipeline ETL...")
    
    # 0. Initialisation (création des tables si besoin)
    init_db()
    
    # Chemins vers les fichiers
    DATA_DIR = "data/raw"
    file_players = os.path.join(DATA_DIR, "Players.csv")
    file_scores = os.path.join(DATA_DIR, "Scores.csv")
    
    # Variable pour stocker les IDs valides
    valid_player_ids = []

    # --- PIPELINE JOUEURS ---
    print("\n--- Traitement des JOUEURS ---")
    df_players = extract_data(file_players)
    
    if df_players is not None:
        df_players_clean = transform_players(df_players)
        load_players(df_players_clean)
        
        # On sauvegarde la liste des vrais joueurs pour plus tard
        if 'player_id' in df_players_clean.columns:
            valid_player_ids = df_players_clean['player_id'].unique()
    
    # --- PIPELINE SCORES ---
    print("\n--- Traitement des SCORES ---")
    df_scores = extract_data(file_scores)
    
    if df_scores is not None:
        df_scores_clean = transform_scores(df_scores)
        
        # --- FILTRAGE DES ORPHELINS (La correction est ici) ---
        if len(valid_player_ids) > 0 and 'player_id' in df_scores_clean.columns:
            # On compte combien on avait de lignes avant
            initial_count = len(df_scores_clean)
            
            # On ne garde que les scores dont le player_id est dans la liste des joueurs connus
            df_scores_clean = df_scores_clean[df_scores_clean['player_id'].isin(valid_player_ids)]
            
            # On affiche combien ont été rejetés
            rejected_count = initial_count - len(df_scores_clean)
            if rejected_count > 0:
                print(f"⚠️ Nettoyage : {rejected_count} scores ignorés car le joueur est inconnu.")
        # ------------------------------------------------------
        
        load_scores(df_scores_clean)
        
    print("\n✨ Pipeline terminé avec succès !")

if __name__ == "__main__":
    main()