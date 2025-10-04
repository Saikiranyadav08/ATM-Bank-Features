from .atm_data import users_db

def get_history(account_no):
    return users_db[account_no]["history"]
