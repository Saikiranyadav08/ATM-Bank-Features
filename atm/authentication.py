from .atm_data import users_db

def authenticate(account_no, pin):
    if account_no in users_db and users_db[account_no]["pin"] == pin:
        return True
    return False
