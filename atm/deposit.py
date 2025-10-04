from .atm_data import users_db
from .utils import get_timestamp

def deposit(account_no, amount):
    if amount > 0:
        users_db[account_no]["balance"] += amount
        users_db[account_no]["history"].append(f"Deposited {amount} on {get_timestamp()}")
        return True
    return False
