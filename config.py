from dotenv import load_dotenv
import os

load_dotenv()

# 트레이드 모드 분기처리
TRADE_MODE = os.getenv("TRADE_MODE", "mock")

if TRADE_MODE == "real": #실전
    MODE = "실전"
    APP_KEY = os.getenv("REAL_APP_KEY")
    SECRET_KEY = os.getenv("REAL_SECRET_KEY")
    HOST = os.getenv("REAL_HOST")
    SOCKET_URL = os.getenv("REAL_SOCKET_URL")
else: #모의
    MODE = "모의"
    APP_KEY = os.getenv("MOCK_APP_KEY")
    SECRET_KEY = os.getenv("MOCK_SECRET_KEY")
    HOST = os.getenv("MOCK_HOST")       
    SOCKET_URL = os.getenv("MOCK_SOCKET_URL")
