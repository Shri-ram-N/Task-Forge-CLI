import hashlib
from pathlib import Path
from validation import (get_username,get_password,login_user_password)
from colors import RED,GREEN,YELLOW,RESET

Path("users_auth").mkdir(exist_ok=True)
Path("users").mkdir(exist_ok=True)

file_path = Path("users_auth/users.txt")
file_path.touch(exist_ok=True)

def generate_user_id():

    with open(file_path,"r") as users_file:
        user_data  = users_file.readlines()
    
    if len(user_data)==0:
        return 101
    else:
        data_list = user_data[-1].strip().split("|")
        return int(data_list[0]) + 1

def save_user(user_id,username,hashed):
    user_credential = f"{user_id}|{username}|{hashed}\n"
    with open(file_path,"a") as save_users:
        save_users.write(user_credential)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def username_exists(username):

    with open(file_path,"r") as users_file:
        user_data  = users_file.readlines()
            
    for user in user_data:
        user_list = user.strip().split("|")
        if username == user_list[1]:
            return True
        
    return False

def register():
    while True:
        username = get_username()
        if username.lower() == "back":
                return "back", None
        if username_exists(username):
            print()
            print(f"{RED}Username already exists ! ❌{RESET}")
        else:
            break
    user_id = generate_user_id()
    password = get_password()
    hashed = hash_password(password)
    save_user(user_id,username,hashed)
    print()
    print(f"{GREEN}Registration Successful ✅{RESET}")
    print()

    print(f"Your User ID is: {YELLOW}{user_id}{RESET}")

    return username,user_id
    
def login():
    while True:
        entered_username = get_username()
        if entered_username.lower() == "back":
            return "back", None
        user_id_found = False

        with open(file_path, "r") as users_login_data:
            login_data = users_login_data.readlines()

        for data in login_data:
            user_id, username, hashed_password = data.strip().split("|")
            if entered_username == username:
                user_id_found = True
                break

        if not user_id_found:
            print()
            print(f"{RED}Username not found ❌{RESET}")
            continue

        attempts = 0
        while attempts < 3:
            login_password = login_user_password()
            login_password_hash = hash_password(login_password)

            if login_password_hash == hashed_password:
                return username, user_id
            attempts += 1
            print()
            print(f"{RED}Wrong password! Attempts left: {3 - attempts}{RESET}")
        return None,"Wrong"