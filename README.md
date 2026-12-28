# Vehicles_DA

# Car Sales Analytics

Interactive web application built with **Python**, **Streamlit**, **Pandas**, and **Plotly Express** to explore vehicle listings by model. Users can inspect asking-price distributions, analyze how odometer readings relate to prices, and toggle raw listing tables directly inside bordered cards.

**Live site**: https://vehicles-da.onrender.com 

## Overview

> Filter by car model to inspect asking-price distributions and see how mileage relates to price.

### Current Visualizations
- **Price Distribution by Model:** Histogram (`px.histogram`) of asking prices for a selected vehicle model, with an optional checkbox to display raw records.
- **Price vs. Odometer by Model:** Scatter plot (`px.scatter`) showing the relationship between mileage (`odometer`) and asking price (`price`) for a selected model, with an optional checkbox to inspect raw records.

## Project Structure

```text
Vehicles_DA/
├── app.py                  # Main entry point: page config, header, cards, and footer
├── vehicles_us.csv         # Vehicle listings dataset
├── requirements.txt
└── README.md
```

## Architecture & Conventions

- **Shared selector helper (`model_selector`):** Centralizes sorting unique model names and filtering `car_data`, keeping widget `key` values unique per card to avoid `DuplicateWidgetID` errors.
- **Card containers (`st.container(border=True)`):** Each visualization lives in its own isolated block with independent `selectbox` and `checkbox` keys.

## Getting Started

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / macOS / WSL
# .venv\Scripts\activate         # Windows PowerShell
```

### 2. Install dependencies

```bash
pip install requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

If you are running inside **WSL** and see browser-launch messages (`gio: Operation not supported`), run in headless mode and open `http://localhost:8501` manually:

```bash
streamlit run app.py --server.headless true
```

## Expected Dataset Columns

- `price`: Listing price of the vehicle
- `model_year`: Manufacturing/model year
- `model`: Car model name (used by the current card selectors)
- `condition`: Reported vehicle condition
- `cylinders`: Engine cylinder count
- `fuel`: Fuel type
- `odometer`: Mileage reading
- `transmission`: Transmission type
- `type`: Vehicle body style
- `paint_color`: Exterior paint color
- `is_4wd`: Four-wheel drive indicator
- `date_posted`: Date the listing was published
- `days_listed`: Number of days the listing remained active

## Roadmap

- Add multi-model comparison controls (`multiselect` or synchronized `session_state`)
- Expand back to historical price trends and top-selling brand breakdowns
- Add outlier/range filters (e.g., excluding zero-mileage or extreme price entries)

## Author

Built by **JohanDev** — [GitHub](https://github.com/joarenava)