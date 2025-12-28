from datetime import datetime
from bson.objectid import ObjectId
from pymongo import ASCENDING, DESCENDING
from models import Cours
from database import db

class CoursCRUD:
    def __init__(self):
        self.collection = db.get_collection('cours')
        self._create_indexes()
    
    def _create_indexes(self):
        """Créer les index"""
        try:
            self.collection.create_index([("code", ASCENDING)], unique=True)
            self.collection.create_index([("niveau", ASCENDING)])
        except Exception:
            pass
    
    # ==================== CREATE ====================
    
    def ajouter(self, cours: Cours):
        """Ajouter un cours"""
        try:
            result = self.collection.insert_one(cours.to_dict())
            print(f"✅ Cours '{cours.code} - {cours.nom}' ajouté avec l'ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            print(f"❌ Erreur lors de l'ajout: {e}")
            return None
    
    def ajouter_plusieurs(self, cours_list: list):
        """Ajouter plusieurs cours"""
        try:
            docs = [c.to_dict() for c in cours_list]
            result = self.collection.insert_many(docs)
            print(f"✅ {len(result.inserted_ids)} cours ajoutés")
            return result.inserted_ids
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    # ==================== READ ====================
    
    def lire_tous(self):
        """Lire tous les cours"""
        try:
            cours_list = list(self.collection.find())
            return [Cours.from_dict(c) for c in cours_list]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def lire_par_code(self, code: str):
        """Lire un cours par code"""
        try:
            result = self.collection.find_one({"code": code})
            if result:
                return Cours.from_dict(result)
            else:
                print(f"❌ Cours '{code}' non trouvé")
                return None
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return None
    
    def rechercher_par_niveau(self, niveau: str):
        """Rechercher cours par niveau"""
        try:
            cours_list = list(self.collection.find({"niveau": niveau}))
            return [Cours.from_dict(c) for c in cours_list]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def rechercher_par_enseignant(self, enseignant: str):
        """Rechercher cours par enseignant"""
        try:
            cours_list = list(self.collection.find(
                {"enseignant": {"$regex": enseignant, "$options": "i"}}
            ))
            return [Cours.from_dict(c) for c in cours_list]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    # ==================== UPDATE ====================
    
    def modifier(self, code: str, modifications: dict):
        """Modifier un cours"""
        try:
            result = self.collection.update_one(
                {"code": code},
                {"$set": modifications}
            )
            
            if result.modified_count > 0:
                print("✅ Cours modifié avec succès")
                return True
            else:
                print("⚠️ Aucune modification effectuée")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== DELETE ====================
    
    def supprimer(self, code: str):
        """Supprimer un cours"""
        try:
            result = self.collection.delete_one({"code": code})
            
            if result.deleted_count > 0:
                print("✅ Cours supprimé avec succès")
                return True
            else:
                print("❌ Cours non trouvé")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== STATISTIQUES ====================
    
    def obtenir_statistiques(self):
        """Obtenir des statistiques sur les cours"""
        try:
            total = self.collection.count_documents({})
            
            # Cours par niveau
            pipeline = [
                {
                    "$group": {
                        "_id": "$niveau",
                        "count": {"$sum": 1},
                        "total_credits": {"$sum": "$credits"}
                    }
                },
                {"$sort": {"count": -1}}
            ]
            stats = list(self.collection.aggregate(pipeline))
            
            print(f"\n{'='*70}")
            print("📚 STATISTIQUES COURS")
            print(f"{'='*70}")
            print(f"📖 Total cours: {total}")
            
            if stats:
                print(f"\n🎓 Cours par niveau:")
                for stat in stats:
                    print(f"   • {stat['_id']}: {stat['count']} cours ({stat['total_credits']} crédits)")
            
            print(f"{'='*70}\n")
            
        except Exception as e:
            print(f"❌ Erreur: {e}")