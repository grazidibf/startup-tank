"""
report.py
Generates and displays the final tournament report:
- Ranking of all startups
- Champion details
- Rising Startup recognition
"""

from typing import List, Dict


def generate_report(startups: List[Dict], champion: Dict) -> None:
    """
    Prints the tournament results in a formatted table,
    highlighting the champion and top startups.
    """
    print_header()
    sorted_startups = sorted(startups, key=lambda s: s["score"], reverse=True)

    for i, s in enumerate(sorted_startups, start=1):
        display_startup_row(i, s)

    print_footer()
    print_champion(champion)
    print_rising_startup(startups, champion)
    ask_next_action()


# ──────────────────────────────────────────────────────────────────────────────
# SECTIONS — Display functions
# ──────────────────────────────────────────────────────────────────────────────


def print_header() -> None:
    """Prints the report header."""
    print("\n┌──────────────────────────────────────────────────────────────────────────────────┐")
    print("│                                FINAL RESULTS                                     │")
    print("├──────────────────────────────┬───────┬───────┬──────┬──────────┬──────────┬──────┤")
    print("│       Startup Name           │ Score │ Pitch │ Bugs │ Traction │ Investor │ Fake │")
    print("├──────────────────────────────┼───────┼───────┼──────┼──────────┼──────────┼──────┤")


def display_startup_row(rank: int, s: Dict) -> None:
    """Displays a formatted row for each startup in the ranking."""
    ev = s["events"]
    name = s["name"]

    # Medal icons for the top 3
    if rank == 1:
        icon = "🥇"
    elif rank == 2:
        icon = "🥈"
    elif rank == 3:
        icon = "🥉"
    else:
        icon = "🐚"

    print(
        f"│ {icon} {rank}º {name:<19}    │"
        f"  {s['score']:>4} │"
        f"  {ev['pitch']:>3}  │"
        f"  {ev['bugs']:>3} │"
        f"    {ev['traction']:>3}   │"
        f"    {ev['investor']:>3}   │"
        f"  {ev['fake_news']:>3} │"
    )


def print_footer() -> None:
    """Prints the footer line of the table."""
    print("└──────────────────────────────┴───────┴───────┴──────┴──────────┴──────────┴──────┘")


def print_champion(champion: Dict) -> None:
    """Highlights the champion startup and its slogan."""
    print(f"\n🏆 And the Champion is... {champion['name']} 🏆")
    print(f"📣 Champion's Slogan: \"{champion['slogan']}\"")


def print_rising_startup(startups: List[Dict], champion: Dict) -> None:
    """
    Identifies the "Rising Startup":
    the one with the most approvals (excluding the champion).
    """
    candidates = [s for s in startups if s["name"] != champion["name"]]
    max_approvals = max((s["approvals"] for s in candidates), default=0)

    if max_approvals == 0:
        print("\nNo Rising Startup this time.")
        print("The sharks kept their wallets closed.")
        return

    rising_stars = [s for s in candidates if s["approvals"] == max_approvals]

    if len(rising_stars) == 1:
        r = rising_stars[0]
        print(f"\n🌟 The Rising Startup is... {r['name']} with {r['approvals']} approvals! 🏅")
        print("They didn’t win the tournament, but they earned investors’ respect!\n")
    else:
        print("\nNo single Rising Startup claimed the spotlight.")
        print("Plenty of bold pitches... but none of the sharks took the bait.")


def ask_next_action() -> None:
    """Asks the user whether to return to the main menu or exit."""
    print("\n🎬 The tournament has ended.")
    print("What would you like to do next?")
    print("[1] Return to the Main Menu")
    print("[2] Exit the Program")

    choice = input("[Select an option]: ").strip()
    if choice == "2":
        print("\n👋 Thanks for playing Startup Tank!")
        exit()
    else:
        print("\n↩️  Returning to the Main Menu...\n")