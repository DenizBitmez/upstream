# 🚀 UpStream

**UpStream** is a high-performance, asynchronous website monitoring system built with **FastAPI**. It tracks the uptime and latency of your websites in real-time, sends instant alerts via **Telegram** when a site goes down, and visualizes live data on a "Matrix-style" **DevOps Dashboard**.

![Dashboard Preview](assets/image.png)

## Features

*   **Real-time Monitoring**: Asynchronous checks using `httpx` and `asyncio`.
*   **Live Dashboard**: WebSocket-powered dark-mode UI for watching status and latency in real-time.
*   **Instant Alerts**: Sends Telegram notifications immediately when a site returns a non-200 status code or times out.
*   **Data Persistence**: Logs every check to a SQLite (dev) or PostgreSQL (prod) database.
*   **Interactive UI**: Add new sites to monitor directly from the dashboard.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone 
    cd upstream
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment:**
    Create a `.env` file in the root directory:
    ```ini
    DATABASE_URL=sqlite+aiosqlite:///./upstream.db
    SECRET_KEY=your_secret_key_here
    
    # Telegram Bot Config
    TELEGRAM_BOT_TOKEN=your_bot_token_here
    TELEGRAM_CHAT_ID=your_chat_id_here
    ```
    *(To get a Token, message `@BotFather` on Telegram. To get Chat ID, message `@userinfobot`.)*

## Usage

1.  **Start the Server:**
    ```bash
    uvicorn app.main:app --reload
    ```

2.  **Access the Dashboard:**
    Go to **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

3.  **Add Sites:**
    Click the **"+ New Target"** button in the dashboard top-right corner to start monitoring a new URL.

## Project Structure

```
upstream/
├── app/
│   ├── api/            # API Routers (Sites, Stats, Real-time)
│   ├── core/           # Database config
│   ├── models/         # SQLModel database tables
│   ├── services/       # Monitoring, Alerting, WebSockets
│   ├── static/         # Frontend Dashboard (HTML/CSS/JS)
│   └── main.py         # App entry point
├── .env                # Secrets (Gitignored)
├── requirements.txt    # Python dependencies
└── verify_system.py    # Testing script
```

## Tech Stack

*   **Python 3.10+**
*   **FastAPI** (Backend Framework)
*   **SQLModel / SQLAlchemy** (ORM)
*   **WebSockets** (Real-time communication)
*   **HTML5 / CSS3 / Vanilla JS** (Frontend)

## 📝 License

MIT
