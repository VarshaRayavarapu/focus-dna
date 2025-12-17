# focus_dna.py
from dataclasses import dataclass
from typing import Dict, Tuple

DNA_TYPES = ["Deep Diver", "Dopamine Drifter", "Sensory Sentinel", "Overthinker Oracle", "Sprint Starter"]

@dataclass
class Result:
    dna: str
    scores: Dict[str, int]
    prescription: str

def score_answers(a: Dict[str, str]) -> Result:
    # initialize
    scores = {k: 0 for k in DNA_TYPES}

    # Q1: Phone pull
    if a.get("q1") == "often":
        scores["Dopamine Drifter"] += 3
    elif a.get("q1") == "sometimes":
        scores["Dopamine Drifter"] += 2
    else:
        scores["Deep Diver"] += 1

    # Q2: Noise sensitivity
    if a.get("q2") == "high":
        scores["Sensory Sentinel"] += 3
    elif a.get("q2") == "medium":
        scores["Sensory Sentinel"] += 2
    else:
        scores["Deep Diver"] += 1

    # Q3: Overthinking loop
    if a.get("q3") == "yes":
        scores["Overthinker Oracle"] += 3
    else:
        scores["Deep Diver"] += 1

    # Q4: Start difficulty
    if a.get("q4") == "hard":
        scores["Sprint Starter"] += 3
    elif a.get("q4") == "medium":
        scores["Sprint Starter"] += 2
    else:
        scores["Deep Diver"] += 1

    # Q5: Preferred work style
    if a.get("q5") == "short":
        scores["Sprint Starter"] += 2
    elif a.get("q5") == "deep":
        scores["Deep Diver"] += 2
    else:
        scores["Overthinker Oracle"] += 1

    # pick winner
    dna = max(scores, key=scores.get)

    # prescription templates
    prescriptions = {
        "Deep Diver": "Your superpower is long focus. Protect it: 60–90 min deep blocks + notifications off + one task list.",
        "Dopamine Drifter": "Your brain wants novelty. Fix: phone out of room + website blocker + 25/5 Pomodoro + reward after 1 sprint.",
        "Sensory Sentinel": "Your focus depends on environment. Fix: headphones/brown noise + clean desk + set a single visual cue (one notebook).",
        "Overthinker Oracle": "Your mind runs simulations. Fix: 2-minute brain dump + define the next tiny action + start timer for 10 minutes only.",
        "Sprint Starter": "You start fast but fade. Fix: 15-minute ignition sprint + micro-goals + visible progress bar/checklist."
    }

    return Result(dna=dna, scores=scores, prescription=prescriptions[dna])