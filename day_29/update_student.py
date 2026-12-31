import requests
update_student = {"country": "America"}
response = requests.put('http://127.0.0.1:5001/students/Pat', json=update_student)
print(response.status_code)
print(response.json)