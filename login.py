import requests
import json
import config

# 접근토큰 발급
def fn_au10001():

	# API 엔드포인트
	url = config.HOST + '/oauth2/token'

	# API 요청 헤더
	headers = {
		'Content-Type': 'application/json;charset=UTF-8',
	}
	# API 요청 바디
	data = {
		'grant_type': 'client_credentials',
		'appkey': config.APP_KEY,
		'secretkey': config.SECRET_KEY,
	}

	# API 요청
	response = requests.post(url, headers=headers, json=data)
	# print('Code:', response.status_code)
	# print('Header:', json.dumps({key: response.headers.get(key) for key in ['next-key', 'cont-yn', 'api-id']}, indent=4, ensure_ascii=False))
	# print('Body:', json.dumps(response.json(), indent=4, ensure_ascii=False))


	return response.json().get('token')

# 메인 함수
# if __name__ == '__main__':
# 	print(f'[{config.MODE}] 토큰 발급 요청')
# 	token = fn_au10001()
# 	print("토큰 : ", token)