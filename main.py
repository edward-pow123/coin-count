import pandas as pd
import sys          
total_money = bags_counted = 0

def main_menu(total_bags, total_money):
    choice = ""
    
    while choice != 4:
        
        main_menu_inputs = ["1", "2", "3", "4"]
        input_okay = False
        
        while input_okay == False:
            choice = input("""
What would you like to do:
    1. add bags of coins
    2. view totals
    3. view volunteers data
    4. exit    
            """)

            if choice in main_menu_inputs:
                input_okay = True
            else:
                print("Invalid input try again")
                print("")

        if choice == "4":
            df1["total_bags"] = total_bags
            df1["total_money"] = total_money
            df1.to_csv("totals.csv", index=False)
            input("press enter to exit")
            sys.exit()
        elif choice == "3":
            volunteer_data(total_bags, total_money)
        elif choice == "2":
            view_totals(total_bags, total_money)
        else:
            add_bags(total_bags, total_money)


def view_totals(total_bags, total_money):
    print(f"Total money earned = {total_money}")
    print(f"Total bags counted = {total_bags}")
    main_menu(total_bags, total_money)


def add_bags(total_bags, total_money):
    weights_bags = {
        "2": 120,
        "1": 175,
        "50p": 160,
        "20p": 250,
        "10p": 325,
        "5p": 235,
        "2p": 356,
        "1p": 356
    }
    values = {
        "2" : 20,
        "1": 20,
        "50p": 10,
        "20p": 10,
        "10p": 5,
        "5p": 5,
        "2p": 1,
        "1p": 1
    }

    coin_weight = {
        "2" : 12,
        "1": 8.75,
        "50p": 8,
        "20p": 5,
        "10p": 6.5,
        "5p": 2.35,
        "2p": 7.12,
        "1p": 3.56
    }
    correct = False
    df = pd.read_csv("volunteer data.csv")
    while not correct:
        user = input("What is your name? | Enter ! to exit: ")
        if user == "!":
            main_menu(total_bags, total_money)
        if user not in df["name"].values:
            new_row = ({'name': user,
                        'bags_counted': 1,
                        'bags_correct': 0,
                        'percentage_correct': 0})
            df=df.astype("object")            
            df.loc[len(df)] = new_row
        else:
            df.loc[df["name"] == user, "bags_counted"] += 1

            
        total_bags += 1

        type_complete = False

        while type_complete == False:
            coin_type = input("Enter coin type: ")
            if coin_type in coin_weight.keys():
                type_complete = True

        bag_weight = int(input("Enter Weight of bag: "))

        if bag_weight == weights_bags[coin_type]:
            df.loc[df["name"] == user, "bags_correct"] += 1
            df.to_csv("volunteer data.csv", index=False)
            total_money += values[coin_type]

            df2 = pd.read_csv("coin count.csv")
            new_row = ({"bag type": coin_type,
                        "value": values[coin_type],
                        "volunteer": user})
                    
            df2.loc[len(df2)] = new_row
            df2.to_csv("coin count.csv", index=False)
            
            print("Entered correct weight and values returning to main menu")
            
            correct = True

        elif bag_weight < weights_bags[coin_type]:
            missingW = weights_bags[coin_type] - bag_weight
            missingC = missingW // coin_weight[coin_type]
            
            print(f"Missing {missingC} coins try again")

        else:
            missingW = bag_weight - weights_bags[coin_type]
            missingC = missingW // coin_weight[coin_type]
            print(f"{missingC} extra coins added, remove and try again")
    
    main_menu(total_bags, total_money)

def volunteer_data(total_bags, total_money):
    df = pd.read_csv("volunteer data.csv")
    names = df["name"]
    total_volunteers = names
    Volunteer_count = len(total_volunteers)

    if Volunteer_count >= 1:
        df['bags_counted'] = df['bags_counted'].astype(int)
        df['bags_correct'] = df['bags_correct'].astype(int)
        for i in range(Volunteer_count):
            volunteer = total_volunteers[i]
            correct = df.loc[df["name"] == volunteer, "bags_correct"]
            counted = df.loc[df["name"] == volunteer, "bags_counted"]

            percentage_correct = correct / counted
            percentage_correct = percentage_correct * 100
            df.loc[df["name"] == volunteer, "percentage_correct"] = percentage_correct
                #df.loc[df["name"] == user, "bags_correct"] += 1
        df.to_csv("volunteer data.csv", index=False)

        print("")
        print(df)
        print("")
        input("Press enter to return to main menu: ")
    else:
        print("No volunteers have entered bags")  
    main_menu(total_bags, total_money)


df1 = pd.read_csv("totals.csv")
total_bags=int(df1["total_bags"][0])
total_money=int(df1["total_money"][0])
main_menu(total_bags, total_money)