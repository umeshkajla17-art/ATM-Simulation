import utils
def debit():
    money=input("Enter the amount :")
    if money.isdigit():
        money=int(money)
        if money<=utils.balance:
            utils.balance-=money
            utils.debit.append(money)
            print(f"Money deducted successfully and deducted amount is {money}₹")
        else:
            print("Insufficient balance")
    else:
        print("Enter amount in digit")
