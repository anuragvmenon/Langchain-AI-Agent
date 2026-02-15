## Run the API

* `cd` into the `/api` directory
* execute `uv run uvicorn main:app --reload` to start the API
* you can find the API docs at `http://localhost:8000/docs`
* you can test the streaming by running the `streaming-test.ipynb` notebook

## Run the App

* `cd` into the `/app` directory
* execute `npm install` to install the dependencies
* execute `npm run dev` to start the app
* you can find the app at `http://localhost:3000`
# 🤖 Real-Time AI Agent with LangChain & Gemini

A full-stack generative AI application that delivers **real-time, streaming responses** using Google's Gemini Pro model. Built with **FastAPI** (Backend) and **Next.js/React** (Frontend).

## 🚀 Key Features
* **⚡ Real-Time Streaming:** Zero latency token-by-token responses.
* **🧠 Google Gemini:** Powered by `gemini-2.5-flash` for high speed.
* **🔍 Search Enabled:** Uses SerpAPI to find real-time data for 2025/2026.
* **⚛️ Modern Stack:** React 18, Next.js, and FastAPI.

## 🛠️ Setup Instructions

### 1. Prerequisites
* Python 3.10+
* Node.js & npm installed
* API Keys for Google Gemini and SerpAPI.

### 2. Backend Setup (The Brain)
```bash
cd api
# Install dependencies
pip install -r requirements.txt
# Run the server
uvicorn main:app --reload