"""
scheduler.py — Menangani jadwal tugas (animasi, ekspresi, suara, dll.) untuk EVE.
"""
import time
import threading

class Scheduler:
    def __init__(self):
        self.tasks = []

    def schedule(self, func, interval):
        def loop():
            while True:
                func()
                time.sleep(interval)
        thread = threading.Thread(target=loop, daemon=True)
        self.tasks.append(thread)
        thread.start()
        print(f"[EVE SCHEDULER] Task scheduled every {interval}s.")
