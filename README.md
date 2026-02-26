# ML Intern Round-0 Task

## 📌 Objective

This project is my solution for the Round-0 Machine Learning Internship task. The aim was to build a simple and reproducible pipeline to process the data, generate signals, and output useful metrics.

---

## 🧠 Approach

### 1. Data Understanding

* The dataset contains time-series crypto data (timestamp, open, high, low, close, volume).
* I used the **close price** for all calculations as required.

---

### 2. Preprocessing

* Cleaned column names (lowercase, removed spaces)
* Checked for basic data issues
* Handled CSV formatting issues (like delimiter problems)

---

### 3. Core Logic

* Calculated rolling mean on the `close` column using the given window size
* Generated signals:

  * 1 if close > rolling mean
  * 0 otherwise
* I used rolling mean because it’s a simple way to understand short-term trends

---

### 4. Output

* Total rows processed
* Signal rate (percentage of 1s)
* Execution time

Results are saved in:

* `metrics.json`
* `run.log`

---

## ⚙️ How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the script

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## 📊 Results

* Signal rate is around **0.49 – 0.50**
* The signals are fairly balanced (no strong bias)
* Rolling mean smooths the data and helps in simple signal generation

---

## 🧪 Assumptions

* The dataset contains a valid `close` column
* Data is already in correct time order

---

## ⚠️ Limitations

* No advanced handling for outliers or missing timestamps
* Logic is simple and can be improved

---

## 🚀 Improvements

* Add better validation checks
* Use more indicators (moving averages, etc.)
* Add plots or visualizations

---

## 🧠 Key Learnings

* Learned how to deal with messy real-world data (CSV issues)
* Improved debugging and problem-solving
* Got hands-on experience with building a reproducible pipeline
