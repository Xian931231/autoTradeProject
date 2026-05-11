import requests
import json
import config

# 접근토큰 발급
def fn_au10001():
	url = config.HOST + '/oauth2/token'
	headers = {
		'Content-Type': 'application/json;charset=UTF-8',
	}
	data = {
		'grant_type': 'client_credentials',
		'appkey': config.APP_KEY,
		'secretkey': config.SECRET_KEY,
	}
	response = requests.post(url, headers=headers, json=data)
	print('Code:', response.status_code)
	print('Header:', json.dumps({key: response.headers.get(key) for key in ['next-key', 'cont-yn', 'api-id']}, indent=4, ensure_ascii=False))
	print('Body:', json.dumps(response.json(), indent=4, ensure_ascii=False))

if __name__ == '__main__':
	print(f'[{config.TRADE_MODE.upper()}] 토큰 발급 요청')
	fn_au10001()