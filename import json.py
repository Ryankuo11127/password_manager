import json
import os

VAULT_FILE = "vault.json"

def load_vault():
    if os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "r") as f:
            return json.load(f)
    return {}

def save_vault(vault):
    with open(VAULT_FILE, "w") as f:
        json.dump(vault, f, indent=4)

def add_password(vault):
    service = input("Service name: ").lower()
    username = input("Username or email: ")
    password = input("Password: ")
    vault[service] = {"username": username, "password": password}
    save_vault(vault)
    print(f"✅ Saved password for '{service}'.")

def get_password(vault):
    service = input("Service to retrieve: ").lower()
    if service in vault:
        print(f"🔐 Username: {vault[service]['username']}")
        print(f"🔑 Password: {vault[service]['password']}")
    else:
        print("❌ No such service found.")

def show_services(vault):
    if vault:
        print("📁 Stored services:")
        for service in vault:
            print(f"• {service}")
    else:
        print("⚠️ No passwords stored yet.")

def main():
    print("🔐 Simple Password Manager (No Dependencies)")
    vault = load_vault()

    while True:
        print("\nMenu:")
        print("1. Add password")
        print("2. Get password")
        print("3. List services")
        print("4. Exit")

        choice = input("Choose an option (1–4): ").strip()

        if choice == "1":
            add_password(vault)
        elif choice == "2":
            get_password(vault)
        elif choice == "3":
            show_services(vault)
        elif choice == "4":
            print("👋 Exiting.")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
