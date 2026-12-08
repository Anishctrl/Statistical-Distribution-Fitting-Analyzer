# 📊 Statistical Distribution Fitting Analyzer

An interactive **Python + Streamlit** application for fitting Gaussian and non-Gaussian probability distributions to real-world datasets using **Maximum Likelihood Estimation (MLE)**. The application compares multiple statistical models using **Kolmogorov–Smirnov (KS) Test**, **Akaike Information Criterion (AIC)**, and **Bayesian Information Criterion (BIC)** to identify the best-fitting probability distribution.

---

## ✨ Features

- Upload any CSV dataset
- Select any numerical column
- Fit multiple probability distributions
- Maximum Likelihood Estimation (MLE)
- Kolmogorov–Smirnov (KS) Goodness-of-Fit Test
- Akaike Information Criterion (AIC)
- Bayesian Information Criterion (BIC)
- Compare Gaussian and non-Gaussian distributions
- Interactive Streamlit dashboard
- Download comparison results as CSV

---

## 📈 Supported Probability Distributions

- Normal (Gaussian)
- Exponential
- Gamma
- Weibull
- Log-Normal

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- SciPy
- Matplotlib
- Statsmodels

---

## 📂 Project Structure

```text
Statistical-Distribution-Fitting-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── insurance.csv
│
├── src/
│   ├── __init__.py
│   └── distribution_analysis.py
│
│

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Statistical-Distribution-Fitting-Analyzer.git
```

### 2. Move into the project directory

```bash
cd Statistical-Distribution-Fitting-Analyzer
```

### 3. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

---

## 📊 Sample Dataset

This project uses the **Medical Insurance Cost Dataset** for demonstration.

Dataset Columns:

- age
- sex
- bmi
- children
- smoker
- region
- charges

---

## 📷 Application Workflow

1. Upload a CSV file.
2. Select a numerical column.
3. Fit multiple probability distributions.
4. Compare models using KS Test, AIC, and BIC.
5. Identify the best-fitting distribution.
6. Download the comparison results.

---

## 📌 Statistical Techniques Used

- Maximum Likelihood Estimation (MLE)
- Probability Density Function (PDF)
- Kolmogorov–Smirnov Test
- Akaike Information Criterion (AIC)
- Bayesian Information Criterion (BIC)
- Statistical Distribution Fitting

---

## 🚀 Future Improvements

- CDF Comparison
- Q-Q Plot Visualization
- Probability Calculator
- Additional Probability Distributions
- Interactive Statistical Report Generation

---

## 👨‍💻 Author

**Manish Rai**

M.Tech (Artificial Intelligence), Delhi Technological University

GitHub: https://github.com/rai8896

