# 키움증권 REST API 자동매매 시스템

키움증권 REST OpenAPI를 활용한 한국 주식 자동매매 프로그램입니다.

## 요구사항

- Python 3.13+
- 키움증권 OpenAPI 앱키/시크릿키 ([키움 개발자센터](https://developers.kiwoom.com) 발급)

## 설치

```bash
pip install requests python-dotenv
```

## 환경 설정

```env
TRADE_MODE=mock          # mock(모의투자) 또는 real(실전투자)

MOCK_APP_KEY=앱키
MOCK_SECRET_KEY=시크릿키

REAL_APP_KEY=앱키
REAL_SECRET_KEY=시크릿키
```

> `.env` 파일은 git에 포함되지 않습니다. 절대 커밋하지 마세요.

## 프로젝트 구조

```
autoTradeProject/
├── .env                # 실제 키 (git 제외)
├── .env.example        # 키 없는 템플릿 (git 포함)
├── .gitignore
├── config.py           # 환경 변수 로딩 및 모의/실전 분기
└── autoTreade.py       # 메인 실행 파일
```

## 실행

```bash
python autoTreade.py
```

## 모의/실전 전환

`.env`에서 `TRADE_MODE` 값만 변경합니다.

```env
TRADE_MODE=mock   # 모의투자 (https://mockapi.kiwoom.com)
TRADE_MODE=real   # 실전투자 (https://api.kiwoom.com)
```
