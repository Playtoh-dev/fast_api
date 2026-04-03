from pathlib import Path
import json

AUTH_DIR = Path("data")
AUTH_FILE = AUTH_DIR / "users.json"

def load_users():
    if AUTH_FILE.exists():
        with open(AUTH_FILE, "r") as f:
            content = f.read()
            if content.strip():
                return json.loads(content) 
    return []

def save_users(users):
    AUTH_DIR.mkdir(parents=True, exist_ok=True)
    with open(AUTH_FILE, "w") as f:
        json.dump(users, f, indent=4)
