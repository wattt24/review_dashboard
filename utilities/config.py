import os
from dotenv import load_dotenv

# โหลดไฟล์ .env
load_dotenv()

# ดึงค่าจาก .env
LAZADA_APP_KEY = os.getenv("LAZADA_APP_KEY")
LAZADA_APP_SECRET = os.getenv("LAZADA_APP_SECRET")
LAZADA_REDIRECT_URL = os.getenv("LAZADA_REDIRECT_URL")


LINE_CHANNEL_ID = os.getenv("LINE_CHANNEL_ID")
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
LINE_ACCESS_TOKEN = os.getenv("LINE_ACCESS_TOKEN")