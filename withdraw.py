from utils import balance, transactions

def withdraw():
    global balance
    amount = int(input("Enter amount to withdraw: "))
    
    if amount <= balance:
        balance -= amount
        transactions.append("Withdrawn " + str(amount))
        print("Please collect your cash")
    else:
        print("Insufficient balance")