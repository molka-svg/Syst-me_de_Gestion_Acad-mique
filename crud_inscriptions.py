from datetime import datetime
from bson.objectid import ObjectId
from pymongo import ASCENDING, DESCENDING
from models import Inscription
from database import db

class InscriptionCRUD:
    def __init__(self):
        self.collection = db.get_collection('inscriptions')
        self._create_indexes()
    
    def _create_indexes(self):
        """Créer les index"""
        try:
            self.collection.create_index([("etudiant_email", ASCENDING)])
            self.collection.create_index([("cours_code", ASCENDING)])
            # Index composé pour éviter les doublons
            self.collection.create_index(
                [("etudiant_email", ASCENDING), ("cours_code", ASCENDING)], 
                unique=True
            )
        except Exception:
            pass
    
    # ==================== CREATE ====================
    
    def inscrire(self, inscription: Inscription):
        """Inscrire un étudiant à un cours"""
        try:
            result = self.collection.insert_one(inscription.to_dict())
            print(f"✅ Inscription créée avec l'ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            if "duplicate key" in str(e).lower():
                print(f"❌ Cet étudiant est déjà inscrit à ce cours")
            else:
                print(f"❌ Erreur lors de l'inscription: {e}")
            return None
    
    def inscrire_plusieurs(self, inscriptions: list):
        """Inscrire plusieurs étudiants"""
        try:
            docs = [i.to_dict() for i in inscriptions]
            result = self.collection.insert_many(docs, ordered=False)
            print(f"✅ {len(result.inserted_ids)} inscriptions créées")
            return result.inserted_ids
        except Exception as e:
            print(f"⚠️ Certaines inscriptions ont échoué: {e}")
            return []
    
    # ==================== READ ====================
    
    def lire_toutes(self):
        """Lire toutes les inscriptions"""
        try:
            inscriptions = list(self.collection.find())
            return [Inscription.from_dict(i) for i in inscriptions]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def lire_par_etudiant(self, email: str):
        """Lire les inscriptions d'un étudiant"""
        try:
            inscriptions = list(self.collection.find({"etudiant_email": email}))
            return [Inscription.from_dict(i) for i in inscriptions]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def lire_par_cours(self, code: str):
        """Lire les inscriptions d'un cours"""
        try:
            inscriptions = list(self.collection.find({"cours_code": code}))
            return [Inscription.from_dict(i) for i in inscriptions]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    # ==================== UPDATE ====================
    
    def attribuer_note(self, email: str, code: str, note: float):
        """Attribuer une note"""
        try:
            result = self.collection.update_one(
                {"etudiant_email": email, "cours_code": code},
                {"$set": {"note": note}}
            )
            
            if result.modified_count > 0:
                print(f"✅ Note {note}/20 attribuée")
                return True
            else:
                print("❌ Inscription non trouvée")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== DELETE ====================
    
    def desinscrire(self, email: str, code: str):
        """Désinscrire un étudiant d'un cours"""
        try:
            result = self.collection.delete_one({
                "etudiant_email": email,
                "cours_code": code
            })
            
            if result.deleted_count > 0:
                print("✅ Désinscription réussie")
                return True
            else:
                print("❌ Inscription non trouvée")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== AGRÉGATIONS ====================
    
    def releve_notes_etudiant(self, email: str):
        """Relevé de notes d'un étudiant avec détails cours"""
        try:
            pipeline = [
                {"$match": {"etudiant_email": email}},
                {
                    "$lookup": {
                        "from": "cours",
                        "localField": "cours_code",
                        "foreignField": "code",
                        "as": "cours_details"
                    }
                },
                {"$unwind": "$cours_details"},
                {
                    "$project": {
                        "cours_code": 1,
                        "cours_nom": "$cours_details.nom",
                        "enseignant": "$cours_details.enseignant",
                        "credits": "$cours_details.credits",
                        "note": 1,
                        "_id": 0
                    }
                }
            ]
            
            return list(self.collection.aggregate(pipeline))
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def liste_etudiants_cours(self, code: str):
        """Liste des étudiants inscrits à un cours avec détails"""
        try:
            pipeline = [
                {"$match": {"cours_code": code}},
                {
                    "$lookup": {
                        "from": "etudiants",
                        "localField": "etudiant_email",
                        "foreignField": "email",
                        "as": "etudiant_details"
                    }
                },
                {"$unwind": "$etudiant_details"},
                {
                    "$project": {
                        "nom": "$etudiant_details.nom",
                        "prenom": "$etudiant_details.prenom",
                        "email": "$etudiant_details.email",
                        "niveau": "$etudiant_details.niveau",
                        "note": 1,
                        "_id": 0
                    }
                },
                {"$sort": {"nom": 1}}
            ]
            
            return list(self.collection.aggregate(pipeline))
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def statistiques_cours(self, code: str):
        """Statistiques d'un cours"""
        try:
            pipeline = [
                {"$match": {"cours_code": code, "note": {"$ne": None}}},
                {
                    "$group": {
                        "_id": "$cours_code",
                        "nombre_notes": {"$sum": 1},
                        "moyenne": {"$avg": "$note"},
                        "note_min": {"$min": "$note"},
                        "note_max": {"$max": "$note"}
                    }
                }
            ]
            
            result = list(self.collection.aggregate(pipeline))
            return result[0] if result else None
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return None
    
    def obtenir_statistiques(self):
        """Statistiques générales"""
        try:
            total = self.collection.count_documents({})
            avec_notes = self.collection.count_documents({"note": {"$ne": None}})
            
            # Cours les plus populaires
            pipeline = [
                {
                    "$group": {
                        "_id": "$cours_code",
                        "count": {"$sum": 1}
                    }
                },
                {"$sort": {"count": -1}},
                {"$limit": 5}
            ]
            top_cours = list(self.collection.aggregate(pipeline))
            
            print(f"\n{'='*70}")
            print("📋 STATISTIQUES INSCRIPTIONS")
            print(f"{'='*70}")
            print(f"📊 Total inscriptions: {total}")
            print(f"📝 Inscriptions avec notes: {avec_notes}")
            
            if top_cours:
                print(f"\n🔝 Top 5 cours:")
                for cours in top_cours:
                    print(f"   • {cours['_id']}: {cours['count']} inscrits")
            
            print(f"{'='*70}\n")
            
        except Exception as e:
            print(f"❌ Erreur: {e}")