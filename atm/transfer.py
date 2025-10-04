from .atm_data import users_db
from .utils import get_timestamp

def transfer(sender_acc, receiver_acc, amount):
    if receiver_acc not in users_db:
        return "Receiver account not found"
    if amount <= 0:
        return "Invalid amount"
    if users_db[sender_acc]["balance"] < amount:
        return "Insufficient funds"

    users_db[sender_acc]["balance"] -= amount
    users_db[receiver_acc]["balance"] += amount

    users_db[sender_acc]["history"].append(f"Transferred {amount} to {receiver_acc} on {get_timestamp()}")
    users_db[receiver_acc]["history"].append(f"Received {amount} from {sender_acc} on {get_timestamp()}")

    return True
