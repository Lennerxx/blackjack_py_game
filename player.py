from typing import Union
from bank import assets

class Player:

    def __init__(self):
        self.decisions:list[str] = ["Hit", "Stand", "Double Down", "Surrender"]

    def set_bet(self, money:int)->Union[int, bool]:
        self.chips = [x for x in assets["chips"].items()]
        available_options:list[int] = [1, 2, 3, 4, 5, 6]
        try:
            select_chips:int = int(input("Select and option:\n1. $1\n2. $5\n3. $25\n4. $50\n5. $100\n6. $500\n"))
            if select_chips in available_options:
                chip_type:int = 0
                if select_chips == 1:
                    chip_type = 1
                elif select_chips == 2:
                    chip_type = 5
                elif select_chips == 3:
                    chip_type = 25
                elif select_chips == 4:
                    chip_type = 50
                elif select_chips == 5:
                    chip_type = 100
                elif select_chips == 6:
                    chip_type = 500

                try:
                    amountChips:int = int(input(f"How many chips of ${chip_type}? \n"))
                    if amountChips * chip_type <= money:
                        moneyToBet:int = amountChips * chip_type
                        return moneyToBet
                    else:
                        print("\nInsufficient funds for the amount selected. Try again\n")
                        return False
                except ValueError as e:
                    print("\nInvalid amount of chips. Try again\n")
                    return False

            else:
                print("\nOption not available. Try again.\n")
                return False
  
        except ValueError as e:
            print("\nInvalid data type selected. Try again\n")
            return False


    def take_decision(self)->Union[int, bool]:
        print("Choose and option: \n")
        for i, v in enumerate(self.decisions):
            print(f"{i+1}. {v}")

        try:
            option:int = int(input())
            if option in (1, 2, 3, 4):
                return option
            else:
                print("\nInvalid option selected. Try again\n")
                return False
        except ValueError as v:
            print("\nInvalid data type entered. Try again\n")
            return False
            
   
        

    