from datetime import datetime

def get_date():
    return datetime.now().strftime("%d-%m-%Y")

def get_time():
    return datetime.now().strftime("%I:%M %p")

def get_timestamp():
    return datetime.now().strftime("%d-%m-%Y %I:%M %p")

def menu():
    print("\n===== ATM MENU =====")
    print("1. Balance Inquiry")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction History")
    print("5. Change PIN")
    print("6. Fund Transfer")
    print("7. Exit")
    return input("Enter your choice: ")
