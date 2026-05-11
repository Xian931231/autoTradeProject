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

`.env` 파일을 프로젝트 루트에 생성합니다.

```env
TRADE_MODE=mock          # mock(모의투자) 또는 real(실전투자)

MOCK_APP_KEY=앱키
MOCK_SECRET_KEY=시크릿키
MOCK_HOST=https://mockapi.kiwoom.com
MOCK_SOCKET_URL=wss://mockapi.kiwoom.com

REAL_APP_KEY=앱키
REAL_SECRET_KEY=시크릿키
REAL_HOST=https://api.kiwoom.com
REAL_SOCKET_URL=wss://api.kiwoom.com
```

> `.env` 파일은 git에 포함되지 않습니다. 절대 커밋하지 마세요.

## 모의/실전 전환

`.env`에서 `TRADE_MODE` 값만 변경합니다.

```env
TRADE_MODE=mock   # 모의투자 (https://mockapi.kiwoom.com)
TRADE_MODE=real   # 실전투자 (https://api.kiwoom.com)
```

## 프로젝트 구조

```
autoTradeProject/
├── .env                # 실제 키 (git 제외)
├── .gitignore
├── config.py           # 환경 변수 로딩 및 모의/실전 분기
├── login.py            # 접근 토큰 발급 (fn_au10001)
└── main.py             # 종목 정보 리스트 조회 (fn_ka10099)
```

## 실행

```bash
python main.py
```

## 구현된 API

### 인증

| 함수 | TR | 설명 |
|------|----|------|
| `fn_au10001` | AU10001 | 접근 토큰 발급 |

### 주식 정보

| 함수 | TR | 설명 | 주요 파라미터 |
|------|----|------|--------------|
| `fn_ka10099` | KA10099 | 종목 정보 리스트 조회 | `mrkt_tp`: 시장구분 (0: 전체, 1: 코스피, 2: 코스닥) |

### 연속 조회 (페이징)

응답 헤더에 `cont-yn: Y`와 `next-key` 값이 있을 경우 다음 페이지를 조회할 수 있습니다.

```python
fn_ka10099(token=token, data=params, cont_yn='Y', next_key='응답받은_next_key')
```
