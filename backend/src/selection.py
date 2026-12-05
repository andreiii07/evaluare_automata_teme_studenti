from pathlib import Path

problems_directory = Path(__file__).resolve().parents[1] / "probleme"

def afis(options):
    for index, option in enumerate(options):
        print(f"{index}) {option.name}")

def select_category():
    print("Introduceti dificultatea problemei dorite:")
    categorii = []
    for categorie in problems_directory.iterdir():
        if categorie.is_dir():
            categorii.append(categorie)
    afis(categorii)
    while True:
        categorie_dorita = int(input())
        #TODO ar trb verificat daca mi se da o litera
        if 0 < categorie_dorita < len(categorii):
            categorie = categorii[categorie_dorita]
            return categorie
        else: 
            print("Categorie inexistenta. Incearca una din variantele disponibile!!")
    
def select_problem(categorie):
    category_path = categorie
    problems = []
    for probleme in category_path.iterdir():
        if probleme.is_dir():
            problems.append(probleme)
    afis(problems)
    while True:
        problema_dorita = int(input())
        #TODO ar trb verificat daca mi se da o litera
        if 0 < problema_dorita < len(problems):
            probleme = problems[problema_dorita]
            return probleme
        else: 
            print("Problema invalida. Incearca una din probleme date!!!!!")
#probleema_dorita = select_problem()
#return problema_dorita
    