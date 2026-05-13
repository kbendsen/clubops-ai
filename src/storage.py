import json

from pathlib import Path

EVENTS_FILE = Path("data/events.json")

def load_events():

    if not EVENTS_FILE.exists():

        return []

    with open(EVENTS_FILE, "r") as file:

        return json.load(file)

def save_events(events):

    EVENTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(EVENTS_FILE, "w") as file:

        json.dump(events, file, indent=2)

def add_event(event):

    events = load_events()

    events.append(event)

    save_events(events)

def clear_events():

    save_events([])