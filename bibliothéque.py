import json
bib=[]
def load_bib():
    global bib
    try:
        with open("bib.json","r")as file:
            bib=json.load(file)
    except FileNotFoundError:
        bib=[]
def show_menu():
    print("\n---------menu----------")
    print("1 ajouter un livre")
    print("2 afficher les livres de bibliothéque")
    print("3 chercher un livre")
    print("4 supprimer un livre")
    print("5 Emprunter un livre ")
    print("6 Retourner un livre ")
    print("7 quitter ")

def save_bib():
    with open("bib.json","w")as file:
        json.dump(bib,file,indent=4)
def add_book():
    titre =input("donner le titre de livre").strip()
    auteur=input("donner le nom de l'auteur").strip()
    livre={
        "Titre":titre,
        "Auteur":auteur,
        "ETAT":"disponible"
        }
    bib.append(livre)
    save_bib()
def show_book():
    if not bib:
        print("bibliothéque vide")
        return
    print("les livres sont:")
    for i, livre in enumerate(bib,start=1):
        print(f"\nlivre {i}")
        print(f"Titre: {livre['Titre']}")
        print(f"Auteur: {livre['Auteur']}")
        print(f"etat : {livre['ETAT']}")
    
    
def find_book():
    nom_recherche = input("donner le nom de livre : ").strip()

    trouve = False

    for livre in bib:
        if livre["Titre"].strip().lower() == nom_recherche.lower():
            print("Livre trouvé !")
            print(f"Titre : {livre['Titre']}")
            print(f"Auteur : {livre['Auteur']}")
            print(f"Etat : {livre['ETAT']}")

            trouve = True
            break

    if not trouve:
        print("Livre introuvable")

def delete_book():
    try:
        num_livre = int(input("Donner le numéro du livre à supprimer : ")) - 1

        if 0 <= num_livre < len(bib):
            removed = bib.pop(num_livre)
            save_bib()
            print(f"Livre supprimé : {removed['Titre']}")
        else:
            print("Numéro invalide.")

    except ValueError:
        print("Veuillez entrer un nombre.")


 
        
def borrow_book():
    nom_livre=input("donner le nom de livre que tu aime")
    trouve=False
    for livre in bib:
        if livre["Titre"].lower()==nom_livre.lower() :
            if livre["ETAT"] == "Emprunté":
                print("ce livre est déja Emprunter")
                return
            else:
                livre["ETAT"]= "Emprunté"
                save_bib()
                print("congratulation tu a l'Emprunter ")
                trouve=True
                return
    if not trouve:
        print("désolé on ne posséde pas ce livre")
    
def return_book():
    nom_livre=input("donner le nom de livre que tu aime")
    trouve=False
    for livre in bib:
        
        if livre["Titre"]==nom_livre :
            if livre["ETAT"] == "disponible":
                print("Ce livre est déjà disponible")
                return
            else:
                livre["ETAT"]= "disponible"
                save_bib()
                print("merci pour votre fidelité ")
                trouve=True
                return
    if not trouve:
        print("ce n'est pas notre livre")
    
load_bib()
while True:
    show_menu()
    try:
        
        choice=int(input("choisir une option"))
        if choice==1:
            add_book()
        elif choice==2:
            show_book()
        elif choice==3:
            find_book()
        elif choice==4:
            delete_book()
        elif choice==5:
            borrow_book()
        elif choice==6:
            return_book()
        elif choice==7:
            break
        else:
            print("choix invalide")
    
    except ValueError:
        print("veuillez entrer une valeur")
    
    
    
    