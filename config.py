from dotenv import load_dotenv
import os

load_dotenv()

# 트레이드 모드 분기처리
TRADE_MODE = os.getenv("TRADE_MODE", "mock")

if TRADE_MODE == "real":
    APP_KEY = os.getenv("REAL_APP_KEY")
    SECRET_KEY = os.getenv("REAL_SECRET_KEY")
    HOST = "https://api.kiwoom.com"
else:
    APP_KEY = os.getenv("MOCK_APP_KEY")
    SECRET_KEY = os.getenv("MOCK_SECRET_KEY")
    HOST = "https://mockapi.kiwoom.com"
