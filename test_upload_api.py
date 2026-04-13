import requests
import json
import base64

def test_api():
    # Login as an existing user. Let's just login as the user shown in the image 'Hussein' or create a dummy user
    # If we don't know the password, we can create one.
    res = requests.post('http://127.0.0.1:8000/api/users/register/', json={
        'username': 'test_upload_user',
        'email': 'test_upload@test.com',
        'password': 'Password123!',
        'role': 'PATIENT'
    })
    
    login_res = requests.post('http://127.0.0.1:8000/api/users/login/', json={
        'username': 'test_upload_user',
        'password': 'Password123!'
    })
    
    token = login_res.json().get('access')
    if not token:
        print("Failed to login", login_res.text)
        return

    headers = {'Authorization': f'Bearer {token}'}
    
    # create a dummy valid image (1x1 pixel png)
    img_data = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAACklEQVR4nGMAAQAABQABDQottAAAAABJRU5ErkJggg==')
    with open('dummy.png', 'wb') as f:
        f.write(img_data)
        
    with open('dummy.png', 'rb') as f:
        print("Sending PUT to update profile with multipart")
        res = requests.put(
            'http://127.0.0.1:8000/api/users/profile/update/',
            headers=headers,
            data={'phone_number': '123456789'},
            files={'profile_picture': ('dummy.png', f, 'image/png')}
        )
        print("Status Code:", res.status_code)
        print("Response:", res.text)
        
if __name__ == '__main__':
    test_api()
