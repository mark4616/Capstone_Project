# Capstone_Project

# Countries Data Project

A small Python project that scrapes country information, stores it in SQLite, exposes it through a REST API, and exports the results as a CSV file and chart.

## Features

- Scrapes up to 20 countries and their capitals, populations, and areas from [Scrape This Site](https://www.scrapethissite.com/pages/simple/).
- Stores country data in a local SQLite database (`countries.db`).
- Provides API endpoints to list, retrieve, create, update, and delete countries.
- Exports the API data to `exported_countries.csv` and creates `population_vs_area.png`.

## Setup

From the project directory, create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

1. Scrape the country data into the database:

   ```powershell
   python scraper.py
   ```

2. Start the API:

   ```powershell
   uvicorn api:app --reload
   ```

3. In a separate terminal, run the client to display the data and generate the CSV and chart:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   python client.py
   ```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/countries` | List all countries |
| `GET` | `/countries/{country_name}` | Get a country by name |
| `POST` | `/countries` | Add a country |
| `PUT` | `/countries/{country_name}` | Update a country's capital, population, or area |
| `DELETE` | `/countries/{country_name}` | Delete a country |
