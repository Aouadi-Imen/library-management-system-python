import json
bib=[]
def load_bib():
    global bib
    try:
        with open("bib.json","r") as file:
            bib=json.load(file)
        except FileNotFoundError:
            bib=[]
            
def save_bib():
    with open("bib.json","w")as file:
        json.dump(bib, file, indent=4)
        
def add_book():
    titre = input("Enter Titre: ")
    auteur=input("Auteur:")
    

    bib.append({# si on ecrit tasks.append(...) seulement la liste se change uniquement dans le RAM
        "task": task,
        "Titre":titre,
        "Etat": 
    })

    save_tasks() #on ecrit ca pour enregistrer la modification dans le file

    print(f"Task '{task}' added!")
def show_book():
    if not bib:
        print("il n'ya pas encore des livres")
    print("les livres de bibliothéque:")
    
    for i, livre in enumerate(bib, start=1):
        print(f"\nlivre {i}")
        print(f"Titre: {student['titre']}")
        print(f"Auteur: {student['auteur']}")
        print(f"etat : {student['etat']}")
    
    