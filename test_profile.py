import requests

login_res = requests.post('http://127.0.0.1:8000/api/users/login/', json={'username': 'test_upload_user', 'password': 'Password123!'})
token = login_res.json().get('access')
headers = {'Authorization': f'Bearer {token}'}
res = requests.get('http://127.0.0.1:8000/api/users/profile/', headers=headers)
print(res.json())
