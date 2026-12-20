import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users/1"

response = urllib.request.urlopen(url)
data = json.loads(response.read().decode())

print("Data fetched successfully from REST API")
print(json.dumps(data, indent=4))

with open("api_output.json", "w") as file:
    json.dump(data, file, indent=4)

print("API data saved successfully!")