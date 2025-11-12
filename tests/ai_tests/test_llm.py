# Test LLM
import unittest
from src.ai.llm.example_llm import generate_response

class TestLLM(unittest.TestCase):
    def test_response(self):
        resp = generate_response("Hello")
        self.assertIsInstance(resp, str)
