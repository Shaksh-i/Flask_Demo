from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Replace with your OpenWeatherMap API key (or use dummy data if no internet)
API_KEY = "your_api_key_here"
BASE_URL = "https://api.openweathermap.org/data/2.5/"

@app.route("/", methods=["GET", "POST"])
def weather():
    weather_data = None
    if request.method == "POST":
        city = request.form["city"]
        url = f"{BASE_URL}weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()

        if response.get("cod") != 200:
            weather_data = {"error": "City not found!"}
        else:
            weather_data = {
                "city": response["name"],
                "temp": response["main"]["temp"],
                "humidity": response["main"]["humidity"],
                "desc": response["weather"][0]["description"]
            }
    return render_template("weather.html", weather=weather_data)

@app.route("/forecast", methods=["POST", "GET"])
def forecast():
    forecast_data = []
    if request.method == "POST":
        city = request.form["city"]
        url = f"{BASE_URL}forecast?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()

        if response.get("cod") != "200":
            forecast_data = None
        else:
            for item in response["list"][:5]:
                forecast_data.append({
                    "date": item["dt_txt"],
                    "temp_min": item["main"]["temp_min"],
                    "temp_max": item["main"]["temp_max"],
                    "desc": item["weather"][0]["description"]
                })
    return render_template("forecast.html", forecast=forecast_data)

if __name__ == "__main__":
    app.run(debug=True)
