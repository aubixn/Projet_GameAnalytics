import pandas as pd
import numpy as np
import mysql.connector
from src.database import database_connection

def extract_data(filepath):
    """
    EXTRACT : Lit un fichier CSV et retourne un DataFrame Pandas.
    """
    try:
        # Détection automatique du séparateur
        df = pd.read_csv(filepath, sep=None, engine='python')
        
        # Nettoyage des noms de colonnes (minuscules + sans espaces)
        df.columns = df.columns.str.lower().str.strip()
        
        print(f"✅ Extraction réussie : {filepath} ({len(df)} lignes)")
        return df
    except FileNotFoundError:
        print(f"❌ Erreur : Le fichier {filepath} est introuvable.")
        return None
    except Exception as e:
        print(f"❌ Erreur lors de l'extraction de {filepath} : {e}")
        return None

def transform_players(df):
    """
    TRANSFORM (Players) : Nettoie et renomme les colonnes pour correspondre à la BDD.
    """
    df = df.copy()
    
    # 1. Renommage des colonnes (CSV -> BDD)
    rename_mapping = {
        'username': 'nickname',
        'registration_date': 'created_at'
    }
    df = df.rename(columns=rename_mapping)
    
    # 2. Création de updated_at si absent (copie de created_at)
    if 'updated_at' not in df.columns and 'created_at' in df.columns:
        df['updated_at'] = df['created_at']
        
    # 3. Nettoyage des IDs (éviter les 123.0)
    if 'player_id' in df.columns:
        # On force en string et on retire le .0 si c'est un float
        df['player_id'] = df['player_id'].astype(str).str.replace(r'\.0$', '', regex=True)
        # Suppression des doublons
        df = df.drop_duplicates(subset=['player_id'])
    
    # 4. Conversion des dates (C'est ici que ça bloquait souvent)
    for col in ['created_at', 'updated_at']:
        if col in df.columns:
            # On convertit en datetime, les erreurs deviennent NaT
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    print(f"   -> Transformation Players terminée ({len(df)} joueurs valides)")
    return df

def transform_scores(df):
    """
    TRANSFORM (Scores) : Nettoie les données des scores.
    """
    df = df.copy()
    
    # 1. Renommage éventuel
    rename_mapping = {
        'game': 'game_name',
        'date': 'played_at'
    }
    df = df.rename(columns=rename_mapping)
    
    # 2. Nettoyage IDs
    if 'player_id' in df.columns:
        df['player_id'] = df['player_id'].astype(str).str.replace(r'\.0$', '', regex=True)

    # 3. Nettoyage Scores et Dates
    if 'score' in df.columns:
        df = df[df['score'] >= 0]
        
    if 'played_at' in df.columns:
        df['played_at'] = pd.to_datetime(df['played_at'], errors='coerce')
    
    print(f"   -> Transformation Scores terminée ({len(df)} scores valides)")
    return df

def clean_for_sql(df):
    """
    Helper pour convertir proprement les NaN/NaT pandas en None python (NULL SQL)
    """
    # On remplace les NaT (Not a Time) et NaN par None
    # astype(object) est crucial pour permettre le mélange de types (Dates et None)
    return df.astype(object).where(pd.notnull(df), None)

def load_players(df):
    """
    LOAD (Players) : Insère les joueurs dans la base MySQL.
    """
    if df is None or df.empty:
        print("⚠️ Aucune donnée joueur à charger.")
        return

    # --- CORRECTION DE L'ERREUR 'float' ---
    df = clean_for_sql(df)
    # --------------------------------------

    query = """
    INSERT INTO players (player_id, nickname, email, created_at, updated_at)
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
        nickname = VALUES(nickname),
        email = VALUES(email),
        updated_at = VALUES(updated_at)
    """
    
    data = []
    for _, row in df.iterrows():
        data.append((
            row.get('player_id'), 
            row.get('nickname'), 
            row.get('email'), 
            row.get('created_at'), 
            row.get('updated_at')
        ))

    with database_connection() as conn:
        cursor = conn.cursor()
        cursor.executemany(query, data)
        conn.commit()
        print(f"✅ Chargement terminé : {cursor.rowcount} joueurs insérés/mis à jour.")

def load_scores(df):
    """
    LOAD (Scores) : Insère les scores dans la base MySQL.
    """
    if df is None or df.empty:
        print("⚠️ Aucune donnée score à charger.")
        return

    # --- CORRECTION DE L'ERREUR ---
    df = clean_for_sql(df)
    # ------------------------------

    query = """
    INSERT INTO scores (player_id, game_name, score, played_at)
    VALUES (%s, %s, %s, %s)
    """
    
    data = []
    for _, row in df.iterrows():
        data.append((
            row.get('player_id'), 
            row.get('game_name'), 
            row.get('score'), 
            row.get('played_at')
        ))

    with database_connection() as conn:
        cursor = conn.cursor()
        cursor.executemany(query, data)
        conn.commit()
        print(f"✅ Chargement terminé : {cursor.rowcount} scores insérés.")