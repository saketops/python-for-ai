import requests
#requests library ussed to interact with the apis

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

"""
basics of api always remain same:-
1. u send req to api url with parameters
2. the api processes req and finds data
3. u receive json data 
4. u extract what u need
"""