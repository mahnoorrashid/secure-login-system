import json
import os
import hashlib
import getpass
from datetime import datetime, timedelta

USERS_FILE = "users.json"
MAX_ATTEMPTS = 3
LOCKOUT_MINUTES = 1  # for demo; in real life this might be 10–15 mins


def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


def hash_password(password: str, salt: str) -> str:
    """
    Hashes a password with a given salt using SHA-256.
    """
    combo = (salt + password).encode("utf-8")
    return hashlib.sha256(combo).hexdigest()


def register_user(users):
    print("\n🔐 Register New User")
    username = input("Choose a username: ").strip()

    if username in users:
        print("⚠ That username is already taken. Try another.")
        return users

    # getpass hides password input in the terminal
    password = getpass.getpass("Choose a password: ")
    confirm = getpass.getpass("Confirm password: ")

    if password != confirm:
        print("❌ Passwords do not match. Registration cancelled.")
        return users

    if len(password) < 8:
        print("⚠ For security, please use at least 8 characters.")
        return users

    # Simple salt: could be more complex in real systems
    salt = os.urandom(16).hex()
    password_hash = hash_password(password, salt)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash,
        "failed_attempts": 0,
        "lockout_until": None,
        "created_at": datetime.utcnow().isoformat()
    }

    save_users(users)
    print(f"✅ User '{username}' registered successfully.")
    return users


def is_locked(user_data):
    lockout_until = user_data.get("lockout_until")
    if not lockout_until:
        return False

    # Convert string back to datetime
    lock_time = datetime.fromisoformat(lockout_until)
    if datetime.utcnow() < lock_time:
        remaining = lock_time - datetime.utcnow()
        seconds = int(remaining.total_seconds())
        print(f"⏳ Account is locked. Try again in about {seconds} seconds.")
        return True
    else:
        # Lockout period passed
        user_data["lockout_until"] = None
        user_data["failed_attempts"] = 0
        return False


def login_user(users):
    print("\n🔑 Login")
    username = input("Username: ").strip()

    if username not in users:
        print("❌ Invalid username or password.")
        return

    user_data = users[username]

    # Check if account is locked
    if is_locked(user_data):
        return

    password = getpass.getpass("Password: ")
    salt = user_data["salt"]
    attempted_hash = hash_password(password, salt)

    if attempted_hash == user_data["password_hash"]:
        print(f"✅ Welcome back, {username}!")
        user_data["failed_attempts"] = 0
        user_data["lockout_until"] = None
        save_users(users)
    else:
        print("❌ Invalid username or password.")
        user_data["failed_attempts"] = user_data.get("failed_attempts", 0) + 1

        if user_data["failed_attempts"] >= MAX_ATTEMPTS:
            lock_time = datetime.utcnow() + timedelta(minutes=LOCKOUT_MINUTES)
            user_data["lockout_until"] = lock_time.isoformat()
            print(f"🚫 Too many failed attempts. Account locked for {LOCKOUT_MINUTES} minute(s).")
        else:
            remaining = MAX_ATTEMPTS - user_data["failed_attempts"]
            print(f"⚠ {remaining} attempt(s) remaining before lockout.")

        save_users(users)


def main():
    print("=======================================")
    print("  🔐 Simple Secure Login System (CLI) ")
    print("=======================================")

    users = load_users()

    while True:
        print("\nChoose an option:")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter 1, 2, or 3: ").strip()

        if choice == "1":
            users = register_user(users)
        elif choice == "2":
            login_user(users)
        elif choice == "3":
            print("👋 Exiting. Goodbye.")
            break
        else:
            print("❌ Invalid option, please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
