"""
event_bus.py — Sistem event-driven sederhana untuk sinkronisasi antar modul EVE.
"""
class EventBus:
    def __init__(self):
        self.listeners = {}

    def subscribe(self, event_name, callback):
        self.listeners.setdefault(event_name, []).append(callback)
        print(f"[EVE EVENT] Listener added to '{event_name}'")

    def emit(self, event_name, data=None):
        print(f"[EVE EVENT] Emitting '{event_name}' with data: {data}")
        for callback in self.listeners.get(event_name, []):
            callback(data)
