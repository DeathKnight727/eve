
````markdown
# 💻 Instalasi EVE di Windows

Panduan ini menjelaskan cara menginstal dan menjalankan **EVE (AI VTuber)** di Windows 10/11.

---

## 1️⃣ Persyaratan Sistem

- Python 3.11 atau 3.12
- Git
- Visual Studio Build Tools (untuk library C-extension)
- FFmpeg (untuk TTS/STT & video processing)
- OBS Studio (opsional, untuk streaming)

---

## 2️⃣ Clone Repositori

```powershell
git clone https://github.com/DeathKnight727/eve.git
cd eve
````

---

## 3️⃣ Buat Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\activate
```

> Pastikan prompt berubah menjadi `(venv)`.

---

## 4️⃣ Instal Dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

Jika ingin extras (opsional):

```powershell
pip install .[ai_extra, animation_extra, dev]
```

---

## 5️⃣ Konfigurasi Environment

Buat file `.env` di folder `config/`:

```dotenv
OPENAI_API_KEY=your_openai_api_key
ELEVENLABS_API_KEY=your_elevenlabs_api_key
TWITCH_CLIENT_ID=your_twitch_client_id
TWITCH_SECRET=your_twitch_secret
DISCORD_TOKEN=your_discord_bot_token
```

Sesuaikan `settings.yaml` untuk avatar:

```yaml
avatar:
  name: "EVE"
  emotion_model: "diffusion"
  voice_profile: "female_soft"
  language: "id-ID"
```

---

## 6️⃣ Menjalankan Sistem

### Backend FastAPI

```powershell
uvicorn src.backend.app:app --reload
```

### Integrasi OBS (opsional)

```powershell
python src.integration.obs_plugin.py
```

### Mode Interaktif AI

```powershell
python core/app_core.py
```

---

## 7️⃣ Testing

```powershell
pytest
```

---

## 8️⃣ Deployment (Docker, opsional)

```powershell
docker-compose up --build
```

---

✅ EVE siap dijalankan di Windows!

````

---

### 📄 `docs/os/linux.md`

```markdown
# 🐧 Instalasi EVE di Linux

Panduan ini menjelaskan cara menginstal dan menjalankan **EVE (AI VTuber)** di distribusi Linux (Ubuntu/Debian).

---

## 1️⃣ Persyaratan Sistem

- Python 3.11 atau 3.12
- Git
- Build-essential, libsndfile1, ffmpeg
- OBS Studio (opsional, untuk streaming)

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip build-essential libsndfile1 ffmpeg
````

---

## 2️⃣ Clone Repositori

```bash
git clone https://github.com/DeathKnight727/eve.git
cd eve
```

---

## 3️⃣ Buat Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

> Pastikan prompt berubah menjadi `(venv)`.

---

## 4️⃣ Instal Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Optional extras:

```bash
pip install .[ai_extra, animation_extra, dev]
```

---

## 5️⃣ Konfigurasi Environment

Buat file `.env` di folder `config/`:

```bash
nano config/.env
```

Isi:

```dotenv
OPENAI_API_KEY=your_openai_api_key
ELEVENLABS_API_KEY=your_elevenlabs_api_key
TWITCH_CLIENT_ID=your_twitch_client_id
TWITCH_SECRET=your_twitch_secret
DISCORD_TOKEN=your_discord_bot_token
```

Edit `settings.yaml` sesuai kebutuhan avatar:

```yaml
avatar:
  name: "EVE"
  emotion_model: "diffusion"
  voice_profile: "female_soft"
  language: "id-ID"
```

---

## 6️⃣ Menjalankan Sistem

### Backend FastAPI

```bash
uvicorn src.backend.app:app --reload
```

### Integrasi OBS (opsional)

```bash
python src/integration/obs_plugin.py
```

### Mode Interaktif AI

```bash
python core/app_core.py
```

---

## 7️⃣ Testing

```bash
pytest
```

---

## 8️⃣ Deployment (Docker, opsional)

```bash
docker-compose up --build
```

