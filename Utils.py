import os 

def clear():
    # Windows
    if os.name == "nt":
        os.system("cls")
    # Linux / Mac
    else:
        os.system("clear")


def menu(menu_options):
    user_choice = None
    print(menu_options)

    try:
        user_choice = int(input("Enter your number choice: "))
        clear()
    except:
        print("Please only type a number\n")
        clear()

    return user_choice





main_menu_options = "Welcome, please choose from the following\n1. Create Account\n2. See Accounts\n3. Open Account\n4. Exit"
account_menu_options = "1. Withdraw\n2. Deposit\n3. Exit account"