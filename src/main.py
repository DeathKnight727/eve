# src/main.py - Entry point untuk AI VTuber
import os
from dotenv import load_dotenv
from src.ai.llm.example_llm import generate_response
from src.ai.tts.example_tts import speak_text
from src.backend.app import app  # Jika menggunakan FastAPI

# Load environment variables
load_dotenv()

def main():
    print("Starting AI VTuber...")
    
    # Contoh interaksi sederhana
    user_input = input("Masukkan pesan: ")
    response = generate_response(user_input)
    print(f"AI Response: {response}")
    speak_text(response)  # Mainkan suara
    
    # Jalankan server backend jika diperlukan
    # app.run(host="0.0.0.0", port=int(os.getenv("BACKEND_PORT", 8000)))

if __name__ == "__main__":
    main()
