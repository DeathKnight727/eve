"""
app_core.py — Entry point utama sistem EVE AI VTuber.
Menangani inisialisasi modul core, state manager, dan event bus.
"""
from core.state_manager import StateManager
from core.event_bus import EventBus

def init_core():
    print("[EVE CORE] Initializing system...")
    state = StateManager()
    bus = EventBus()
    print("[EVE CORE] Core systems loaded.")
    return state, bus

if __name__ == "__main__":
    init_core()
