# 📈 Browser Market Share Predictor

A **Streamlit-based Predictive Analytics Tool** that visualizes historical web browser market share data and forecasts future trends using **Linear Regression** with NumPy.

This project allows users to upload their own CSV dataset, explore browser trends interactively, and predict future market share for any browser based on historical data.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🚀 Features

- 📂 Upload your own CSV dataset
- 📊 Interactive trend visualization
- 📈 Forecast future browser market share
- 🔮 Predict any future year (up to 2040)
- 📉 Automatic Linear Regression using NumPy
- ⭐ Visual prediction marker on graphs
- 📑 Multi-tab dashboard for individual browser analysis
- 📋 Overview dashboard displaying all browser trends
- 🎨 Clean and interactive Streamlit interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib

---

## 📂 Expected CSV Format

The first column must contain the years, while every other column represents a browser's market share.

Example:

| Year | Google Chrome | Apple Safari | Microsoft Edge | Mozilla Firefox | Opera |
|------|---------------|---------------|----------------|-----------------|-------|
| 2020 | 66.5 | 18.2 | 4.1 | 8.4 | 2.8 |
| 2021 | 67.1 | 18.8 | 4.5 | 7.3 | 2.3 |
| 2022 | 68.2 | 19.1 | 4.9 | 6.7 | 1.9 |

---

## 📊 How Prediction Works

The application uses **Linear Regression** (Degree 1 Polynomial) provided by NumPy.

```python
coefficients = np.polyfit(x, y, 1)
prediction_model = np.poly1d(coefficients)
```

The model estimates future market share by fitting a straight-line trend through the historical data.

Predicted values are automatically limited between:

- 0%
- 100%

to prevent unrealistic outputs.

---

## 📈 Dashboard Components

### Overview Dashboard

Displays:

- Historical trends of every browser
- Combined comparison graph
- Legend
- Uploaded dataset preview

---

### Browser Dashboard

For each browser:

- Historical market share
- Individual trend graph
- Future prediction
- Highlighted forecast point
- Prediction projection line

---

## 🔮 Predictive Analytics Playground

Users can:

- Select a browser
- Choose a future year
- Instantly generate predicted market share

Example:

```
Predicted Google Chrome Share in 2030

72.84%

+4.61% change from latest available year
```

---

## 📷 Example Workflow

1. Upload CSV
2. Select browser
3. Choose prediction year
4. View predicted market share
5. Generate dashboard
6. Explore browser tabs
7. Analyze future trend

---

## ▶ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/browser-market-share-predictor.git
```

Move into the project

```bash
cd browser-market-share-predictor
```

Install dependencies

```bash
pip install streamlit pandas numpy matplotlib
```

Run the application

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
Browser-Market-Share-Predictor
│
├── app.py
├── README.md
├── requirements.txt
└── sample_dataset.csv
```

---

## 📌 Future Improvements

- Polynomial Regression
- Exponential Trend Models
- ARIMA Time-Series Forecasting
- Prophet Forecasting
- Confidence Intervals
- Download Prediction Reports
- Export Charts as PNG
- Interactive Plotly Charts
- Multiple Prediction Algorithms
- Accuracy Metrics (MAE, RMSE, R²)

---

## ⚠ Disclaimer

This application uses **Linear Regression** for educational and exploratory purposes.

Forecasts assume that historical trends continue linearly and should not be interpreted as precise future market predictions.

---

## 🤝 Contributing

Contributions are welcome!

Feel free to fork the repository, create a feature branch, and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates further development.
