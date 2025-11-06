"""
shark.py
Defines the "sharks" — investors who evaluate startups in the tournament.
Handles their preferences, approval/rejection messages, and evaluation logic.
"""

import random
import textwrap
from typing import Dict, List, Optional

# ──────────────────────────────────────────────────────────────────────────────
# SHARK PROFILES
# ──────────────────────────────────────────────────────────────────────────────

SHARKS: List[Dict[str, str]] = [
    {
        "name": "Andrew",
        "positive": "traction",
        "negative": "fake_news",
        "description": "Prioritizes user traction and hates unethical behavior.",
    },
    {
        "name": "Ivan",
        "positive": "pitch",
        "negative": "bugs",
        "description": "Loves authenticity, but technical glitches are a deal-breaker.",
    },
    {
        "name": "Camellya",
        "positive": "pitch",
        "negative": "investor",
        "description": "Values clear messaging, but won’t stand investor drama.",
    },
]

_last_shark_name: Optional[str] = None


def choose_shark() -> Dict:
    """
    Returns a random shark (dict), ensuring it's not the same as the last one.
    """
    global _last_shark_name

    # Filtra para evitar repetir o último shark
    candidates = [shark for shark in SHARKS if shark["name"] != _last_shark_name]
    chosen = random.choice(candidates)
    _last_shark_name = chosen["name"]

    return chosen


# ──────────────────────────────────────────────────────────────────────────────
# SHARK RESPONSES
# ──────────────────────────────────────────────────────────────────────────────

APPROVAL_LINES: Dict[str, List[str]] = {
    "Andrew": [
        "Numbers like this? Exactly what I look for. Let’s do business.",
        "You brought the data — my money’s on you.",
        "Consistent user traction? That’s all the proof I need. I'm in.",
    ],
    "Ivan": [
        "Real talk, real energy. You’ve got my attention.",
        "That’s how you get a shark’s attention. I’m in.",
        "You didn’t deliver — you owned the stage. That’s shark material.",
    ],
    "Camellya": [
        "Strong message, compelling vision. I see a future here.",
        "Clarity meets ambition — that’s real potential.",
        "You painted a big picture and got yourself a deal.",
    ],
}

REJECTION_LINES: Dict[str, List[str]] = {
    "Andrew": [
        "Twist the facts all you want — I fund reality, not fiction.",
        "If the data isn’t real, neither is my investment. Count me out.",
        "You lost me the moment truth left the room.",
    ],
    "Ivan": [
        "If the product doesn’t work… do you want investment or sympathy?",
        "Glitches all over? I won't fund patchwork. I'm out.",
        "When I see bugs this bad... my checkbook stays closed.",
    ],
    "Camellya": [
        "Tension with investors? If pressure breaks you, growth will too.",
        "Clashing with your backers sends all the wrong signals.",
        "Can’t face a shark? Imagine a room full of them.",
    ],
}

# ──────────────────────────────────────────────────────────────────────────────
# COMMENT GENERATION
# ──────────────────────────────────────────────────────────────────────────────


def _generate_comment(round_events: Dict[str, int]) -> str:
    """
    Builds a neutral feedback comment based on the events of the round.
    Used when the shark neither approves nor rejects.
    """
    pros, cons = [], []

    if round_events.get("pitch"):
        pros.append("a sharp presentation")
    if round_events.get("traction"):
        pros.append("solid traction numbers")

    if round_events.get("bugs"):
        cons.append("technical issues compromised the execution")
    if round_events.get("investor"):
        cons.append("there was tension with investors")
    if round_events.get("fake_news"):
        cons.append("misleading data hurt credibility")

    if not pros and not cons:
        return "The performance was modest and went mostly unnoticed."

    comment = ""
    if pros:
        comment += "You had " + " and ".join(pros)
    if pros and cons:
        comment += ", but "
    if cons:
        comment += " and ".join(cons)

    return comment.capitalize() + "."


# ──────────────────────────────────────────────────────────────────────────────
# SHARK EVALUATION LOGIC
# ──────────────────────────────────────────────────────────────────────────────


def evaluate_by_shark(round_events: Dict[str, int], startup: Dict, shark: Dict) -> None:
    """
    Evaluates a startup based on a shark’s preferences.
    Prints an approval, rejection, or neutral comment.
    """
    name = startup["name"]
    positive_key = shark["positive"]
    negative_key = shark["negative"]

    hit_pos = round_events.get(positive_key, 0) > 0
    hit_neg = round_events.get(negative_key, 0) > 0

    # Calculates general negative events
    total_negs = round_events["bugs"] + round_events["fake_news"] + round_events["investor"]

    # Selects response type
    if hit_neg:
        line = random.choice(REJECTION_LINES[shark["name"]])
        msg = f"❌ {shark['name']}: \"{line}\""

    elif hit_pos and total_negs <= 1:
        startup["approvals"] += 1
        line = random.choice(APPROVAL_LINES[shark["name"]])
        msg = f"☑️  {shark['name']}: \"{line}\""

    else:
        comment = _generate_comment(round_events)
        wrapped = textwrap.fill(comment, width=65)
        msg = f"💬 {shark['name']} about {name}: {wrapped}"

    print("\n━━━━━ SHARKS' FEEDBACK ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(msg)
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")