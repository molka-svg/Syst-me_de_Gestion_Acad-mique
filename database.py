import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class Database:
    def __init__(self):
        self.client = None
        self.db = None
        
    def connect(self):
        """Établir la connexion à MongoDB Atlas"""
        try:
            mongo_uri = os.getenv('MONGO_URI')
            db_name = os.getenv('DATABASE_NAME')
            
            if not mongo_uri or not db_name:
                print("⚠️ Fichier .env non configuré!")
                mongo_uri = input("🔗 Entrez votre MONGO_URI: ").strip()
                db_name = input("📁 Entrez le nom de la base de données: ").strip()
            
            self.client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
            
            # Tester la connexion
            self.client.admin.command('ping')
            
            self.db = self.client[db_name]
            
            print("="*70)
            print("✅ CONNEXION RÉUSSIE À MONGODB ATLAS!")
            print("="*70)
            print(f"📊 Base de données: {db_name}")
            print(f"🌍 Cluster connecté")
            
            # Afficher les collections existantes
            collections = self.db.list_collection_names()
            if collections:
                print(f"📋 Collections existantes: {', '.join(collections)}")
            else:
                print("📋 Aucune collection (sera créée automatiquement)")
            
            print("="*70)
            return True
            
        except Exception as e:
            print("="*70)
            print("❌ ERREUR DE CONNEXION")
            print("="*70)
            print(f"Erreur: {e}")
            print()
            print("💡 Vérifications:")
            print("   1. Connexion Internet active?")
            print("   2. Username/Password corrects?")
            print("   3. IP autorisée dans Network Access (0.0.0.0/0)?")
            print("="*70)
            return False
    
    def get_collection(self, collection_name):
        """Récupérer une collection"""
        if self.db is None:
            raise Exception("Base de données non connectée!")
        return self.db[collection_name]
    
    def close(self):
        """Fermer la connexion"""
        if self.client:
            self.client.close()
            print("🔌 Connexion fermée.")

# Instance globale
db = Database()