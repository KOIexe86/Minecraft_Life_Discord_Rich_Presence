#Import
import pyautogui
import time
from pypresence import Presence

#Debug
Debug = False

#Valeur
client_id = "1409159339737878683"
Hearts_distance = 24
Health = 0
Last_Healt = 0
Blue_Full = 19
Blue_Half = 15
Blue_Empty = 40
Hearts_positions = [(697+Hearts_distance*i, 967) for i in range(10)]

#Setup
def Setup():
    global Blue_Full
    global Blue_Half
    global Blue_Empty

    Ask = input(f"Voulez vous changer les couleur ? Valeur de base: \nFull: 19 \nHalf: 15 \nEmpty: 40 \n(entrer 'y' pour changer ou 'n' pour ne pas changer)\n")
    if Ask == "y":
        Blue_Full = int(input("Quelle est la valeur de bleu dans un coeur entier (Valeur de base: 19): "))
        Blue_Half = int(input("Quelle est la valeur de bleu dans un demi coeur (Valeur de base: 15): "))
        Blue_Empty = int(input("Quelle est la valeur de bleu dans un coeur vide (Valeur de base: 40): "))
        print(f"Voici les nouvelle valeur:\n Entier:{Blue_Full},\n Demi: {Blue_Half},\n Vide: {Blue_Empty}")

        return True
    
    elif Ask == "n":
        print("Les valeur ne seront pas changer")
        return True

    else:
        print("Merci de mettre 'y' ou 'n'")
        return False


#Fontion

def Get_Health():
    global Health

    Last_Healt = Health #Stock la vie d'avant
    Health = 0  #Reset la la vie pour recompter
    screenshot = pyautogui.screenshot() #Prend un sreen de l'écran

    for i in range(10):     #Passe sur les 10 coeur et prend la couleur
        color = screenshot.getpixel(Hearts_positions[i])
        color_blue = color[2]
        if color_blue == Blue_Full:    #Coeur plein
            Health += 2

        elif color_blue == Blue_Half:  #Demi coeur
            Health += 1

        elif color_blue == Blue_Empty:  #Coeur vide
            Health += 0

        else:                   #Autre couleur
            print(f"{color_blue}: Ne fait pas partie des couleur reconnue")
        
        if Debug:
            print(f"Couleur trouver à {Hearts_positions[i]}: {color}")
            print(f"Voici la valeur de bleu trouver à {Hearts_positions[i]}: {color_blue}")

    if Debug:
        print(f"Voici la dernière vie: {Last_Healt}")
        print(f"Voici la vie trouver: {Health}")



#Main Loop
if Setup():
    #Connexion avec discord
    RPC = Presence(client_id)
    RPC.connect()

    try:
        while True:
            time.sleep(1.5)
            Get_Health()
            
            if Last_Healt != Health:
                RPC.update(
                    details=f"Joue a Minecraft",
                    state=f"{Health} Pv",)
            else:
                if Debug:
                    print("Même vie que le dernier scan")

    except KeyboardInterrupt:
        print("Stop demander par utilisateur")
    finally:
        print("Fin du programme")
else:
    Setup()
