"""Start the full local application: FastAPI website/API plus Telegram bot.

The bot polling task is started by backend.main's FastAPI lifespan.
Run this file from the project root.
"""

import os

import uvicorn

from backend.main import app


if __name__ == "__main__":
    uvicorn.run(
        app,
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8000")),
        reload=False,
    )
