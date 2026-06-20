# Groq-Chatbot

> Streamlit-based Q&A chatbot powered by Groq and LangChain.

![GitHub stars](https://img.shields.io/github/stars/GARVITJAIN-1/Groq-Chatbot?style=for-the-badge&logo=github) ![GitHub forks](https://img.shields.io/github/forks/GARVITJAIN-1/Groq-Chatbot?style=for-the-badge&logo=github) ![GitHub issues](https://img.shields.io/github/issues/GARVITJAIN-1/Groq-Chatbot?style=for-the-badge&logo=github) ![Last commit](https://img.shields.io/github/last-commit/GARVITJAIN-1/Groq-Chatbot?style=for-the-badge&logo=github) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📑 Table of Contents

- [Description](#description)
- [Key Features](#key-features)
- [Use Cases](#use-cases)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Key Dependencies](#key-dependencies)
- [Project Structure](#project-structure)
- [Development Setup](#development-setup)
- [Contributing](#contributing)

## 📝 Description

Groq-Chatbot is a Python-based conversational application designed to provide a web interface for interacting with Groq's high-performance large language models. Built using Streamlit, the application offers a lightweight, responsive interface that allows users to ask questions and receive answers from supported chat models in real-time.

The application integrates LangChain for model interaction, using ChatGroq and structured prompt templates to handle conversational flow. It supports direct customization of model parameters like temperature, max tokens, and model type, while incorporating built-in LangChain tracing to allow developers to monitor, debug, and optimize prompt performance.

## ✨ Key Features

- **💬 Interactive Streamlit UI** — Provides a clean web-based interface for sending questions and displaying generated responses.
- **🚀 Groq Integration** — Utilizes the ChatGroq model wrapper from LangChain to interface directly with Groq APIs.
- **🎛️ Customizable Generation Parameters** — Allows fine-tuning of response generation through adjustable settings like temperature and maximum token count.
- **📊 LangChain Tracing Support** — Enables LangChain V2 tracing via environment variables to assist with debugging and prompt run monitoring.

## 🎯 Use Cases

- Deploying a lightweight, web-accessible Q&A playground for testing Groq's API and language models.
- Prototyping prompt templates and studying model responses with varying temperature parameters.
- Analyzing model execution paths and performance metrics using integrated LangChain tracing.

## 🛠️ Tech Stack

- 🐍 **Python**

**Notable libraries:** LangChain

## ⚡ Quick Start

```bash

# 1. Clone the repository
git clone https://github.com/GARVITJAIN-1/Groq-Chatbot.git

# 2. Create & activate a virtualenv
python -m venv venv && source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## 📦 Key Dependencies

```
langchain: latest
langchain-core: latest
langchain-community: latest
langchain-openai: latest
langchain-ollama: latest
langchain-groq: latest
langchain-text-splitters: latest
python-dotenv: latest
streamlit: latest
faiss-cpu: latest
pypdf: latest
chromadb: latest
langchain_huggingface: latest
langchain_chroma: latest
sentence-transformers: latest
```

## 📁 Project Structure

```
.
├── app.py
└── requirements.txt
```

## 🛠️ Development Setup

### Python
1. Install Python (v3.10+ recommended)
2. `python -m venv venv && source venv/bin/activate`  (Windows: `venv\Scripts\activate`)
3. `pip install -r requirements.txt`

## 👥 Contributing

Contributions are welcome! Here's the standard flow:

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/GARVITJAIN-1/Groq-Chatbot.git`
3. **Branch**: `git checkout -b feature/your-feature`
4. **Commit**: `git commit -m 'feat: add some feature'`
5. **Push**: `git push origin feature/your-feature`
6. **Open** a pull request

Please follow the existing code style and include tests for new behavior where applicable.

---
*This README was generated with ❤️ by [ReadmeBuddy](https://readmebuddy.com)*
