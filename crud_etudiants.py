from datetime import datetime
from bson.objectid import ObjectId
from pymongo import ASCENDING, DESCENDING
from models import Etudiant
from database import db

class EtudiantCRUD:
    def __init__(self):
        self.collection = db.get_collection('etudiants')
        self._create_indexes()
    
    def _create_indexes(self):
        """Créer les index pour optimiser les recherches"""
        try:
            # Index unique sur email
            self.collection.create_index([("email", ASCENDING)], unique=True)
            # Index composé niveau + spécialité
            self.collection.create_index([("niveau", ASCENDING), ("specialite", ASCENDING)])
            # Index texte pour recherche
            self.collection.create_index([("nom", "text"), ("prenom", "text")])
        except Exception:
            pass  # Les index existent déjà
    
    # ==================== CREATE ====================
    
    def ajouter(self, etudiant: Etudiant):
        """Ajouter un étudiant"""
        try:
            result = self.collection.insert_one(etudiant.to_dict())
            print(f"✅ Étudiant '{etudiant.prenom} {etudiant.nom}' ajouté avec l'ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            print(f"❌ Erreur lors de l'ajout: {e}")
            return None
    
    def ajouter_plusieurs(self, etudiants: list):
        """Ajouter plusieurs étudiants"""
        try:
            docs = [e.to_dict() for e in etudiants]
            result = self.collection.insert_many(docs)
            print(f"✅ {len(result.inserted_ids)} étudiants ajoutés")
            return result.inserted_ids
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    # ==================== READ ====================
    
    def lire_tous(self):
        """Lire tous les étudiants"""
        try:
            etudiants = list(self.collection.find())
            return [Etudiant.from_dict(e) for e in etudiants]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def lire_par_email(self, email: str):
        """Lire un étudiant par email"""
        try:
            result = self.collection.find_one({"email": email})
            if result:
                return Etudiant.from_dict(result)
            else:
                print(f"❌ Étudiant avec email '{email}' non trouvé")
                return None
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return None
    
    def rechercher_par_niveau(self, niveau: str, specialite: str = None):
        """Rechercher par niveau et spécialité"""
        try:
            filtre = {"niveau": niveau}
            if specialite:
                filtre["specialite"] = specialite
            
            etudiants = list(self.collection.find(filtre))
            return [Etudiant.from_dict(e) for e in etudiants]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def rechercher_par_nom(self, texte: str):
        """Recherche textuelle sur nom et prénom"""
        try:
            etudiants = list(self.collection.find({"$text": {"$search": texte}}))
            return [Etudiant.from_dict(e) for e in etudiants]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def rechercher_par_moyenne(self, min_moyenne: float, max_moyenne: float = 20.0):
        """Rechercher par intervalle de moyenne"""
        try:
            filtre = {"moyenne": {"$gte": min_moyenne, "$lte": max_moyenne}}
            etudiants = list(self.collection.find(filtre))
            return [Etudiant.from_dict(e) for e in etudiants]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    def classement_par_moyenne(self, limite: int = None):
        """Classement des étudiants par moyenne"""
        try:
            cursor = self.collection.find().sort("moyenne", DESCENDING)
            if limite:
                cursor = cursor.limit(limite)
            
            etudiants = list(cursor)
            return [Etudiant.from_dict(e) for e in etudiants]
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return []
    
    # ==================== UPDATE ====================
    
    def modifier(self, email: str, modifications: dict):
        """Modifier un étudiant"""
        try:
            modifications["date_modification"] = datetime.now()
            result = self.collection.update_one(
                {"email": email},
                {"$set": modifications}
            )
            
            if result.modified_count > 0:
                print("✅ Étudiant modifié avec succès")
                return True
            else:
                print("⚠️ Aucune modification effectuée")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def ajouter_competence(self, email: str, competence: str):
        """Ajouter une compétence"""
        try:
            result = self.collection.update_one(
                {"email": email},
                {
                    "$addToSet": {"competences": competence},
                    "$set": {"date_modification": datetime.now()}
                }
            )
            
            if result.modified_count > 0:
                print(f"✅ Compétence '{competence}' ajoutée")
                return True
            return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def retirer_competence(self, email: str, competence: str):
        """Retirer une compétence"""
        try:
            result = self.collection.update_one(
                {"email": email},
                {
                    "$pull": {"competences": competence},
                    "$set": {"date_modification": datetime.now()}
                }
            )
            
            if result.modified_count > 0:
                print(f"✅ Compétence '{competence}' retirée")
                return True
            return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def modifier_moyenne(self, email: str, nouvelle_moyenne: float):
        """Modifier la moyenne"""
        try:
            result = self.collection.update_one(
                {"email": email},
                {
                    "$set": {
                        "moyenne": nouvelle_moyenne,
                        "date_modification": datetime.now()
                    }
                }
            )
            
            if result.modified_count > 0:
                print(f"✅ Moyenne mise à jour: {nouvelle_moyenne}/20")
                return True
            return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== DELETE ====================
    
    def supprimer(self, email: str):
        """Supprimer un étudiant"""
        try:
            result = self.collection.delete_one({"email": email})
            
            if result.deleted_count > 0:
                print("✅ Étudiant supprimé avec succès")
                return True
            else:
                print("❌ Étudiant non trouvé")
                return False
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    # ==================== STATISTIQUES ====================
    
    def obtenir_statistiques(self):
        """Obtenir des statistiques sur les étudiants"""
        try:
            total = self.collection.count_documents({})
            
            # Statistiques de moyenne
            pipeline_moyenne = [
                {
                    "$group": {
                        "_id": None,
                        "moyenne_generale": {"$avg": "$moyenne"},
                        "moyenne_min": {"$min": "$moyenne"},
                        "moyenne_max": {"$max": "$moyenne"}
                    }
                }
            ]
            stats_moyenne = list(self.collection.aggregate(pipeline_moyenne))
            
            # Étudiants par niveau
            pipeline_niveau = [
                {
                    "$group": {
                        "_id": "$niveau",
                        "count": {"$sum": 1}
                    }
                },
                {"$sort": {"count": -1}}
            ]
            stats_niveau = list(self.collection.aggregate(pipeline_niveau))
            
            # Compétences populaires
            pipeline_competences = [
                {"$unwind": "$competences"},
                {
                    "$group": {
                        "_id": "$competences",
                        "count": {"$sum": 1}
                    }
                },
                {"$sort": {"count": -1}},
                {"$limit": 5}
            ]
            stats_competences = list(self.collection.aggregate(pipeline_competences))
            
            print(f"\n{'='*70}")
            print("📊 STATISTIQUES ÉTUDIANTS")
            print(f"{'='*70}")
            print(f"👥 Total étudiants: {total}")
            
            if stats_moyenne:
                print(f"\n📈 Moyennes:")
                print(f"   • Générale: {stats_moyenne[0].get('moyenne_generale', 0):.2f}/20")
                print(f"   • Min: {stats_moyenne[0].get('moyenne_min', 0):.2f}/20")
                print(f"   • Max: {stats_moyenne[0].get('moyenne_max', 0):.2f}/20")
            
            if stats_niveau:
                print(f"\n🎓 Étudiants par niveau:")
                for stat in stats_niveau:
                    print(f"   • {stat['_id']}: {stat['count']}")
            
            if stats_competences:
                print(f"\n💻 Top 5 compétences:")
                for stat in stats_competences:
                    print(f"   • {stat['_id']}: {stat['count']} étudiant(s)")
            
            print(f"{'='*70}\n")
            
        except Exception as e:
            print(f"❌ Erreur: {e}")