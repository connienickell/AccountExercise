from Utils import clear, account_menu_options, menu

class SavingsAccount:
    
    account_number = None
    account_value = None

    def __init__(self, num, val):
        self.account_number = num 
        self.account_value = val
        return
    
    def print(self):
        print("Account: " + str(self.account_number))
        print("Balance: " + str(self.account_value))

    def account_menu(self):
        user_choice = None
        while user_choice != 3:
            self.print()
            user_choice = menu(account_menu_options)

            if user_choice == 1:
                self.withdraw()
            elif user_choice == 2:
                self.deposit()

    def withdraw(self):
        try: 
            user_choice = int(input("Amount to withdraw: "))
            self.account_value -= user_choice
        except:
            print("You can only type a number")

    def deposit(self):
        try: 
            user_choice = int(input("Amount to deposit: "))
            self.account_value += user_choice
        except:
            print("You can only type a number")
