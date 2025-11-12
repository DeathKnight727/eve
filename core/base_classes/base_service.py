"""
base_service.py — Kelas dasar untuk service (backend, API, integrasi) EVE.
"""
class BaseService:
    def __init__(self, service_name):
        self.service_name = service_name

    def start(self):
        print(f"[EVE SERVICE] {self.service_name} started.")

    def stop(self):
        print(f"[EVE SERVICE] {self.service_name} stopped.")
