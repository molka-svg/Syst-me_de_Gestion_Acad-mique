from datetime import datetime
from models import Etudiant, Cours, Inscription
from crud_etudiants import EtudiantCRUD
from crud_cours import CoursCRUD
from crud_inscriptions import InscriptionCRUD

def initialiser_donnees_test():
    """Initialiser des données de test pour démonstration"""
    
    print("\n" + "="*70)
    print("📦 INITIALISATION DES DONNÉES DE TEST")
    print("="*70)
    
    etudiant_crud = EtudiantCRUD()
    cours_crud = CoursCRUD()
    inscription_crud = InscriptionCRUD()
    
    # ==================== ÉTUDIANTS ====================
    
    print("\n👥 Création des étudiants...")
    
    etudiants_data = [
        Etudiant(
            nom="Ferchichi",
            prenom="Molka",
            email="molka.ferchichi@dsi.tn",
            niveau="L3",
            specialite="DSI2",
            date_naissance=datetime(2003, 5, 15),
            adresse={"rue": "Avenue Habib Bourguiba", "ville": "Tunis", "code_postal": "1000"},
            competences=["Python", "JavaScript", "MongoDB", "React"],
            moyenne=15.5
        ),
        Etudiant(
            nom="Ben Ali",
            prenom="Ahmed",
            email="ahmed.benali@dsi.tn",
            niveau="L3",
            specialite="DSI2",
            date_naissance=datetime(2003, 8, 20),
            adresse={"rue": "Rue Liberté", "ville": "Sfax", "code_postal": "3000"},
            competences=["Java", "Spring", "MySQL"],
            moyenne=14.2
        ),
        Etudiant(
            nom="Trabelsi",
            prenom="Salma",
            email="salma.trabelsi@dsi.tn",
            niveau="L3",
            specialite="DSI2",
            date_naissance=datetime(2002, 12, 10),
            adresse={"rue": "Blvd 7 Nov", "ville": "Sousse", "code_postal": "4000"},
            competences=["Python", "Data Science", "ML"],
            moyenne=16.8
        ),
        Etudiant(
            nom="Gharbi",
            prenom="Youssef",
            email="youssef.gharbi@dsi.tn",
            niveau="L2",
            specialite="DSI",
            date_naissance=datetime(2004, 3, 25),
            adresse={"rue": "Ave Carthage", "ville": "Tunis", "code_postal": "1000"},
            competences=["HTML", "CSS", "JavaScript"],
            moyenne=13.5
        ),
        Etudiant(
            nom="Khemiri",
            prenom="Ines",
            email="ines.khemiri@dsi.tn",
            niveau="L3",
            specialite="DSI2",
            date_naissance=datetime(2003, 6, 30),
            adresse={"rue": "Rue de la République", "ville": "Bizerte", "code_postal": "7000"},
            competences=["PHP", "Laravel", "Vue.js"],
            moyenne=15.0
        )
    ]
    
    etudiant_crud.ajouter_plusieurs(etudiants_data)
    
    # ==================== COURS ====================
    
    print("\n📚 Création des cours...")
    
    cours_data = [
        Cours(
            code="INF301",
            nom="Bases de Données Avancées",
            credits=6,
            niveau="L3",
            enseignant="Dr. Kamel",
            horaire={"jour": "Lundi", "heure": "08:00"}
        ),
        Cours(
            code="INF302",
            nom="Développement Web",
            credits=5,
            niveau="L3",
            enseignant="Mme. Amira",
            horaire={"jour": "Mardi", "heure": "10:00"}
        ),
        Cours(
            code="INF303",
            nom="Intelligence Artificielle",
            credits=6,
            niveau="L3",
            enseignant="Dr. Mehdi",
            horaire={"jour": "Mercredi", "heure": "14:00"}
        ),
        Cours(
            code="INF304",
            nom="Systèmes Distribués",
            credits=5,
            niveau="L3",
            enseignant="Prof. Sami",
            horaire={"jour": "Jeudi", "heure": "08:00"}
        ),
        Cours(
            code="INF201",
            nom="Programmation Orientée Objet",
            credits=6,
            niveau="L2",
            enseignant="Dr. Leila",
            horaire={"jour": "Lundi", "heure": "14:00"}
        )
    ]
    
    cours_crud.ajouter_plusieurs(cours_data)
    
    # ==================== INSCRIPTIONS ====================
    
    print("\n📋 Création des inscriptions...")
    
    inscriptions_data = [
        # Molka
        Inscription("molka.ferchichi@dsi.tn", "INF301", datetime(2024, 9, 1), 17.5),
        Inscription("molka.ferchichi@dsi.tn", "INF302", datetime(2024, 9, 1), 16.0),
        Inscription("molka.ferchichi@dsi.tn", "INF303", datetime(2024, 9, 1), 15.0),
        
        # Ahmed
        Inscription("ahmed.benali@dsi.tn", "INF301", datetime(2024, 9, 1), 14.5),
        Inscription("ahmed.benali@dsi.tn", "INF302", datetime(2024, 9, 1), 13.5),
        Inscription("ahmed.benali@dsi.tn", "INF304", datetime(2024, 9, 1), 15.0),
        
        # Salma
        Inscription("salma.trabelsi@dsi.tn", "INF303", datetime(2024, 9, 1), 18.0),
        Inscription("salma.trabelsi@dsi.tn", "INF301", datetime(2024, 9, 1), 17.0),
        Inscription("salma.trabelsi@dsi.tn", "INF302", datetime(2024, 9, 1), 16.5),
        
        # Youssef (L2)
        Inscription("youssef.gharbi@dsi.tn", "INF201", datetime(2024, 9, 1), 13.0),
        
        # Ines
        Inscription("ines.khemiri@dsi.tn", "INF302", datetime(2024, 9, 1), 15.5),
        Inscription("ines.khemiri@dsi.tn", "INF304", datetime(2024, 9, 1), 14.0)
    ]
    
    inscription_crud.inscrire_plusieurs(inscriptions_data)
    
    print("\n" + "="*70)
    print("✅ DONNÉES DE TEST INITIALISÉES AVEC SUCCÈS!")
    print("="*70)
    print("\n📊 Résumé:")
    print(f"   • {len(etudiants_data)} étudiants créés")
    print(f"   • {len(cours_data)} cours créés")
    print(f"   • {len(inscriptions_data)} inscriptions créées")
    print("="*70)
    
    input("\n⏎ Appuyez sur Entrée pour continuer...")


