# Real Estate Data Analysis Project - Structure Overview

## 📁 Project Structure

```
Real_state_project/
│
├── inmuebles_bogota.xlsx          # Input dataset (Bogotá real estate data)
├── requirements.txt               # Python dependencies
│
├── agent.md                       # Architecture and project documentation
├── agent.py                       # Main orchestrator agent (entry point)
│
├── data_preparation_skill.py      # Data wrangling and ETL skill
├── eda_skill.py                   # Exploratory Data Analysis skill
├── ml_modeling_skill.py           # Machine Learning modeling skill
│
└── analysis_results/              # Output directory (created at runtime)
    ├── prepared_data.csv          # Clean dataset after wrangling
    ├── correlation_matrix.png     # Feature correlation heatmap
    ├── numeric_distributions.png  # Histograms for numeric features
    ├── categorical_distributions.png  # Bar charts for categorical features
    ├── eda_report.txt             # Statistical analysis report
    ├── model_report.txt           # ML model comparison and performance
    └── best_model.pkl             # Serialized best-performing model
```

---

## 🔄 Workflow Overview

### Stage 1: Data Preparation (`DataPreparationSkill`)

- **Input**: `inmuebles_bogota.xlsx`
- **Process**:
  - Load dataset and analyze quality
  - Handle missing values (mean/median imputation)
  - Remove duplicate records
  - Detect and cap outliers (IQR method)
  - Standardize data types
  - Normalize text columns
- **Output**: `prepared_data.csv` + quality report

### Stage 2: Exploratory Analysis (`EDASkill`)

- **Input**: `prepared_data.csv` (clean DataFrame)
- **Process**:
  - Generate descriptive statistics
  - Analyze distributions (skewness, kurtosis)
  - Analyze categorical features
  - Create correlation matrix
  - Visualize distributions
  - Identify key insights
- **Output**: Visualizations (PNG) + `eda_report.txt`

### Stage 3: Machine Learning (`MLModelingSkill`)

- **Input**: `prepared_data.csv` (clean DataFrame)
- **Process**:
  - Prepare features and target variable
  - Encode categorical variables
  - Split data (80% train, 20% test)
  - Scale features with StandardScaler
  - Train 5 regression models:
    1. Linear Regression
    2. Ridge Regression
    3. Lasso Regression
    4. Random Forest
    5. Gradient Boosting
  - Evaluate and compare models
  - Select best model by R² score
- **Output**: `best_model.pkl` + `model_report.txt`

---

## ▶️ Execution

### 1. Install Dependencies

```bash
python setup_checker.py
```

**Or manually:**

```bash
pip install -r requirements.txt
```

The `setup_checker.py` script will validate all dependencies and install missing packages automatically.

### 2. Run the Pipeline

```bash
python agent.py
```

The agent will automatically check dependencies before running.

### 3. Configure (Optional)

Edit the `main()` function in `agent.py`:

```python
DATA_FILE = "inmuebles_bogota.xlsx"
TARGET_COLUMN = None  # Auto-detect price column or specify manually
```

---

## 📊 Expected Outputs

### Data Quality Report

- Total records before/after cleaning
- Missing values count by column
- Duplicate records removed
- Outliers detected and handled
- Data type corrections

### EDA Visualizations

1. **Correlation Matrix**: Heatmap of feature relationships
2. **Numeric Distributions**: Histograms showing data spread
3. **Categorical Distributions**: Bar charts for categorical features

### Model Performance Metrics

- **MSE**: Mean Squared Error
- **RMSE**: Root Mean Squared Error (interpretable in price units)
- **MAE**: Mean Absolute Error
- **R² Score**: Proportion of variance explained (0-1, higher is better)

**Example Output:**

```
Linear Regression - RMSE: 125,000,000.00, R2: 0.7832
Ridge Regression - RMSE: 124,500,000.00, R2: 0.7845
Lasso Regression - RMSE: 126,000,000.00, R2: 0.7810
Random Forest - RMSE: 95,000,000.00, R2: 0.8721
Gradient Boosting - RMSE: 92,000,000.00, R2: 0.8834  ✓ BEST

Best Model: Gradient Boosting (R2: 0.8834)
```

---

## 🔍 Data Wrangling Recommendations

### Identified Issues

1. **Missing Values**: Impute numerics with mean, categoricals with mode
2. **Inconsistent Prices**: Standardize currency (COP/USD) and format
3. **Text Variations**: Normalize neighborhood names and amenities
4. **Outliers**: Use IQR method for numeric features
5. **Duplicate Listings**: Remove exact duplicates or fuzzy matches

### Enrichment Opportunities

- Add geospatial features (latitude/longitude coordinates)
- Include neighborhood socioeconomic indices
- Calculate price per unit area (price/m²)
- Create price quartiles for market segmentation
- Add property age and depreciation factors
- Incorporate market trend indicators

---

## 📈 EDA Key Questions

1. **Distribution Analysis**: Are prices normally distributed or skewed?
2. **Market Segmentation**: How many distinct price tiers exist?
3. **Location Premium**: Which neighborhoods command highest prices?
4. **Feature Importance**: What factors most influence price?
5. **Data Quality**: Which features have problematic missing values?
6. **Outliers**: Are there suspiciously priced listings?

---

## 🤖 Machine Learning Strategy

### Regression vs. Classification

- **Selected**: Regression (predicting continuous price values)
- **Why**: Real estate prices are numeric, not categorical labels

### Model Selection Rationale

1. **Linear Regression**: Baseline for interpretability
2. **Ridge/Lasso**: Add regularization and feature selection
3. **Random Forest**: Capture non-linear interactions
4. **Gradient Boosting**: State-of-the-art for tabular data

### Why Not Other Models?

- ❌ Classification models: Price is continuous
- ❌ Neural Networks: Overkill for tabular data, less interpretable
- ❌ Time Series: No temporal aspect in static listings

---

## 📚 Skills Module Architecture

Each skill is designed as a standalone Python class:

```python
class DataPreparationSkill:
    def load_data() → DataFrame
    def analyze_data_quality() → Report
    def handle_missing_values() → DataFrame
    def remove_duplicates() → DataFrame
    def handle_outliers() → DataFrame
    def execute_pipeline() → (DataFrame, Report)

class EDASkill:
    def generate_descriptive_statistics() → Dict
    def analyze_distributions() → Dict
    def visualize_correlations() → PNG
    def visualize_distributions() → PNG
    def execute_pipeline() → Insights

class MLModelingSkill:
    def prepare_features() → (X, y)
    def train_linear_regression() → Metrics
    def train_random_forest() → Metrics
    def train_gradient_boosting() → Metrics
    def compare_models() → BestModel
    def execute_pipeline() → Results
```

---

## 🚀 Next Steps

1. ✅ Run pipeline: `python agent.py`
2. 📊 Review generated visualizations in `analysis_results/`
3. 📈 Analyze model performance metrics
4. 🔧 Iterate on feature engineering if needed
5. 💾 Deploy best model for predictions
6. 🎯 Build web API using saved model

---

**Version**: 1.0  
**Language**: English  
**Last Updated**: 2024
