from .atm_data import users_db
from .utils import get_timestamp

def withdraw(account_no, amount):
    if 0 < amount <= users_db[account_no]["balance"]:
        users_db[account_no]["balance"] -= amount
        users_db[account_no]["history"].append(f"Withdrew {amount} on {get_timestamp()}")
        return True
    return False
