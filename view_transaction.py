from utils import *
def transaction():
    print("Last debits-")
    for i in debit:
        print(f"{i}₹")
    print("Last credits-")
    for i in deposit:
        print(f"{i}₹")