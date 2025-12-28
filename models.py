from datetime import datetime
from typing import List, Dict, Optional

class Etudiant:
    """
    Modèle d'étudiant avec documents riches
    """
    
    def __init__(self, 
                 nom: str, 
                 prenom: str,
                 email: str,
                 niveau: str,
                 specialite: str,
                 date_naissance: datetime,
                 adresse: Dict = None,
                 competences: List[str] = None,
                 moyenne: float = 0.0,
                 actif: bool = True):
        
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.niveau = niveau
        self.specialite = specialite
        self.date_naissance = date_naissance
        self.adresse = adresse or {}
        self.competences = competences or []
        self.moyenne = moyenne
        self.actif = actif
        self.date_creation = datetime.now()
        self.date_modification = datetime.now()
    
    def to_dict(self) -> Dict:
        """Convertir en dictionnaire pour MongoDB"""
        return {
            "nom": self.nom,
            "prenom": self.prenom,
            "email": self.email,
            "niveau": self.niveau,
            "specialite": self.specialite,
            "date_naissance": self.date_naissance,
            "adresse": self.adresse,
            "competences": self.competences,
            "moyenne": self.moyenne,
            "actif": self.actif,
            "date_creation": self.date_creation,
            "date_modification": self.date_modification
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Etudiant':
        """Créer un objet Etudiant depuis un dictionnaire"""
        etudiant = Etudiant(
            nom=data.get('nom'),
            prenom=data.get('prenom'),
            email=data.get('email'),
            niveau=data.get('niveau'),
            specialite=data.get('specialite'),
            date_naissance=data.get('date_naissance'),
            adresse=data.get('adresse', {}),
            competences=data.get('competences', []),
            moyenne=data.get('moyenne', 0.0),
            actif=data.get('actif', True)
        )
        etudiant.date_creation = data.get('date_creation', datetime.now())
        etudiant.date_modification = data.get('date_modification', datetime.now())
        return etudiant
    
    def afficher(self):
        """Afficher les informations de l'étudiant"""
        print(f"\n{'='*60}")
        print(f"👤 {self.prenom} {self.nom}")
        print(f"{'='*60}")
        print(f"📧 Email: {self.email}")
        print(f"🎓 Niveau: {self.niveau} - {self.specialite}")
        print(f"📊 Moyenne: {self.moyenne}/20")
        print(f"🎂 Date de naissance: {self.date_naissance.strftime('%d/%m/%Y')}")
        
        if self.adresse:
            print(f"\n🏠 Adresse:")
            print(f"   {self.adresse.get('rue', 'N/A')}")
            print(f"   {self.adresse.get('code_postal', '')} {self.adresse.get('ville', '')}")
        
        if self.competences:
            print(f"\n💻 Compétences: {', '.join(self.competences)}")
        
        print(f"\n📅 Créé le: {self.date_creation.strftime('%d/%m/%Y %H:%M')}")
        print(f"✏️ Modifié le: {self.date_modification.strftime('%d/%m/%Y %H:%M')}")
        print(f"{'='*60}\n")


class Cours:
    """
    Modèle de cours
    """
    
    def __init__(self,
                 code: str,
                 nom: str,
                 credits: int,
                 niveau: str,
                 enseignant: str,
                 horaire: Dict = None):
        
        self.code = code
        self.nom = nom
        self.credits = credits
        self.niveau = niveau
        self.enseignant = enseignant
        self.horaire = horaire or {}
        self.date_creation = datetime.now()
    
    def to_dict(self) -> Dict:
        """Convertir en dictionnaire pour MongoDB"""
        return {
            "code": self.code,
            "nom": self.nom,
            "credits": self.credits,
            "niveau": self.niveau,
            "enseignant": self.enseignant,
            "horaire": self.horaire,
            "date_creation": self.date_creation
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Cours':
        """Créer un objet Cours depuis un dictionnaire"""
        cours = Cours(
            code=data.get('code'),
            nom=data.get('nom'),
            credits=data.get('credits'),
            niveau=data.get('niveau'),
            enseignant=data.get('enseignant'),
            horaire=data.get('horaire', {})
        )
        cours.date_creation = data.get('date_creation', datetime.now())
        return cours
    
    def afficher(self):
        """Afficher les informations du cours"""
        print(f"\n{'='*60}")
        print(f"📚 {self.code} - {self.nom}")
        print(f"{'='*60}")
        print(f"👨‍🏫 Enseignant: {self.enseignant}")
        print(f"🎓 Niveau: {self.niveau}")
        print(f"⭐ Crédits: {self.credits}")
        
        if self.horaire:
            print(f"📅 Horaire: {self.horaire.get('jour', 'N/A')} à {self.horaire.get('heure', 'N/A')}")
        
        print(f"{'='*60}\n")


class Inscription:
    """
    Modèle d'inscription (relation étudiant-cours)
    """
    
    def __init__(self,
                 etudiant_email: str,
                 cours_code: str,
                 date_inscription: datetime = None,
                 note: float = None):
        
        self.etudiant_email = etudiant_email
        self.cours_code = cours_code
        self.date_inscription = date_inscription or datetime.now()
        self.note = note
    
    def to_dict(self) -> Dict:
        """Convertir en dictionnaire pour MongoDB"""
        return {
            "etudiant_email": self.etudiant_email,
            "cours_code": self.cours_code,
            "date_inscription": self.date_inscription,
            "note": self.note
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Inscription':
        """Créer un objet Inscription depuis un dictionnaire"""
        return Inscription(
            etudiant_email=data.get('etudiant_email'),
            cours_code=data.get('cours_code'),
            date_inscription=data.get('date_inscription', datetime.now()),
            note=data.get('note')
        )