# 🤖 MiMo Chat

![Python](https://img.shields.io/badge/python-3.9+-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.30+-red)
![License](https://img.shields.io/badge/license-MIT-green)

A sleek, streaming conversational AI chatbot powered by **Xiaomi MiMo** large language models.

## ✨ Features

- 💬 Real-time **streaming** responses
- 🎛️ Adjustable temperature, max tokens, and model selection
- 🗑️ One-click chat history clear
- 📱 Responsive Streamlit UI
- 🔐 Secure API key management via `.env`

## 🚀 Quick Start

```bash
cp .env.example .env
# Edit .env and add your MIMO_API_KEY
pip install -r requirements.txt
streamlit run main.py
```

## 🏗️ Architecture

```
User Input → Streamlit UI → OpenAI SDK (MiMo endpoint) → Streaming Response
                          ↕
                  Session State (chat history)
```

## 🔑 Configuration

| Variable | Default | Description |
|---|---|---|
| `MIMO_API_KEY` | — | Your MiMo API key |
| `MIMO_BASE_URL` | `https://api.xiaomimo.com/v1` | API endpoint |
| `MIMO_MODEL` | `mimopro/mimo-v2.5` | Model identifier |

## 📄 License

MIT © Xiaomi MiMo Community
