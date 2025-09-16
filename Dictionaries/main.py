world_database = {}

while True:
    print(" 1.Add new entry \n 2.Display all countries \n 3.Display all capitals \n 4.Get capital \n 5.Delete \n 6.Exit")
    option = input("Choose an option (1-6) ")

    if option == "1":
        country = input("What country would you like to add? ")
        capital = input("What capital would you like to add? ")
        world_database[country] = capital 
        print(f"\n Updated dictionary is: {world_database} \n ")

    elif option == "2":
        countries = world_database.keys()
        print(f"\n {countries} \n")

    elif option == "3":
        capitals = world_database.values()
        print(f"\n {capital} \n")

    elif option == "4":
        ask_country = input("Which country would you like to take the capital from?")
        capital = world_database[ask_country]
        print(f"\n The capital of {ask_country} is {capital} \n")

    elif option == "5":
        ask_country = input("Which country would you like to delete?")
        if ask_country in world_database:
            del world_database[ask_country] 
            print("Successfully deleted!")

        else:
            print("Country does not exist.")
    
    elif option == "6":
        print("Thank you for using dictionary app!")
        break

    else:
        print("Invalid option. Please select again.")