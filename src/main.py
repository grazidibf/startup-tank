"""
main.py
Startup Rush — a startup competition simulator inspired by Shark Tank.

Manages the main game loop:
- Loads saved startups
- Displays main menu
- Controls registration, tournament flow, and reports
"""

import persistence
import registration
import tournament
import report
import menu


def main() -> None:
    """
    Main program loop.
    Loads saved startups and handles user navigation through the game.
    """
    startups = persistence.load_startups()

    while True:
        menu.print_main_menu()
        choice = input("[ Select an option ]: ").strip()

        if choice == "1":
            startups = register_startups_flow(startups)

        elif choice == "2":
            handle_tournament_flow(startups)

        elif choice == "3":
            startups = persistence.load_startups()  # Reloads startups from file to ensure latest data
            menu.manage_entries_only(startups)

        elif choice == "4":
            print("\n[⛵ Leaving the waters...]\n")
            break

        else:
            print("\n🧭 Off course?\nChoose between options [1] to [4].\n")


# ──────────────────────────────────────────────────────────────────────────────
# REGISTRATION & TOURNAMENT MANAGEMENT
# ──────────────────────────────────────────────────────────────────────────────


def register_startups_flow(startups: list[dict]) -> list[dict]:
    """Handles the flow of startup registration."""
    new_startups = registration.handle_startup_registration(existing=startups)
    if new_startups is not None:
        startups = new_startups

    if len(startups) == 8:
        print("\n☑️  All 8 startups have been registered.")
        print("\n🦈 Ready to face the sharks?")
        print("[1] Start the tournament")
        print("[2] Return to menu")

        next_step = input("[Select an option]: ").strip()

        if next_step == "1":
            champion = tournament.run_tournament(startups)
            if champion:
                report.generate_report(startups, champion)
            exit()
        else:
            print("\n↩️  Returning to the main menu...")

    return startups


def handle_tournament_flow(startups: list[dict]) -> None:
    """Checks startup count and starts the tournament if valid."""
    count = len(startups)

    if count in [4, 6, 8]:
        print(f"\n🐠 You currently have {count} startup(s) in the tank.")
        print("\n🌊 You're about to enter the tournament waters.")
        print("\nDo you want to proceed?")
        print("[1] Yes, start the tournament")
        print("[2] No, return to the main menu")

        confirm = input("[Select an option]: ").strip()

        if confirm == "1":
            champion = tournament.run_tournament(startups)
            if champion:
                report.generate_report(startups, champion)
            else:
                print("⛵ You abandoned ship — and the title sank with it.\n")
        else:
            print("\n↩️  Returning to the main menu...\n")

    else:
        handle_invalid_startup_count(startups)
        startups = register_startups_flow(startups)


def handle_invalid_startup_count(startups: list[dict]) -> None:
    """Displays feedback when the startup count is invalid for tournament start."""
    count = len(startups)

    if count == 0:
        print("\n🐟 No fish in the tank... (Register startups to dive in.)\n")
    elif count < 4:
        print(f"\n🐟 Only {count} startup(s) registered.\n(You need at least 4 to begin.)\n")
    elif count > 8:
        print(f"\n🚨 Too many fish in the tank! {count}.\n(Maximum allowed is 8.)\n")
    elif count % 2 != 0:
        print(f"\n🐟 You have {count} startup(s).\n(The number must be EVEN.)\n")

    print("[↩️  Returning to add more startups...]")


# ──────────────────────────────────────────────────────────────────────────────
# PROGRAM ENTRY POINT
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()

