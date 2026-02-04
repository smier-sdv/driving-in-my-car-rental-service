# systeme de location de voitures
# 2 bibliotheques externes
# 50 lignes max/fichier
import pandas as pd
import time as tm

cars = {
    "Ferrari" : ["BG-DU-77", 151],
    "Mercedes" : ["TG-FD-P",50],
    "Jaguar" : ["TIE-UN-TIGR", 190]
}
# transforme le dictionnaire en un "tableau excel" décommente la ligne 17 et commente la 48 pour voir ce que ça fait
cars_df = pd.DataFrame(cars)
cars_df.index = ["Plaque d'immatriculation", "prix"]
option_input = 0
car_choice = ""
#print(cars_df) 

# afficher la voiture choisie
def choice (x) :
    print("ça te fera", cars_df.loc["prix", x], "€ et n'oublie pas, avec alcool la fête est plus folle ! ")

# afficher la liste des voitures + la choisir
def option(x) :
    if option_input == 1 :
        print("Voici la liste de mes plus belles bagnoles : \n", cars_df, "\n Laquelle te ferait plaisir ?\n")
        car_choice = str(input())
        if car_choice in cars_df.columns :
            return choice(car_choice)
        else :
            print("Mets tes lunettes bonhomme !\n")
            tm.sleep(1)
            return option(option_input)
    else:
        print("\n\nTu veux choisir sans connaitre la liste ? Reviens là ! \n \n \n")
        return all()

# Fonction de départ
def all():
    global option_input 
    option_input = int(input("Bienvenue chez Emilautomobiles ! Comment puis-je t'aider ?\n 1 : Voir la liste des gamos \n 2 : Louer un gamos"))
    if option_input == 1 or option_input == 2:
        tm.sleep(1)
        return option(option_input)
    
    else:
        print("\nTu le fais exprès ? ")
        tm.sleep(1)
        print("\nTu te crois drôle ?")
        tm.sleep(1)
        print("\nBon, on la refait\n\n")
        return all() 
all()