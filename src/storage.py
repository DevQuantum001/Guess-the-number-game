import json
import os

FILE_PATH = "data/leaderboard.json"

def load_scores():
    if not os.path.exists(FILE_PATH):
        return {}
    with open(FILE_PATH, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_scores(scores):
    with open(FILE_PATH, "w") as f:
        json.dump(scores, f, indent=4)
