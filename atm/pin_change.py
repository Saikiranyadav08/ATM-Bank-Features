from .atm_data import users_db

def change_pin(account_no, old_pin, new_pin):
    if users_db[account_no]["pin"] == old_pin:
        if len(new_pin) == 4 and new_pin.isdigit():
            users_db[account_no]["pin"] = new_pin
            return True
        return "PIN must be 4 digits"
    return "Incorrect Old PIN"
