import requests
#response = requests.get("https://jsonplaceholder.typicode.com/users/999")
#status = response.status_code
#if status == 200:
   # users = response.json()
    #for user in users:
       # print(user["name"])
#else:
    #print(f'this is an error, status code is {status}')

#print(response.status_code)
#users = response.json()
#print(type(users), len(users))
#for user in users:
    #print(user["name"])

user_detail = {"name": "Clive", "country": "Australia"}
#response = requests.post("https://jsonplaceholder.typicode.com/users", json=user_detail)
#print(response.status_code)
#print(response.json())
response = requests.put("https://jsonplaceholder.typicode.com/users/1", json=user_detail)
print(response.status_code)
print(response.json)

response_2 = requests.delete("https://jsonplaceholder.typicode.com/users/1")
print(response_2.status_code)
print(response_2.json())