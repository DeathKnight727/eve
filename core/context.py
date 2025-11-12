"""
context.py — Menyimpan konfigurasi global & dependency injection container untuk EVE.
"""
import yaml

class AppContext:
    def __init__(self, config_path="config/settings.yaml"):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        print("[EVE CONTEXT] Configuration loaded.")

    def get(self, key, default=None):
        return self.config.get(key, default)
