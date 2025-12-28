from datetime import datetime
from models import Etudiant, Cours, Inscription
from crud_etudiants import EtudiantCRUD
from crud_cours import CoursCRUD
from crud_inscriptions import InscriptionCRUD

class Menu:
    def __init__(self):
        self.etudiant_crud = EtudiantCRUD()
        self.cours_crud = CoursCRUD()
        self.inscription_crud = InscriptionCRUD()
    
    def afficher_menu_principal(self):
        """Menu principal"""
        print("\n" + "="*70)
        print("🎓 SYSTÈME DE GESTION ACADÉMIQUE".center(70))
        print("="*70)
        print("1. 👥 Gestion des Étudiants")
        print("2. 📚 Gestion des Cours")
        print("3. 📋 Gestion des Inscriptions")
        print("4. 📊 Statistiques")
        print("5. 🚪 Quitter")
        print("="*70)
    
    # ==================== MENU ÉTUDIANTS ====================
    
    def menu_etudiants(self):
        """Menu gestion étudiants"""
        while True:
            print("\n" + "="*70)
            print("👥 GESTION DES ÉTUDIANTS".center(70))
            print("="*70)
            print("1. ➕ Ajouter un étudiant")
            print("2. 📋 Afficher tous les étudiants")
            print("3. 🔍 Rechercher un étudiant")
            print("4. ✏️  Modifier un étudiant")
            print("5. 🗑️  Supprimer un étudiant")
            print("6. 🏆 Classement par moyenne")
            print("7. 📊 Statistiques")
            print("8. 🔙 Retour")
            print("="*70)
            
            choix = input("\n👉 Votre choix: ").strip()
            
            if choix == "1":
                self.ajouter_etudiant()
            elif choix == "2":
                self.afficher_etudiants()
            elif choix == "3":
                self.rechercher_etudiant()
            elif choix == "4":
                self.modifier_etudiant()
            elif choix == "5":
                self.supprimer_etudiant()
            elif choix == "6":
                self.classement_etudiants()
            elif choix == "7":
                self.etudiant_crud.obtenir_statistiques()
            elif choix == "8":
                break
            else:
                print("❌ Choix invalide")
            
            input("\n⏎ Appuyez sur Entrée pour continuer...")
    
    def ajouter_etudiant(self):
        """Ajouter un étudiant"""
        print("\n📝 AJOUTER UN ÉTUDIANT")
        print("-" * 70)
        
        nom = input("Nom: ").strip()
        prenom = input("Prénom: ").strip()
        email = input("Email: ").strip()
        niveau = input("Niveau (L1/L2/L3/M1/M2): ").strip()
        specialite = input("Spécialité: ").strip()
        
        try:
            jour = int(input("Date de naissance - Jour: "))
            mois = int(input("Date de naissance - Mois: "))
            annee = int(input("Date de naissance - Année: "))
            date_naissance = datetime(annee, mois, jour)
        except ValueError:
            print("❌ Date invalide")
            return
        
        # Adresse
        if input("Ajouter une adresse? (o/n): ").lower() == 'o':
            rue = input("  Rue: ").strip()
            ville = input("  Ville: ").strip()
            code_postal = input("  Code postal: ").strip()
            adresse = {"rue": rue, "ville": ville, "code_postal": code_postal}
        else:
            adresse = {}
        
        # Compétences
        competences = []
        if input("Ajouter des compétences? (o/n): ").lower() == 'o':
            comp_input = input("Compétences (séparées par des virgules): ")
            competences = [c.strip() for c in comp_input.split(",") if c.strip()]
        
        try:
            moyenne = float(input("Moyenne (0-20): "))
        except ValueError:
            moyenne = 0.0
        
        etudiant = Etudiant(
            nom=nom,
            prenom=prenom,
            email=email,
            niveau=niveau,
            specialite=specialite,
            date_naissance=date_naissance,
            adresse=adresse,
            competences=competences,
            moyenne=moyenne
        )
        
        self.etudiant_crud.ajouter(etudiant)
    
    def afficher_etudiants(self):
        """Afficher tous les étudiants"""
        etudiants = self.etudiant_crud.lire_tous()
        
        if not etudiants:
            print("📭 Aucun étudiant trouvé")
            return
        
        print(f"\n📋 LISTE DES ÉTUDIANTS ({len(etudiants)} étudiant(s))")
        for etudiant in etudiants:
            etudiant.afficher()
    
    def rechercher_etudiant(self):
        """Rechercher un étudiant"""
        print("\n🔍 RECHERCHER UN ÉTUDIANT")
        print("-" * 70)
        print("1. Par email")
        print("2. Par nom/prénom")
        print("3. Par niveau/spécialité")
        print("4. Par moyenne")
        
        choix = input("\nVotre choix: ").strip()
        
        if choix == "1":
            email = input("Email: ").strip()
            etudiant = self.etudiant_crud.lire_par_email(email)
            if etudiant:
                etudiant.afficher()
        
        elif choix == "2":
            texte = input("Nom ou prénom: ").strip()
            etudiants = self.etudiant_crud.rechercher_par_nom(texte)
            print(f"\n✅ {len(etudiants)} étudiant(s) trouvé(s)")
            for e in etudiants:
                e.afficher()
        
        elif choix == "3":
            niveau = input("Niveau: ").strip()
            specialite = input("Spécialité (laisser vide pour tous): ").strip() or None
            etudiants = self.etudiant_crud.rechercher_par_niveau(niveau, specialite)
            print(f"\n✅ {len(etudiants)} étudiant(s) trouvé(s)")
            for e in etudiants:
                print(f"📌 {e.prenom} {e.nom} - {e.email} - {e.moyenne}/20")
        
        elif choix == "4":
            try:
                min_moy = float(input("Moyenne minimum: "))
                etudiants = self.etudiant_crud.rechercher_par_moyenne(min_moy)
                print(f"\n✅ {len(etudiants)} étudiant(s) trouvé(s)")
                for e in etudiants:
                    print(f"📌 {e.prenom} {e.nom} - {e.moyenne}/20")
            except ValueError:
                print("❌ Moyenne invalide")
    
    def modifier_etudiant(self):
        """Modifier un étudiant"""
        email = input("\n📧 Email de l'étudiant: ").strip()
        etudiant = self.etudiant_crud.lire_par_email(email)
        
        if not etudiant:
            return
        
        print("\n✏️  QUE VOULEZ-VOUS MODIFIER?")
        print("1. Moyenne")
        print("2. Ajouter une compétence")
        print("3. Retirer une compétence")
        print("4. Niveau/Spécialité")
        
        choix = input("\nVotre choix: ").strip()
        
        if choix == "1":
            try:
                nouvelle_moyenne = float(input("Nouvelle moyenne: "))
                self.etudiant_crud.modifier_moyenne(email, nouvelle_moyenne)
            except ValueError:
                print("❌ Moyenne invalide")
        
        elif choix == "2":
            competence = input("Compétence à ajouter: ").strip()
            self.etudiant_crud.ajouter_competence(email, competence)
        
        elif choix == "3":
            print(f"Compétences actuelles: {', '.join(etudiant.competences)}")
            competence = input("Compétence à retirer: ").strip()
            self.etudiant_crud.retirer_competence(email, competence)
        
        elif choix == "4":
            niveau = input("Nouveau niveau: ").strip()
            specialite = input("Nouvelle spécialité: ").strip()
            self.etudiant_crud.modifier(email, {"niveau": niveau, "specialite": specialite})
    
    def supprimer_etudiant(self):
        """Supprimer un étudiant"""
        email = input("\n📧 Email de l'étudiant à supprimer: ").strip()
        
        etudiant = self.etudiant_crud.lire_par_email(email)
        if not etudiant:
            return
        
        confirmation = input(f"⚠️  Confirmer la suppression de {etudiant.prenom} {etudiant.nom}? (oui/non): ")
        if confirmation.lower() == "oui":
            self.etudiant_crud.supprimer(email)
    
    def classement_etudiants(self):
        """Classement par moyenne"""
        try:
            limite = int(input("Nombre d'étudiants à afficher (0 pour tous): "))
            limite = limite if limite > 0 else None
        except ValueError:
            limite = None
        
        etudiants = self.etudiant_crud.classement_par_moyenne(limite)
        
        print(f"\n🏆 CLASSEMENT PAR MOYENNE")
        print("="*70)
        
        for i, e in enumerate(etudiants, 1):
            emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "📊"
            print(f"{emoji} #{i} {e.prenom} {e.nom} - {e.moyenne}/20")
    
    # ==================== MENU COURS ====================
    
    def menu_cours(self):
        """Menu gestion cours"""
        while True:
            print("\n" + "="*70)
            print("📚 GESTION DES COURS".center(70))
            print("="*70)
            print("1. ➕ Ajouter un cours")
            print("2. 📋 Afficher tous les cours")
            print("3. 🔍 Rechercher un cours")
            print("4. ✏️  Modifier un cours")
            print("5. 🗑️  Supprimer un cours")
            print("6. 📊 Statistiques")
            print("7. 🔙 Retour")
            print("="*70)
            
            choix = input("\n👉 Votre choix: ").strip()
            
            if choix == "1":
                self.ajouter_cours()
            elif choix == "2":
                self.afficher_cours()
            elif choix == "3":
                self.rechercher_cours()
            elif choix == "4":
                self.modifier_cours()
            elif choix == "5":
                self.supprimer_cours()
            elif choix == "6":
                self.cours_crud.obtenir_statistiques()
            elif choix == "7":
                break
            else:
                print("❌ Choix invalide")
            
            input("\n⏎ Appuyez sur Entrée pour continuer...")
    
    def ajouter_cours(self):
        """Ajouter un cours"""
        print("\n📝 AJOUTER UN COURS")
        print("-" * 70)
        
        code = input("Code du cours (ex: INF301): ").strip()
        nom = input("Nom du cours: ").strip()
        
        try:
            credits = int(input("Nombre de crédits: "))
        except ValueError:
            credits = 3
        
        niveau = input("Niveau (L1/L2/L3/M1/M2): ").strip()
        enseignant = input("Enseignant: ").strip()
        
        # Horaire
        horaire = {}
        if input("Ajouter un horaire? (o/n): ").lower() == 'o':
            jour = input("  Jour: ").strip()
            heure = input("  Heure: ").strip()
            horaire = {"jour": jour, "heure": heure}
        
        cours = Cours(
            code=code,
            nom=nom,
            credits=credits,
            niveau=niveau,
            enseignant=enseignant,
            horaire=horaire
        )
        
        self.cours_crud.ajouter(cours)
    
    def afficher_cours(self):
        """Afficher tous les cours"""
        cours_list = self.cours_crud.lire_tous()
        
        if not cours_list:
            print("📭 Aucun cours trouvé")
            return
        
        print(f"\n📚 CATALOGUE DES COURS ({len(cours_list)} cours)")
        for cours in cours_list:
            cours.afficher()
    
    def rechercher_cours(self):
        """Rechercher un cours"""
        print("\n🔍 RECHERCHER UN COURS")
        print("-" * 70)
        print("1. Par code")
        print("2. Par niveau")
        print("3. Par enseignant")
        
        choix = input("\nVotre choix: ").strip()
        
        if choix == "1":
            code = input("Code: ").strip()
            cours = self.cours_crud.lire_par_code(code)
            if cours:
                cours.afficher()
        
        elif choix == "2":
            niveau = input("Niveau: ").strip()
            cours_list = self.cours_crud.rechercher_par_niveau(niveau)
            print(f"\n✅ {len(cours_list)} cours trouvé(s)")
            for c in cours_list:
                c.afficher()
        
        elif choix == "3":
            enseignant = input("Enseignant: ").strip()
            cours_list = self.cours_crud.rechercher_par_enseignant(enseignant)
            print(f"\n✅ {len(cours_list)} cours trouvé(s)")
            for c in cours_list:
                c.afficher()
    
    def modifier_cours(self):
        """Modifier un cours"""
        code = input("\n📚 Code du cours: ").strip()
        cours = self.cours_crud.lire_par_code(code)
        
        if not cours:
            return
        
        print("\n✏️  QUE VOULEZ-VOUS MODIFIER?")
        print("1. Nom")
        print("2. Enseignant")
        print("3. Crédits")
        
        choix = input("\nVotre choix: ").strip()
        
        if choix == "1":
            nouveau_nom = input("Nouveau nom: ").strip()
            self.cours_crud.modifier(code, {"nom": nouveau_nom})
        
        elif choix == "2":
            nouvel_enseignant = input("Nouvel enseignant: ").strip()
            self.cours_crud.modifier(code, {"enseignant": nouvel_enseignant})
        
        elif choix == "3":
            try:
                nouveaux_credits = int(input("Nouveaux crédits: "))
                self.cours_crud.modifier(code, {"credits": nouveaux_credits})
            except ValueError:
                print("❌ Valeur invalide")
    
    def supprimer_cours(self):
        """Supprimer un cours"""
        code = input("\n📚 Code du cours à supprimer: ").strip()
        
        cours = self.cours_crud.lire_par_code(code)
        if not cours:
            return
        
        confirmation = input(f"⚠️  Confirmer la suppression de '{cours.nom}'? (oui/non): ")
        if confirmation.lower() == "oui":
            self.cours_crud.supprimer(code)
    
    # ==================== MENU INSCRIPTIONS ====================
    
    def menu_inscriptions(self):
        """Menu gestion inscriptions"""
        while True:
            print("\n" + "="*70)
            print("📋 GESTION DES INSCRIPTIONS".center(70))
            print("="*70)
            print("1. ➕ Inscrire un étudiant à un cours")
            print("2. 📝 Attribuer une note")
            print("3. 📊 Relevé de notes d'un étudiant")
            print("4. 👥 Liste des inscrits à un cours")
            print("5. 📈 Statistiques d'un cours")
            print("6. 🗑️  Désinscrire un étudiant")
            print("7. 📊 Statistiques générales")
            print("8. 🔙 Retour")
            print("="*70)
            
            choix = input("\n👉 Votre choix: ").strip()
            
            if choix == "1":
                self.inscrire_etudiant()
            elif choix == "2":
                self.attribuer_note()
            elif choix == "3":
                self.releve_notes()
            elif choix == "4":
                self.liste_inscrits()
            elif choix == "5":
                self.stats_cours()
            elif choix == "6":
                self.desinscrire()
            elif choix == "7":
                self.inscription_crud.obtenir_statistiques()
            elif choix == "8":
                break
            else:
                print("❌ Choix invalide")
            
            input("\n⏎ Appuyez sur Entrée pour continuer...")
    
    def inscrire_etudiant(self):
        """Inscrire un étudiant"""
        print("\n➕ INSCRIRE UN ÉTUDIANT")
        print("-" * 70)
        
        email = input("Email de l'étudiant: ").strip()
        code = input("Code du cours: ").strip()
        
        # Vérifier que l'étudiant et le cours existent
        etudiant = self.etudiant_crud.lire_par_email(email)
        cours = self.cours_crud.lire_par_code(code)
        
        if not etudiant or not cours:
            print("❌ Étudiant ou cours introuvable")
            return
        
        inscription = Inscription(
            etudiant_email=email,
            cours_code=code
        )
        
        self.inscription_crud.inscrire(inscription)
    
    def attribuer_note(self):
        """Attribuer une note"""
        print("\n📝 ATTRIBUER UNE NOTE")
        print("-" * 70)
        
        email = input("Email de l'étudiant: ").strip()
        code = input("Code du cours: ").strip()
        
        try:
            note = float(input("Note (/20): "))
            if 0 <= note <= 20:
                self.inscription_crud.attribuer_note(email, code, note)
            else:
                print("❌ Note doit être entre 0 et 20")
        except ValueError:
            print("❌ Note invalide")
    
    def releve_notes(self):
        """Relevé de notes d'un étudiant"""
        email = input("\n📧 Email de l'étudiant: ").strip()
        
        etudiant = self.etudiant_crud.lire_par_email(email)
        if not etudiant:
            return
        
        releve = self.inscription_crud.releve_notes_etudiant(email)
        
        print(f"\n📊 RELEVÉ DE NOTES - {etudiant.prenom} {etudiant.nom}")
        print("="*70)
        
        if not releve:
            print("📭 Aucune inscription")
            return
        
        total_credits = 0
        total_notes = 0
        
        for inscription in releve:
            print(f"\n📚 {inscription['cours_code']} - {inscription['cours_nom']}")
            print(f"   👨‍🏫 {inscription['enseignant']}")
            print(f"   ⭐ {inscription['credits']} crédits")
            
            if inscription['note'] is not None:
                print(f"   📝 Note: {inscription['note']}/20")
                total_credits += inscription['credits']
                total_notes += inscription['note'] * inscription['credits']
            else:
                print(f"   📝 Note: Non attribuée")
        
        if total_credits > 0:
            moyenne_ponderee = total_notes / total_credits
            print(f"\n{'='*70}")
            print(f"📈 MOYENNE PONDÉRÉE: {moyenne_ponderee:.2f}/20")
            print(f"⭐ TOTAL CRÉDITS: {total_credits}")
    
    def liste_inscrits(self):
        """Liste des inscrits à un cours"""
        code = input("\n📚 Code du cours: ").strip()
        
        cours = self.cours_crud.lire_par_code(code)
        if not cours:
            return
        
        liste = self.inscription_crud.liste_etudiants_cours(code)
        
        print(f"\n👥 LISTE DES INSCRITS - {cours.nom}")
        print("="*70)
        
        if not liste:
            print("📭 Aucun inscrit")
            return
        
        for i, etud in enumerate(liste, 1):
            print(f"\n{i}. {etud['prenom']} {etud['nom']}")
            print(f"   📧 {etud['email']}")
            print(f"   🎓 {etud['niveau']}")
            if etud['note'] is not None:
                print(f"   📝 Note: {etud['note']}/20")
    
    def stats_cours(self):
        """Statistiques d'un cours"""
        code = input("\n📚 Code du cours: ").strip()
        
        cours = self.cours_crud.lire_par_code(code)
        if not cours:
            return
        
        stats = self.inscription_crud.statistiques_cours(code)
        
        print(f"\n📊 STATISTIQUES - {cours.nom}")
        print("="*70)
        
        if stats:
            print(f"👥 Nombre de notes: {stats['nombre_notes']}")
            print(f"📈 Moyenne: {stats['moyenne']:.2f}/20")
            print(f"📉 Note min: {stats['note_min']}/20")
            print(f"📈 Note max: {stats['note_max']}/20")
        else:
            print("📭 Aucune note attribuée")
    
    def desinscrire(self):
        """Désinscrire un étudiant"""
        email = input("\n📧 Email de l'étudiant: ").strip()
        code = input("📚 Code du cours: ").strip()
        
        confirmation = input("⚠️  Confirmer la désinscription? (oui/non): ")
        if confirmation.lower() == "oui":
            self.inscription_crud.desinscrire(email, code)
    
    # ==================== MENU STATISTIQUES ====================
    
    def menu_statistiques(self):
        """Menu statistiques globales"""
        print("\n" + "="*70)
        print("📊 STATISTIQUES GLOBALES".center(70))
        print("="*70)
        
        self.etudiant_crud.obtenir_statistiques()
        self.cours_crud.obtenir_statistiques()
        self.inscription_crud.obtenir_statistiques()
        
        input("\n⏎ Appuyez sur Entrée pour continuer...")
    
    # ==================== EXÉCUTION ====================
    
    def executer(self):
        """Boucle principale"""
        while True:
            self.afficher_menu_principal()
            choix = input("\n👉 Votre choix: ").strip()
            
            if choix == "1":
                self.menu_etudiants()
            elif choix == "2":
                self.menu_cours()
            elif choix == "3":
                self.menu_inscriptions()
            elif choix == "4":
                self.menu_statistiques()
            elif choix == "5":
                print("\n👋 Au revoir!")
                break
            else:
                print("❌ Choix invalide")
            
            if choix not in ["1", "2", "3", "4"]:
                input("\n⏎ Appuyez sur Entrée pour continuer...")