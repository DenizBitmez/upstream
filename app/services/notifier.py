import httpx
import os
import logging

logger = logging.getLogger(__name__)

class NotifierService:
    def __init__(self):
        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"
        
        if not self.bot_token or not self.chat_id:
            logger.warning("TELEGRAM CONFIG MISSING: 'TELEGRAM_BOT_TOKEN' or 'TELEGRAM_CHAT_ID' not found in .env")
        else:
            logger.info(f"Telegram Service Initialized.")

    async def send_notification(self, message: str):
        if not self.bot_token or not self.chat_id:
            logger.warning("Telegram credentials not found. Skipping notification.")
            return

        async with httpx.AsyncClient() as client:
            try:
                payload = {
                    "chat_id": self.chat_id,
                    "text": message,
                    "parse_mode": "Markdown"
                }
                response = await client.post(self.base_url, json=payload)
                if response.status_code != 200:
                    logger.error(f"Failed to send Telegram message: {response.text}")
            except Exception as e:
                logger.error(f"Error sending Telegram notification: {e}")

notifier = NotifierService()
