# Vehicle Registration Dashboard

## 📌 Objective
An investor-friendly dashboard for analyzing vehicle registration trends using synthetic Vahan-like data.

## 🚀 Features
- Category-wise (2W, 3W, 4W) registration analysis
- Manufacturer-wise registration analysis
- YoY (Year-over-Year) and QoQ (Quarter-over-Quarter) growth
- Interactive filters (date range, category, manufacturer)
- Graphs with trends & % changes
- Investor insights

## 🛠 Tech Stack
- Python
- Streamlit
- Pandas
- Plotly
- SQLite (via SQLAlchemy)

## ▶️ How to Run
```bash
pip install -r requirements.txt
python create_db.py
python generate_realistic_data.py
streamlit run app.py
