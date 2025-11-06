"""
tournament.py
Controls the logic and flow of the Startup Rush tournament.
Handles battles, shark evaluations and round progression.
"""

import random
from shark import choose_shark, evaluate_by_shark
from typing import List, Dict, Optional

# Available events and their effects in the game
EVENTS = {
    "1": ("Convincing pitch", 6, "pitch"),
    "2": ("Product with bugs", -4, "bugs"),
    "3": ("Good user traction", 3, "traction"),
    "4": ("Angry investor", -6, "investor"),
    "5": ("Fake news in pitch", -8, "fake_news"),
}


def get_next_stage_name(current_stage: str) -> Optional[str]:
    """Returns the name of the next tournament stage."""
    stages = {
        "quarter-finals": "semi-finals",
        "semi-finals": "final",
    }
    return stages.get(current_stage)


def apply_events(startup: Dict, shark: Dict, icon: str) -> None:
    """
    Allows the user to apply events to a startup during the battle.
    Each event changes the score and influences the shark's decision.
    """
    print(f"\n{icon} {startup['name']} is facing the sharks...")

    applied = set()  # Events already applied in the round
    for _, (_, _, key) in EVENTS.items():
        startup["events"].setdefault(key, 0)

    # Stores events applied only in this battle
    round_events = {key: 0 for key in startup["events"]}

    while True:
        print("\nAvailable events:")
        for code, (desc, value, _) in EVENTS.items():
            if code not in applied:
                print(f"[{code}] {desc} ({'+' if value >= 0 else ''}{value} pts)")
        print("[0] Finish evaluation")

        choice = input("Select Event: ").strip()

        if choice == "0":
            evaluate_by_shark(round_events, startup, shark)
            break

        if choice in EVENTS and choice not in applied:
            desc, value, key = EVENTS[choice]
            startup["score"] += value
            startup["events"][key] += 1  # Cumulative history
            round_events[key] += 1       # Only in this round
            applied.add(choice)
            print(f"{desc} applied! Current score: {startup['score']}")
        else:
            print("❌ Invalid or already applied event. Try again.")


def run_battle(startup1: Dict, startup2: Dict, stage_name: str) -> Dict:
    """
    Executes a battle between two startups in a specific round.
    Returns the winning startup.
    """
    print(f"\n[{stage_name.upper()}]:")
    print(f"🔷 {startup1['name']} (Points: {startup1['score']})")
    print("     VS")
    print(f"🔶 {startup2['name']} (Points: {startup2['score']})")

    shark = choose_shark()
    print(
        f"\n🦈 Today's Shark: {shark['name']}\n"
        f"🎯 Likes: {shark['positive']} | ❌ Dislikes: {shark['negative']}\n"
        f"{shark['description']}"
    )

    apply_events(startup1, shark, icon="🔷")
    apply_events(startup2, shark, icon="🔶")

    # Tie → Shark Fight
    if startup1["score"] == startup2["score"]:
        print("\n📢 It's a tie! The sharks are circling...")
        chosen = random.choice([startup1, startup2])
        chosen["score"] += 2
        print(f"🐠 {chosen['name']} received +2 bonus points in the Shark Fight!")

    # Determines the winner and applies bonuses
    winner = startup1 if startup1["score"] > startup2["score"] else startup2
    winner["score"] += 30

    if stage_name == "final":
        print_final_announcement(winner)
    else:
        next_stage = get_next_stage_name(stage_name)
        print(f"\n🏅 {winner['name']} escaped the sharks’ bite and swims to the {next_stage}! (Points: {winner['score']})")

    return winner


def print_final_announcement(winner: Dict) -> None:
    """Displays the final tournament announcement."""
    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("📣 STARTUP TANK ANNOUNCEMENT:")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"📈 {winner['name']} faced the last shark — and bit back harder!")
    print(f"Finishing with a total of {winner['score']} points! 🎉")
    print("👏 Let's give a loud round of applause to all participants!")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")


def run_tournament(startups: List[Dict]) -> Optional[Dict]:
    """
    Controls the entire tournament:
    shuffles, runs battles, and decides the champion.
    """
    round_number = 1

    while len(startups) > 1:
        # Defines round name
        if len(startups) in [6, 8]:
            stage_name = "quarter-finals"
        elif len(startups) == 4:
            stage_name = "semi-finals"
        elif len(startups) == 2:
            stage_name = "final"
        else:
            stage_name = f"round {round_number}"

        print(f"\n[🌊 ROUND {round_number} — {len(startups)} startups are ready to face the sharks...]")

        random.shuffle(startups)
        winners, losers = [], []
        battles = [(startups[i], startups[i + 1]) for i in range(0, len(startups), 2)]
        administered = set()

        while len(administered) < len(battles):
            print("\n⚔️  Remaining Battles:")
            for idx, (s1, s2) in enumerate(battles):
                if idx not in administered:
                    print(f"[{idx + 1}] {s1['name']} vs {s2['name']}")
            print("[0] Leave tournament")

            try:
                choice = int(input("[Select battle to administer]: "))
            except ValueError:
                print("❌ Invalid input — please enter a number.")
                continue

            if choice == 0:
                print("⚡Storm’s not over!")
                confirm = input("\nLeave tournament and go back to the menu? (y/n): ").strip().lower()
                if confirm == "y":
                    print("↩️  Returning to the main menu...\n")
                    return None
                print("\n🦈 Back into the shark waters...")
                continue

            if 1 <= choice <= len(battles):
                idx = choice - 1
                if idx in administered:
                    print("\n❗ You’ve already fought this battle. Pick another.\n")
                    continue

                s1, s2 = battles[idx]
                winner = run_battle(s1, s2, stage_name)
                loser = s1 if winner is s2 else s2
                winners.append(winner)
                losers.append(loser)
                administered.add(idx)
            else:
                print("❌ Can't find that battle. Try a listed one.")

        #  Repechage: retrieves the best loser
        if len(winners) % 2 != 0 and len(winners) > 1 and losers:
            best_loser = max(losers, key=lambda s: s["score"])
            print("\n━━━━━ REPECHAGE ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f"🎣 {best_loser['name']} gets a second chance in the tournament!")
            print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            winners.append(best_loser)

        startups = winners
        round_number += 1

    return startups[0]