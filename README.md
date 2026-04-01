# 🚀 AstraFlow Multi-Agent Studio

A full-stack AI-powered multi-agent automation platform built with **FastAPI**, designed to simulate a collaborative ecosystem of intelligent agents for research, writing, communication, and content generation.

---

## ✨ Features

* 🔐 **Authentication System**

  * Secure signup & login flow
  * Session-based user access

* 🎬 **Animated Landing Experience**

  * Smooth, engaging journey-based UI
  * Modern SaaS-style design

* 📊 **Dashboard**

  * Profile dock with user controls
  * Activity history tracking

* 🔍 **Research Agent**

  * Trend analysis with scoring system
  * Data-driven insights generation

* ✍️ **Writing Agent**

  * Generates blogs, scripts, essays
  * Bullet-point summaries

* 📱 **Social Media Agent**

  * Idea generation
  * Post drafting for platforms

* 📧 **Email Agent**

  * Email summarization
  * 4 smart reply suggestions

* 🧠 **Fallback AI Engine**

  * Works without external APIs
  * Ensures full app functionality offline

---

## 🛠️ Tech Stack

### Backend

* FastAPI (Python)

### Database

* MySQL (Primary)
* SQLite (Fallback)

### Frontend

* HTML, CSS, JavaScript

### AI Integration

* External LLM API (optional)

---

## 📁 Project Structure

```bash id="stx91p"
ai_multiagent_system/
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── templates/
│   ├── static/
│
├── requirements.txt
├── README.md
```

---

## ⚙️ Run Locally

### 1. Install dependencies

```bash id="i7jplp"
pip install -r requirements.txt
```

---

### 2. Start the server

```bash id="pgxy9h"
uvicorn app.main:app --reload
```

---

### 3. Open in browser

```text id="9p9axw"
http://127.0.0.1:8000
```

---

## 🗄️ Database Configuration

* Default:

  ```text id="8yx1yx"
  mysql+pymysql://root:@127.0.0.1/ai_multiagent_system
  ```

* Fallback:

  * Automatically switches to SQLite if MySQL is unavailable

* Custom:

  ```text id="4m7v0p"
  DATABASE_URL=your_database_url
  ```

---

## 🤖 Optional AI Integration

You can connect your own AI provider:

```text id="bmyb7z"
LLM_API_URL=...
LLM_API_KEY=...
LLM_MODEL=...
```

---

### ⚠️ Note:

* If not provided:

  * App uses built-in fallback AI engine
  * All features still work smoothly

---

## 🚀 Future Improvements

* Multi-agent collaboration workflows
* Advanced UI animations & transitions
* Real-time agent communication
* Role-based agent customization

---

## 👨‍💻 Author

**Saksham Pandey**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
