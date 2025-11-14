


import requests


url="https://reqres.in/"
endpoint="api/users?page=2"
response=requests.get(f"{url}{endpoint}")
# print(response.json())
output=response.json()
result=output["data"]
for i in result:
   if i["id"]==9:
       print(i['first_name'])
       break
headers={"x-api-key": "reqres-free-v1"}
data={"name":"afzal"}
endpoint_1="api/users"
response=requests.post(f"{url}{endpoint_1}", headers=headers, json=data)
print(response.json())
id=response.json()["id"]
print(id)
data={"name":"ahmed"}
endpoint_2="api/users/2"
response=requests.put(f"{url}{endpoint_2}",headers=headers, json=data)
print(response.json())
response=requests.get(f"{url}{endpoint_2}",headers=headers,)
print(response.json())