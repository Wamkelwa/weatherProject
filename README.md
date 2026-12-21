# Weather App

A Python desktop application that allows users to check current weather conditions in different cities.

Weather App uses the OpenWeatherMap API to retrieve real-time weather information and displays it through a graphical user interface built with PyQt5.

The application provides temperature readings, weather descriptions, visual weather indicators and simple recommendations based on current weather conditions.

## Features

- **City Search:** Search for weather conditions by entering a city name.
- **Live Weather Data:** Retrieve current weather information using the OpenWeatherMap API.
- **Temperature Display:** View temperatures in Celsius.
- **Weather Icons:** Display visual indicators for different weather conditions, including clear skies, clouds, rain, snow and thunderstorms.
- **Weather Descriptions:** Display the current weather condition.
- **Weather Advice:** Receive simple recommendations based on temperature and weather conditions.
- **Error Handling:** Handle invalid city names, internet connection problems and request timeouts.
- **Graphical Interface:** A simple desktop interface developed using PyQt5.


## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyQt5 | Graphical user interface |
| Requests | HTTP requests and API communication |
| OpenWeatherMap API | Weather data provider |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Wamkelwa/weatherApp.git
```

### 2. Navigate to the project directory

```bash
cd weatherApp
```

### 3. Install dependencies

```bash
pip install PyQt5 requests
```

### 4. Configure your API key

The application requires an OpenWeatherMap API key.

Each user must obtain their own API key and configure it on their computer.
Replace `your_api_key` with your own API key.

### 5. Run the application

```bash
python main.py
```

## How It Works

1. The user enters a city name.
2. The application sends an HTTP request to the OpenWeatherMap API.
3. The API returns weather information in JSON format.
4. Python processes the response.
5. The application updates the interface with the temperature, weather description, corresponding icon and weather advice.

## Error Handling

The application includes exception handling for common problems:

- Missing city names.
- Cities that cannot be found.
- Internet connection errors.
- Request timeouts.
- General request failures.

## What I Learned

Building this project gave me practical experience with:

- Python GUI development.
- Integrating third-party APIs.
- Working with HTTP requests and JSON data.
- Exception handling.
- Dynamically updating graphical interface components.
- Applying conditional statements to real-world data.
- Styling desktop applications using Qt Style Sheets.

## Future Improvements

- Add a multi-day weather forecast.
- Display additional weather information.
- Improve the graphical interface.
- Introduce more weather icons and visual effects.

## Author

**Wamkelwa PJ Shongwe**

UWC Computer Science Student

---

*Developed as a personal programming project.*