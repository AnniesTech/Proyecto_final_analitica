# Quick Start Guide - Real Estate Pipeline

## 🚀 Get Started in 3 Steps

### Step 1: Check & Install Dependencies

```bash
python setup_checker.py
```

This will:

- ✓ Check if all required libraries are installed
- ✓ Automatically install missing packages
- ✓ Validate package versions
- ✓ Display installation status

**If manual installation is needed:**

```bash
pip install -r requirements.txt
```

### Step 2: Run the Analysis Pipeline

```bash
python agent.py
```

The pipeline will:

1. **Load** your real estate data
2. **Clean & Prepare** data (handle missing values, outliers, inconsistencies)
3. **Analyze** data distribution and patterns
4. **Train** machine learning models
5. **Compare** models and select the best one
6. **Save** results to `analysis_results/` folder

### Step 3: Check Results

All results are saved in `analysis_results/`:

- `prepared_data.csv` - Cleaned dataset
- `correlation_matrix.png` - Feature relationships
- `numeric_distributions.png` - Price and size distributions
- `categorical_distributions.png` - Neighborhood and type distributions
- `eda_report.txt` - Statistical summary
- `model_report.txt` - ML model performance
- `best_model.pkl` - Trained model for predictions

---

## 📋 Prerequisites

- **Python 3.8+** installed
- **inmuebles_bogota.xlsx** in the project folder
- Internet connection (for first-time pip install)

---

## 🔧 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'sklearn'"

**Solution:**

```bash
python setup_checker.py
```

or

```bash
pip install scikit-learn
```

### Issue: "openpyxl not found"

**Solution:**

```bash
pip install openpyxl
```

### Issue: "Excel file not found"

**Make sure:**

- File is named exactly: `inmuebles_bogota.xlsx`
- File is in the same folder as `agent.py`

### Issue: "No target column found"

**Edit agent.py and specify:**

```python
TARGET_COLUMN = "precio"  # or "price" or your column name
```

---

## 📊 Understanding the Output

### Data Preparation Report

Shows:

- Records cleaned
- Missing values handled
- Duplicates removed
- Outliers managed

### EDA Visualizations

- **Correlation Matrix**: Shows which features influence price
- **Price Distribution**: How prices are spread
- **Feature Distributions**: Pattern of each variable

### Model Report

- **Model Comparison**: Performance of all models
- **Best Model**: Which algorithm performed best
- **Performance Metrics**:
  - R² (0-1, higher is better - explains % of price variation)
  - RMSE (prediction error in price units)
  - MAE (average prediction error)

---

## 💡 Tips

1. **First run takes longer** - Installing libraries can take 2-5 minutes
2. **Check visualizations** - PNGs provide valuable business insights
3. **Read the reports** - TXT reports contain detailed statistics
4. **Save the model** - `best_model.pkl` can be used for predictions
5. **Experiment** - Edit skills to try different analysis approaches

---

## 📞 Support

If you encounter issues:

1. Run `python setup_checker.py` to diagnose
2. Check error messages in the terminal
3. Ensure all files are in the correct folder
4. Verify `inmuebles_bogota.xlsx` exists and has data

---

**Happy analyzing!** 📈
