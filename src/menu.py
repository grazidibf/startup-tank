import persistence


def manage_existing_startups(startups: list[dict]) -> None:
    """
    Allows the management of registered startups:
    - Delete a single startup
    - Delete all startups
    - Return to the main menu
    """
    while True:
        if startups: 
            print(f"\n🐠 You currently have {len(startups)} startup(s) in the tank.")
        print("\n🔧 Manage Entries:")
        print("[1] Delete one startup")
        print("[2] Delete all startups")
        print("[3] Return to the main menu")

        choice = input("[Select an option]: ").strip()

        if choice == "1":
            delete_one_startup(startups)

        elif choice == "2":
            confirm_delete_all(startups)

        elif choice == "3":
            print("\n↩️  Returning to the main menu...\n")
            break

        else:
            print("❌ Invalid option. Try again.")


def confirm_delete_all(startups: list[dict]) -> None:
    """Confirms and deletes all startups."""
    if not startups:
        print("\n🐟 No startups found — the tank is already empty.")
        return

    while True:
        print(f"\n🚨 This will remove all {len(startups)} startups from the competition.")
        confirm = input("Are you sure? Type [y] to confirm or [n] to cancel: ").strip().lower()

        if confirm == "y":
            startups.clear()
            try:
                persistence.clear_startups_file()
                print("\n🐟 The tank has been cleaned. No startup in sight.")
            except Exception as e:
                print(f"🌊 The tide couldn't sweep the records: {e}")
            break
        elif confirm == "n":
            print("\n↩️  Deletion cancelled. Returning to Manage Entries.")
            break
        else:
            print("❌ Invalid input. Please type 'y' or 'n'.")


def delete_one_startup(startups: list[dict]) -> None:
    """Deletes a specific startup fromte list and the file"""
    while True:
        if not startups:
            print("\n🐟 Nothing to delete — the tank is already empty.")
            break

        print("\n📋 Registered Startups:")
        for idx, s in enumerate(startups, start=1):
            print(f"[{idx}] {s['name']}")
        print("[0] Return to Manage Entries")

        user_input = input("Select the startup to delete: ").strip()

        if not user_input.isdigit():
            print("❌ Please enter a valid number.")
            continue

        to_delete = int(user_input)

        if to_delete == 0:
            print("\n↩️  Deletion cancelled. Returning to Manage Entries.")
            break

        if 1 <= to_delete <= len(startups):
            selected = startups[to_delete -1] 
            confirm = input(f"Are you sure you want to delete '{selected['name']}'? (y/n): ").strip().lower()
            
            if confirm == "y":
                removed = startups.pop(to_delete -1)
                try:
                    persistence.overwrite_all_startups(startups, removed_name=removed["name"])
                    print(f"☠️ '{removed['name']}'  walked the plank — records successfully updated.")
                except Exception as e:
                    print("🌊 The tide couldn't sweep the records: {e}")
            else:
                print("↩️  Deletion cancelled.")
        else:
            print("❌ Invalid Selection. Try again.")
            continue

        again = input("Delete another? (y/n): ").strip().lower()
        if again != "y":
            break


def manage_entries_only(startups: list[dict]) -> None:
    """Provides quick access to the management menu."""
    manage_existing_startups(startups)


def print_main_menu() -> None:
    """Displays the main menu."""
    print("┌───────────────────────────────────┐")
    print("│           [ MAIN MENU ]           │")
    print("├───────────────────────────────────┤")
    options = [
        "[1] >> Register a Startup",
        "[2] >> Begin Startup Tank",
        "[3] >> Manage Entries",
        "[4] >> Exit"
    ]

    for opt in options:
        print("│ {:<34}│".format(opt))
    print("└───────────────────────────────────┘")
