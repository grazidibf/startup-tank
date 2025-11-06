import re
import persistence
from datetime import date

current_year = date.today().year

# Text size limits
MAX_NAME_LEN = 20
MAX_SLOGAN_LEN = 60

def ask_startup_name(existing_names: list[str]) -> str | None:
    """
    Prompts the user for a valid startup name.
    Returns Noneif the user cancels.
    """
    pattern = re.compile(r'^[A-Za-z0-9\u00C0-\u017F \-]+$')  # letters, numbers, spaces and hyphens.

    while True:
        name = input("Startup name: ").strip()

        if name.lower() == "cancel":
            print("\n↩️  Registration cancelled. Returning to the main menu...\n")
            return None
        if not name:
            print("🐚 Even seaweed have names. Give the startup one too.")
        elif not pattern.match(name):
            print("🐟 Use letters (A–Z, with accents), digits, spaces, and hyphens.")
        elif len(name) > MAX_NAME_LEN:
            print(f"🐋 Whoa! That name's bigger than a blue whale. Keep it short.\n(Max: {MAX_NAME_LEN} characters)")
        elif name.lower() in existing_names:
            print("🐚 Shells can echo your words, but you can't repeat names. Try a different one.")
        else:
            return name

        retry = input("Try again? (y/n): ").strip().lower()
        if retry == "y":
            pass
        elif retry == "n":
            return None
        else:
            print("❌ Please type 'y' or 'n'.")


def ask_startup_slogan(existing_slogans: list[str]) -> str | None:
    """
    Prompts the user for a valid slogan
    Returns None if the user cancels.
    """
    pattern = re.compile(r'^[A-Za-z0-9\u00C0-\u017F \.,-]+$')  # Includes comma and periods

    while True:
        slogan = input("Slogan: ").strip()

        if slogan.lower() == "cancel":
            print("\n↩️  Registration cancelled. Returning to the main menu...\n")
            return None
        if not slogan:
            print("⛵ A startup without a slogan is a sail without wind.")
        elif not pattern.match(slogan):
            print("🐟 Use letters, digits, spaces, commas, periods and hyphens.")
        elif len(slogan) > MAX_SLOGAN_LEN:
            print(f"🐠 The reef is wide, but your slogan is wider. Trim it down.\nMax {MAX_SLOGAN_LEN} characters.")
        elif slogan.lower() in existing_slogans:
            print("🎣 That line’s been used. Try a different one.")
        else:
            return slogan

        retry = input("Try again? (y/n): ").strip().lower()
        if retry == "y":
            pass
        elif retry == "n":
            return None
        else:
            print("❌ Please type 'y' or 'n'.")

def ask_year_founded() -> int | None:
    """Asks for the startup's founding year and validates the range."""
    while True:
        year_input = input("Year founded: ").strip()

        if year_input.lower() == "cancel":
            print("\n↩️  Registration cancelled.\n")
            return None

        try:
            year = int(year_input)
            if 1600 <= year <= current_year:
                return year
            print("❌ Year must be between 1600 and {current_year}.")
        except ValueError:
            print("❌ Numbers only, no fishy characters allowed!")


def collect_startup_info(existing_startups: list[dict] | None = None) -> dict | None:
    """
    Collects the information for a new startup with validations.
    The user can type "cancel" at any time to exit.
    """
    existing_startups = existing_startups or []

    existing_names = [s["name"].lower() for s in existing_startups]
    existing_slogans = [s["slogan"].lower() for s in existing_startups]

    print("Type 'cancel' at any moment to return to the main menu.\n")

    name = ask_startup_name(existing_names)
    if name is None:
        return None

    slogan = ask_startup_slogan(existing_slogans)
    if slogan is None:
        return None

    year = ask_year_founded()
    if year is None:
        return None

    # Returns the dictionary representing the startup
    return {
        "name": name,
        "slogan": slogan,
        "year_founded": year,
        "score": 70,
        "approvals": 0,
        "events": {
            "pitch": 0,
            "bugs": 0,
            "traction": 0,
            "investor": 0,
            "fake_news": 0,
        },
    }


def show_registration_panel() -> None:
    """Displays the registration panel with the available options."""
    print("\n[Registration Panel]")
    print("[1] Add a new startup")
    print("[2] Return to main menu")


def handle_startup_registration(existing: list[dict] | None = None) -> list[dict]:
    """
    Manages the process of registering multiple startups.
    Allows up to 8 startups and saves each entry to the file.
    """
    startups = existing[:] if existing else []
    max_startups = 8

    while len(startups) < max_startups:
        show_registration_panel()
        option = input("Select an option: ").strip()

        if option == "2":
            print("\n↩️  Returning to the main menu...\n")
            return startups

        if option != "1":
            print("❌ Options are like islands 🏝️ — pick [1] or [2].")
            continue

        print(f"\n🚀 Startup {len(startups) + 1} of {max_startups}:")
        new_startup = collect_startup_info(existing_startups=startups)

        if new_startup is None:
            print("\n↩️  Returning to the main menu...\n")
            return startups

        startups.append(new_startup)
        persistence.save_startup(new_startup)
        print(f"\n☑️  '{new_startup['name']}' has been registered!")

        if len(startups) == max_startups:
            print("\n🐟 The tank is full. Max of 8 startups reached.")
            break

    return startups