def exporter_donnees_json():
    """Exporter toutes les données en JSON"""
    import json
    from bson import json_util
    
    etudiant_crud = EtudiantCRUD()
    cours_crud = CoursCRUD()
    inscription_crud = InscriptionCRUD()
    
    data = {
        "etudiants": [e.to_dict() for e in etudiant_crud.lire_tous()],
        "cours": [c.to_dict() for c in cours_crud.lire_tous()],
        "inscriptions": [i.to_dict() for i in inscription_crud.lire_toutes()]
    }
    
    with open('export_academique.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False, default=json_util.default)
    
    print("✅ Export terminé: export_academique.json")


def calculer_age(date_naissance: datetime) -> int:
    """Calculer l'âge à partir de la date de naissance"""
    aujourd_hui = datetime.now()
    age = aujourd_hui.year - date_naissance.year
    
    # Ajuster si l'anniversaire n'est pas encore passé cette année
    if (aujourd_hui.month, aujourd_hui.day) < (date_naissance.month, date_naissance.day):
        age -= 1
    
    return age


def formater_date(date: datetime, format_type: str = "court") -> str:
    """Formater une date selon le type"""
    if format_type == "court":
        return date.strftime("%d/%m/%Y")
    elif format_type == "long":
        return date.strftime("%d %B %Y")
    elif format_type == "complet":
        return date.strftime("%d/%m/%Y %H:%M:%S")
    else:
        return str(date)