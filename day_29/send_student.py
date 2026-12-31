import requests
new_student = {"name": "Kayley", "country": "Italy", "age": 32}
response = requests.post('http://127.0.0.1:5001/students', json=new_student)
print(response.status_code)
print(response.json())