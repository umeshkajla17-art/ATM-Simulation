from credit_money import credit
from show_balance import show
from debit_money import debit
from view_transaction import transaction
def banking():
    print("Welcome to the STATE BANK OF INDIA !")
    while True:
        print("\n1.Credit Money")
        print("2.Show Balance")
        print("3.Debit Money")
        print("4.View Last Transactions")
        print("5.Exit")
        choice = input("Please select a option: ")
        if choice.isdigit():
            choice=int(choice)
            if choice==1:   credit()
            elif choice==2: show()
            elif choice==3: debit()
            elif choice==4: transaction()
            elif choice==5: 
                print("Thanks for visiting STATE BANK OF INDIA.")
                break
            else:
                print("Invalid option , Please enter a valid option")
        else:
               print("Invalid option , Please enter a valid option")
banking()