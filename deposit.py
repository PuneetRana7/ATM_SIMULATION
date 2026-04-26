from utils import balance, transactions

def deposit():
    global balance
    amount = int(input("Enter amount to deposit: "))
    
    balance += amount
    transactions.append("Deposited " + str(amount))
    
    print("Amount deposited")