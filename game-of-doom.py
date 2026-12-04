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
            break
        else:
            print(" yo!, you made a mistake, please recheck and select the a valid option")
mainpart()


        
      
   
