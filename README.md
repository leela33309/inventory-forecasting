# Inventory Forecasting System

## Overview

This project is a minimal inventory forecasting solution built for the PE Inventory Forecasting Challenge.

The system forecasts future inventory demand using historical stock movement data generated through a synthetic inventory dataset.

The project includes:
- Synthetic inventory movement data
- Demand processing pipeline
- Forecasting using Prophet
- FastAPI backend API
- Streamlit frontend dashboard
- Forecast visualization through tables and charts

---

## Project Structure

```text
inventory-forecasting/
│
├── backend/
│   ├── app.py
│   ├── data_generator.py
│   ├── demand_processing.py
│   └── forecasting.py
│
├── frontend/
│   └── app.py
│
├── data/
│   ├── synthetic_inventory.csv
│   ├── daily_demand.csv
│   └── Battery_forecast.csv
│
├── tests/
├── requirements.txt
└── README.md
## Installation

### Clone the Repository

```bash
git clone <your-repository-url>
cd inventory-forecasting
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Backend

Move to backend folder:

```bash
cd backend
```

Start FastAPI server:

```bash
py -3.13 -m uvicorn app:app --reload
```

Backend will run at:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

---

## Running the Frontend

Open a new terminal and move to project root folder.

Run Streamlit app:

```bash
streamlit run frontend/app.py
```

Frontend dashboard will run at:

```text
http://localhost:8501
```

---

## API Endpoint

### Forecast Endpoint

```http
GET /forecast/{item_name}
```

Example:

```text
http://127.0.0.1:8000/forecast/Battery
```

---

## Sample Forecast Output

The API returns:
- Item name
- Forecast duration
- Future demand predictions
- Forecast dates
- Predicted quantities

---

## Assumptions

- Forecasting is based on synthetic inventory movement data
- Demand is derived from stock-out transactions
- Prophet is used as a baseline forecasting model
- Forecast values represent estimated future demand

---

## Limitations

- Uses synthetic data only
- No real SQL Server integration
- No production deployment
- No procurement automation
- Minimal dashboard implementation

---

## Architecture Flow

```text
Synthetic Inventory Data
            ↓
Demand Processing
            ↓
Prophet Forecasting Model
            ↓
FastAPI Backend API
            ↓
Streamlit Dashboard
            ↓
Forecast Table and Graph
```

---

## Forecast Evaluation

The project uses Prophet as a baseline forecasting model to estimate future inventory demand patterns.

Forecast results are visualized using:
- Forecast tables
- Demand trend graphs

The current implementation is intended as a reusable reference workflow for inventory forecasting scenarios.

---

## Future Improvements

- Integration with real SQL Server inventory database
- Planned maintenance demand integration
- Low stock alert system
- Forecast accuracy metrics
- Downloadable forecast reports

---

## Screenshots

Add project screenshots here:
- FastAPI Swagger UI
- Streamlit Dashboard
- Forecast Graph Output

---

## Conclusion

This project demonstrates a complete inventory forecasting workflow using synthetic inventory movement data, Prophet forecasting, FastAPI APIs, and a Streamlit dashboard.

The implementation provides a reusable baseline solution for future inventory planning and demand forecasting workflows.

---