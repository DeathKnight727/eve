"""
base_ai.py — Kelas dasar untuk modul AI (LLM, TTS, STT, dsb.) EVE.
"""
class BaseAI:
    def __init__(self, name):
        self.name = name

    def run(self, *args, **kwargs):
        raise NotImplementedError("run() harus diimplementasikan oleh subclass.")
