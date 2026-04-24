import utils
def credit():
    money=input("Enter the amount :")
    if money.isdigit():
        money=int(money)
        utils.balance+=money
        utils.deposit.append(money)
        print("Money added succesfully.")
    else:
        print("Enter amount in digit")