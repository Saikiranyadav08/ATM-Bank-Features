from .atm_data import users_db

def check_balance(account_no):
    return users_db[account_no]["balance"]
