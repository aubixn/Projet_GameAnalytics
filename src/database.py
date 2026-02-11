import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager
from src.config import Config

def get_connection():
    """Crée une connexion brute à la base de données."""
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        return connection
    except Error as e:
        print(f"Erreur de connexion MySQL : {e}")
        return None

@contextmanager
def database_connection():
    """Context manager pour gérer l'ouverture et la fermeture des connexions."""
    connection = get_connection()
    try:
        yield connection
        connection.commit()
    except Error as e:
        connection.rollback()
        print(f"Erreur transaction : {e}")
        raise e
    finally:
        if connection and connection.is_connected():
            connection.close()

def init_db():
    """Initialise la base de données avec les tables nécessaires."""
    # On se connecte sans spécifier la DB pour pouvoir la créer si elle n'existe pas
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # 1. Création de la Base de Données
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
        print(f"Base de données '{Config.DB_NAME}' prête.")
        
        # On ferme et on se reconnecte à la bonne base via notre fonction
        cursor.close()
        conn.close()
        
        # 2. Création des Tables
        with database_connection() as conn:
            cursor = conn.cursor()
            
            # Table Players
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS players (
                player_id VARCHAR(50) PRIMARY KEY,
                nickname VARCHAR(100),
                email VARCHAR(150),
                created_at DATETIME,
                updated_at DATETIME
            );
            """)
            
            # Table Scores
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS scores (
                score_id INT AUTO_INCREMENT PRIMARY KEY,
                player_id VARCHAR(50),
                game_name VARCHAR(100),
                score INT,
                played_at DATETIME,
                FOREIGN KEY (player_id) REFERENCES players(player_id)
            );
            """)
            print("Tables 'players' et 'scores' vérifiées/créées.")
            
    except Error as e:
        print(f"Erreur lors de l'initialisation de la DB : {e}")

if __name__ == "__main__":
    # Test rapide si on lance ce fichier directement
    init_db()