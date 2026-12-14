# A tiny key-value database saved as JSON on the board
import json
import os

FILE = "db.json"

def load():
    if FILE in os.listdir():
        with open(FILE) as f:
            return json.load(f)
    return {}

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

db = load()
db["boots"] = db.get("boots", 0) + 1
db.setdefault("students", []).append("student-%d" % db["boots"])
save(db)
print("boot count:", db["boots"])
print("students:", db["students"])
