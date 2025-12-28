from database import db
from menu import Menu
from utils import initialiser_donnees_test

def main():
    """Point d'entrée de l'application"""
    
    print("\n" + "="*70)
    print("🚀 Démarrage de l'application...".center(70))
    print("="*70)
    
    # Connexion à la base de données
    if not db.connect():
        print("❌ Impossible de démarrer l'application sans connexion à la base de données")
        return
    
    # Proposer d'initialiser des données de test
    print("\n💡 Voulez-vous initialiser des données de test?")
    print("   (Étudiants, cours et inscriptions d'exemple)")
    choix = input("   (o/n): ").strip().lower()
    
    if choix == 'o':
        initialiser_donnees_test()
    
    try:
        # Lancer le menu
        menu = Menu()
        menu.executer()
    
    except KeyboardInterrupt:
        print("\n\n⚠️ Interruption par l'utilisateur")
    
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
    
    finally:
        # Fermer la connexion
        db.close()
        print("\n" + "="*70)
        print("Application terminée.".center(70))
        print("="*70 + "\n")

if __name__ == "__main__":
    main()