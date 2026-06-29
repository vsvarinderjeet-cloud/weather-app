import requests

api_key =  "YOUR_API_KEY_HERE"

while True:
    city = input("Enter city name (or type quit to stop): ")

    if city == "quit":
        print("Goodbye!")
        break

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        temperature = data['main']['temp']
        description = data['weather'][0]['description']
        city_name = data['name']

        print(f"Weather in {city_name}: {description}, {temperature}°C")

    except:
        print("City not found! Please check the spelling and try again.")

    print("----------")