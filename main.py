from atm.authentication import authenticate
from atm.balance import check_balance
from atm.deposit import deposit
from atm.withdraw import withdraw
from atm.transaction_history import get_history
from atm.pin_change import change_pin
from atm.transfer import transfer
from atm.utils import menu, get_date, get_time

def main():
    print("===== Welcome to ATM Machine =====")
    print("Date:", get_date())
    print("Time:", get_time())

    account_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if not authenticate(account_no, pin):
        print("Invalid account or PIN!")
        return

    while True:
        choice = menu()

        if choice == "1":
            print("Your Balance:", check_balance(account_no))

        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            if deposit(account_no, amount):
                print("Deposit Successful!")
            else:
                print("Invalid Amount!")

        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if withdraw(account_no, amount):
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            history = get_history(account_no)
            if history:
                print("Transaction History:")
                for h in history:
                    print(" -", h)
            else:
                print("No Transactions Yet.")

        elif choice == "5":
            old_pin = input("Enter Old PIN: ")
            new_pin = input("Enter New PIN (4 digits): ")
            result = change_pin(account_no, old_pin, new_pin)
            if result == True:
                print("PIN Changed Successfully!")
                print("Please re-login with your new PIN.")
                break   # 🔹 End session after PIN change
            else:
                print(result)

        elif choice == "6":
            receiver_acc = input("Enter Receiver Account Number: ")
            amount = int(input("Enter Amount to Transfer: "))
            result = transfer(account_no, receiver_acc, amount)
            if result == True:
                print("Transfer Successful!")
            else:
                print(result)

        elif choice == "7":
            print("Thank you for using ATM. Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    while True:
        main()
        again = input("\nDo you want to continue using ATM? (yes/no): ").lower()
        if again != "yes":
            print("Session Ended. Goodbye!")
            break
