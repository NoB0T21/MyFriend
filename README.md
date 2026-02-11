# 🤖 Misaki (みさき) — Offline Voice Assistant (Python + Whisper + Ollama + Piper)

Misaki is a **lightweight offline desktop voice assistant** built in Python that runs smoothly even on **low-end laptops**.

<table align="center">
  <tr>
    <td align="center"><img src="./face/Idle.gif" alt="Idle" width="100" style="border-radius: 15px;"/></td>
    <td align="center"><img src="./face/listening.gif" alt="Listening" width="100" style="border-radius: 15px;"/></td>
    <td align="center"><img src="./face/thinking.gif" alt="Thinking" width="100" style="border-radius: 15px;"/></td>
    <td align="center"><img src="./face/Talking1.gif" alt="Talking" width="100" style="border-radius: 15px;"/></td>
  </tr>
  <tr>
    <td align="center">Idle</td>
    <td align="center">Listening</td>
    <td align="center">Thinking</td>
    <td align="center">Talking</td>
  </tr>
</table>

It listens for a wake word (**"Hey Misaki"**), understands speech, thinks using a local LLM, and replies with a natural voice — all **without internet**.

It also includes a **cute animated robot face GUI** that changes expressions while:

* Idle 😴
* Listening 🎧
* Thinking 🤔
* Speaking 🗣️

---

## ✨ Features

✅ Wake word detection  
✅ Real-time mic streaming  
✅ Silence detection (auto stop recording)  
✅ Offline Speech-to-Text ( [Whisper](https://github.com/openai/whisper) )  
✅ Local LLM brain ( [Ollama – phi3 mini](https://ollama.com/) )  
✅ Offline Text-to-Speech ( [Piper TTS](https://github.com/OHF-Voice/piper1-gpl) )  
✅ Animated GUI with GIF expressions  
✅ Works on low-end CPU laptops  
✅ No cloud / no API cost   
✅ Take Photos and Screenshots (say take picture / screenshot)  
✅ Can access internet when ever she want  
✅ Mikami also has memory to keep information

---

## 🧠 Tech Stack

| Part     | Library                |
| -------- | ---------------------- |
| GUI      | Tkinter                |
| STT      |[ OpenAI Whisper]((https://github.com/openai/whisper))         |
| TTS      | [Piper (fast + offline)]((https://github.com/OHF-Voice/piper1-gpl)) |
| Brain    | [Ollama (phi3:mini) ]((https://ollama.com/))    |
| Audio    | sounddevice            |
| picture    | cv2            |
| screenshort    | pyautogui            |
| GIF      | Pillow                 |
| Language | Python 3.10+           |

---

## 📂 Project Structure

```
MyFriend/
│
├── main.py                   # CLI assistant
├── gui_main.py               # GUI version
│
├── 📂brain/
│   ├── cerebrum.py           # LLM logic (Ollama)
│   ├── 📂stt/
│   │   ├── auditoryCortex.py # Speech → text (Whisper)
│   └── 📂tts/
│       └── motorCortex.py    # Text → speech (Piper)
├── 📂face/                  # GIF animations
│   ├── Idle.gif
│   ├── listening.gif
│   ├── thinking.gif
│   └── Talking1.gif
├── 📂ears/
│   ├── mic.py               # record until silence
│   └── mic_small.py         # wake word chunk recorder
├── 📂ears/
│   ├── gif.py               # GifPlayer
│   └── get_path.py          # resource path helper
├── voice/                   # Piper voices
│
└── README.md
```

---

## 💻 Minimum Requirements

```bash
Processor (CPU): 2 GHz or faster.
Memory (RAM): 8 GB or higher.
Storage: 3 GB.
```

---

## ⚙️ Installation

### 1️⃣ Install Python packages

```bash
pip install -r requirements.txt

```

---

### 2️⃣ Install Ollama

Download:
👉 [https://ollama.com](https://ollama.com)

Then:

```bash
ollama pull phi3:mini
```

---

### 3️⃣ Download Piper voice

Download voice files if you want different voice:  
👉 [https://Piper.com]((https://github.com/OHF-Voice/piper1-gpl))  
Example:

```
en_US-amy-medium.onnx
en_US-amy-medium.onnx.json
```

Put inside:

```
voice/
```

---

## ▶️ Run

### GUI (recommended)

```bash
python gui_main.py
```

### CLI version

```bash
python main.py
```

---

## 🎤 Usage

Say:

```
Hey Misaki
```

Then speak your command.

Example:

```
Hey Misaki
What time is it?
```

Buddy will:

1. Wake
2. Listen
3. Think
4. Speak reply

---

## 🖥️ Performance Tips (important)

If animations lag:

### Reduce GIF size

Use:

```
200x200 px
```

### Or convert GIF → PNG frames for faster rendering

### Or use constant delay (40ms)

---

## 🧩 How it works

Flow:

```
Mic → Whisper (STT)
     → Ollama (Brain)
     → Piper (TTS)
     → Speaker
```

GUI states:

```
Idle → Listening → Thinking → Talking → Idle
```

---

## 🚀 Build EXE (Windows)

You can share Buddy with friends.

### Install:

```bash
pip install pyinstaller
```

### Build:

```bash
pyinstaller --onefile --noconsole gui_main.py
```

EXE will be in:

```
dist/gui_main.exe
```

---

## 🔒 Offline Privacy

Buddy runs:

* locally
* no internet
* no data sent anywhere

Safe for personal use.

---

## 👨‍💻 Author

**Aryan Gawade**
- 🔗 [LinkedIn](https://www.linkedin.com/in/aryan-gawade-3723672ab/)
- 🔗 [GitHub URL](https://github.com/NoB0T21)
- 🔗 [Portfolio](https://aryan21-nobot21-portfolio.vercel.app/)

---
