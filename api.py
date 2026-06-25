from flask import Flask, render_template, request
import requests

web_app = Flask(__name__)

API_KEY = "PWN4F3THAEVLLZPU9RRK7WG9H"

def get_weather_icon(condition):
    condition = condition.lower()
    if "rain" in condition:
        return "https://openweathermap.org/img/wn/10d@2x.png"
    elif "cloud" in condition:
        return "https://openweathermap.org/img/wn/04d@2x.png"
    elif "clear" in condition:
        return "https://openweathermap.org/img/wn/01d@2x.png"
    elif "snow" in condition:
        return "https://openweathermap.org/img/wn/13d@2x.png"
    else:
        return "https://openweathermap.org/img/wn/50d@2x.png"

@web_app.route('/',  methods=["GET", "POST"])
def weather():

    error = None
    weather_i = None

    if request.method == "POST":
        try:
            city = request.form["city"]

            url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}?unitGroup=metric&key={API_KEY}&contentType=json"

            response = requests.get(url)
            if response.status_code != 200:
                error = "City didn't find: please enter the name of the city you are looking for"
                return render_template("weather.html", weather=None, error=error)
            data = response.json()

            weather_i = {
                "city": data["resolvedAddress"],
                "temp": data["currentConditions"]["temp"],
                "conditions": data["currentConditions"]["conditions"],
                "date": data["days"][0]["datetime"],
                "picture": get_weather_icon(data["currentConditions"]["conditions"])
            }
        except TypeError:
            error = "Error: please enter the name of the city you are looking for"
    return render_template(
        "weather.html",
        error=error,
        weather_i=weather_i
    )

if __name__ == "__main__":
    web_app.run(debug=True)
