"""
base_controller.py — Kelas dasar untuk pengendali logika avatar & AI pipeline EVE.
"""
class BaseController:
    def __init__(self, name):
        self.name = name

    def handle(self, event, data):
        raise NotImplementedError("handle() harus diimplementasikan oleh subclass.")
