import requests

def verify():
    # Admin (Bishop scope)
    token = requests.post('http://localhost:8000/api/v1/token/', json={'username':'admin','password':'admin'}).json()['access']
    res = requests.get('http://localhost:8000/api/v1/dashboard/stats/', headers={'Authorization': f'Bearer {token}'})
    print(f"Admin Scope: {res.json().get('scope')}")
    
    # Standard User
    # Assuming 'std_user' was created in previous steps
    try:
        token2 = requests.post('http://localhost:8000/api/v1/token/', json={'username':'std_user','password':'pass'}).json()['access']
        res2 = requests.get('http://localhost:8000/api/v1/dashboard/stats/', headers={'Authorization': f'Bearer {token2}'})
        print(f"Std User Scope: {res2.json().get('scope')}")
    except Exception as e:
        print(f"Std User Error: {e}")

if __name__ == '__main__':
    verify()
