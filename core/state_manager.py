"""
state_manager.py — Mengelola status runtime AI dan avatar EVE.
"""
class StateManager:
    def __init__(self):
        self.mood = "neutral"
        self.context = {}
        self.active = True

    def update_mood(self, mood):
        print(f"[EVE STATE] Mood updated: {mood}")
        self.mood = mood

    def get_state(self):
        return {"mood": self.mood, "active": self.active}
