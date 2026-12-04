CHARACTERS = { #all this data is not 100% accurata, and also this is just raw powers, for eg, statistically hulk is stronger than thor but with thor's special powers like lighting and his mojolnir, he can defeat hulk, so this is just raw data and not the actual power levels of the characters 
    "Thor":{"strength": 95, "speed": 80, "durabulity":95, "intelligence": 75, "skill":90},
    "loki":{"strength": 70, "speed": 70, "durabality":70, "intelligence": 97, "skill":85},
    "Sentry":{"strength": 98, "speed": 95, "durabality":99, "intelligence": 45, "skill":50},  
    "Captain America":{"strength": 65, "speed": 75, "durabality":55, "intelligence": 75, "skill":80},
    "Spider Man":{"strength": 75, "speed": 80, "durabality":70, "intelligence": 92, "skill":80},
    "Captain Marvel":{"strength": 90, "speed": 90, "durabality":90, "intelligence": 70, "skill":80},
    "Hulk":{"strength": 95, "speed": 65, "durabality":95, "intelligence": 70, "skill":80},
    "Doctor Strange":{"strength": 40, "speed": 60, "durabality":60, "intelligence": 95, "skill":100},
    "Scarlet Witch":{"strength": 80, "speed": 70, "durabality":65, "intelligence": 75, "skill":95},
    "Black Panther":{"strength": 60, "speed": 75, "durabality":65, "intelligence": 85, "skill":80},
    "Shang Chi":{"strength": 60, "speed": 80, "durabality":60, "intelligence": 70, "skill":95},
    "Ant Man":{"strength": 45, "speed": 55, "durabality":50, "intelligence": 80, "skill":75},
    "Hawkeye":{"strength": 35, "speed": 50, "durabality":40, "intelligence": 70, "skill":88},
    "Wolverine":{"strength": 60, "speed": 70, "durabality":85, "intelligence": 65, "skill":90},
    "Deadpool":{"strength": 65, "speed": 70, "durabality":90, "intelligence": 60, "skill":85},
}


def mainpart():
    while True:
        print("\n1) Doomsday Survival") # \n leaves a line before the text
        print("2) Character Battles")
        print("3) Quit the game")
        choice = input("Select the gamemode:")
        if choice == "1":
            print("You have selected doomsday survival mode")
        elif choice == "2":
            print("You have selected character battle mode")
        elif choice == "3":
            print("Quitting the game.....")
            exit()
            break
        else:
            print(" yo!, you made a mistake, please recheck and select the a valid option")
mainpart()


        
      
   
