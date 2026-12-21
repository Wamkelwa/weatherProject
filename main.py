import sys
import requests
from PyQt5.QtWidgets import (
    QApplication, QPushButton, QWidget, QVBoxLayout, QLabel, QLineEdit)
from PyQt5.QtCore import Qt
class weatherApp(QWidget):

    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Please enter your city name : ", self)
        self.city_input = QLineEdit(self)
        self.getWeather_button = QPushButton("Get weather", self)
        self.temperature_label = QLabel(self)
        self.symbol_label = QLabel(self)
        self.weatherDescription_input = QLabel(self)
        self.advice_label = QLabel(self)

        self.initUI()

    def initUI(self):

        self.setWindowTitle("weatherApp")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.getWeather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.symbol_label)
        vbox.addWidget(self.weatherDescription_input)
        vbox.addWidget(self.advice_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.symbol_label.setAlignment(Qt.AlignCenter)
        self.weatherDescription_input.setAlignment(Qt.AlignCenter)
        self.advice_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.getWeather_button.setObjectName("getWeather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.symbol_label.setObjectName("symbol_label")
        self.weatherDescription_input.setObjectName("weatherDescription_input")

        self.setStyleSheet("""
            QWidget {
                background-color: #1E293B;
                color: white;
                font-family: Arial;
            }

            QLabel {
                font-size: 16px;
            }

            QLabel#city_label {
                font-size: 30px;
                font-weight: bold;
            }

            QLabel#temperature_label {
                font-size: 60px;
                font-weight: bold;
            }

            QLabel#symbol_label {
                font-size: 65px;
            }

            QLineEdit {
                background-color: white;
                color: black;
                padding: 10px;
                border-radius: 8px;
                font-size: 16px;
            }

            QPushButton#getWeather_button {
                background-color: #38BDF8;
                color: black;
                padding: 12px;
                border-radius: 8px;
                font-size: 18px;
                font-weight: bold;
            }

            QPushButton#getWeather_button:hover {
                background-color: #0EA5E9;
            }
        """)

        self.getWeather_button.clicked.connect(self.get_weather)

    def get_weather(self):

        api_key = "your_api_key"
        city = self.city_input.text().strip()

        if not city:
            self.displayError("Please enter a city name : ")
            return

        url = "https://api.openweathermap.org/data/2.5/weather"

        try:

            response = requests.get(
                url,
                params={
                    "q": city,
                    "appid": api_key,
                    "units": "metric"
                },
                timeout=10
            )

            data = response.json()
            if str(data.get("cod")) == "200":
                self.displayWeather(data)
            else:
                self.displayError(data.get("message", "Unable to retrieve weather."))
        except requests.exceptions.ConnectionError:
            self.displayError("No internet connection. Please check your network!")

        except requests.exceptions.Timeout:

            self.displayError("The request timed out. Please try again.")
        except requests.exceptions.RequestException:

            self.displayError("Something went wrong. Please try again.")

    def displayError(self, message="City entered not found!"):

        self.temperature_label.setText("")
        self.symbol_label.setText("❌")
        self.weatherDescription_input.setText(message)
        self.advice_label.setText("")

    def displayWeather(self, data):

        temperature = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        condition = data["weather"][0]["main"]
        self.temperature_label.setText(f"{temperature:.1f}°C")
        weather_symbols = {
            "Clear": "🌞","Clouds": "☁️","Rain": "🌧️","Drizzle": "🌦️","Thunderstorm": "⛈️","Snow": "❄️","Mist": "🌫️", "Fog": "🌫️"
        }
        self.symbol_label.setText(weather_symbols.get(condition, "🌡️"))
        self.weatherDescription_input.setText(weather.capitalize())

        if condition == "Rain" or condition == "Drizzle":
            advice = "Take an umbrella! ☔"

        elif condition == "Thunderstorm":
            advice = "Stormy weather! Stay indoors if possible."

        elif condition == "Snow":
            advice = "Wear warm clothes! 🧥"

        elif temperature < 10:
            advice = "It's very cold. Wear a warm jacket! 🧥"

        elif temperature < 18:
            advice = "A jacket might come in handy."

        elif temperature > 30:
            advice = "It's hot! Wear light clothes and stay hydrated."

        elif condition == "Clear":
            advice = "Nice weather! You might need sunglasses. 😎"

        else:
            advice = "Enjoy your day!"

        self.advice_label.setText(advice)

if __name__ == '__main__':
     app = QApplication(sys.argv)
     weather_app = weatherApp()
     weather_app.show()
     sys.exit(app.exec_())