# What Temperature Had When Went Run

Retrieve historical, current, and forecast weather data for a given geographic location using the OpenWeather API.

## Features

- **Current Weather**: Get real-time weather conditions for any location
- **Historical Data**: Retrieve weather data for a specific time period (using OpenWeather Time Machine API)
- **5-Day Forecast**: Get 3-hour step forecast for upcoming days

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/davidraba/what-temperature-had-when-went-run.git
   cd what-temperature-had-when-went-run
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install requests python-dotenv
   ```

4. **API Key Configuration**
   - The API key is stored in `.env` file (never commit this file)
   - To use your own API key, update the `OPENWEATHER_API_KEY` in `.env`

## Usage

### Current Weather
```bash
python weather.py <latitude> <longitude>
```
Example:
```bash
python weather.py 41.38879 2.15899
```

### Historical Weather (specific time period)
```bash
python weather.py <latitude> <longitude> <start_iso> <end_iso>
```
Example:
```bash
python weather.py 41.38879 2.15899 2024-01-15T10:00:00Z 2024-01-15T18:00:00Z
```

### Output includes:
- Temperature (°C)
- Feels like temperature (°C)
- Humidity (%)
- Pressure (hPa)
- Weather description
- Wind speed (m/s)

## Security

- **Never commit `.env`** - contains your API key
- The `.gitignore` file ensures `.env` is excluded from version control
- If you accidentally commit secrets, rotate your API key immediately

## API Reference

This project uses [OpenWeather API](https://openweathermap.org/api):
- Current Weather: `/data/2.5/weather`
- Historical Data: `/data/3.0/onecall/timemachine`
- Forecast: `/data/2.5/forecast`

## License

MIT