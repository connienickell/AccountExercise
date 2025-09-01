from SavingsAccount import SavingsAccount
from Utils import clear, menu, main_menu_options

accounts = []

def main():
    clear()
    user_choice = None
    while user_choice != 4:
        user_choice = menu(main_menu_options)

        if user_choice is 1:
            create_account()
        elif user_choice is 2:
            see_accounts()
        elif user_choice is 3:
            open_account()

def create_account():
    accountNumber = len(accounts)
    accounts.append(SavingsAccount(accountNumber, 0))

def see_accounts():
    print("Open Accounts: ")
    for account in accounts:
        account.print()
        print()

def open_account():
    account_number = input("Enter account number: ")
    account = get_account(account_number)

    if account is None:
        print("This account doesn't exist")
        return
    
    account.account_menu()


def get_account(account_number):
    for account in accounts:
        if int(account_number) is int(account.account_number):
            return account
        
    return None

if __name__ == "__main__":
    main()