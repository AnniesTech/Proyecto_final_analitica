# 🤖 Real Estate Data Analysis Orchestrator Agent

This document describes the architecture and pipeline of the orchestrator agent designed to perform comprehensive ETL, exploratory analysis, and machine learning modeling on Bogotá real estate data.

---

## 1. System Architecture

The system follows an **Orchestrator Agent with Distributed Skills** pattern, where responsibilities are clearly separated across specialized modules:

### 1.1 Orchestrator Agent (`agent.py`)

The main orchestration component that coordinates the workflow. It does NOT contain analytical logic, but instead invokes skills in a logical sequence:

1. **Data Preparation**: Invokes `DataPreparationSkill`
2. **Analysis**: Invokes `EDASkill`
3. **Modeling**: Invokes `MLModelingSkill`

### 1.2 Distributed Skills

Each skill is a specialized, independent module:

- **DataPreparationSkill** (`data_preparation_skill.py`):
  - Loads the Excel dataset
  - Handles missing values with mean/median imputation
  - Removes duplicate records
  - Detects and caps outliers using IQR method
  - Normalizes data types and text columns
  - Generates data quality reports

- **EDASkill** (`eda_skill.py`):
  - Generates comprehensive descriptive statistics
  - Analyzes data distributions (skewness, kurtosis)
  - Analyzes categorical feature distributions
  - Creates correlation matrix heatmap
  - Visualizes numeric and categorical distributions
  - Identifies key insights and patterns

- **MLModelingSkill** (`ml_modeling_skill.py`):
  - Prepares features for modeling
  - Encodes categorical variables
  - Splits data into training/testing sets
  - Trains multiple regression models:
    - Linear Regression
    - Ridge Regression
    - Lasso Regression
    - Random Forest
    - Gradient Boosting
  - Compares models and selects the best performer
  - Saves the best model for production use

---

## 2. Data Processing Pipeline

The data flows through the system as follows:

```
inmuebles_bogota.xlsx
    ↓
[DataPreparationSkill]
    ↓ (ETL, Wrangling, Cleaning)
    ↓
prepared_data.csv (Clean DataFrame)
    ↓
[EDASkill]
    ↓ (Analysis, Visualization, Insights)
    ↓
Visualizations (PNG) + Reports (TXT)
    ↓
[MLModelingSkill]
    ↓ (Feature Engineering, Training, Evaluation)
    ↓
Best Model (PKL) + Predictions
```

---

## 3. Analytical Outputs

### 3.1 Data Preparation Phase

**Delivered Outputs:**

- Clean, standardized dataset ready for analysis
- Data quality report with statistics on:
  - Missing values handled
  - Duplicates removed
  - Outliers detected and managed
  - Data type corrections
  - Text normalization

**Quality Checks:**

- Missing value analysis and treatment
- Duplicate record identification
- Outlier detection using IQR method (1.5 × IQR)
- Data type validation
- Text standardization (lowercase, whitespace removal)

### 3.2 Exploratory Data Analysis Phase

**Delivered Outputs:**

- `correlation_matrix.png`: Heatmap showing relationships between numeric features
- `numeric_distributions.png`: Histograms for all numeric variables
- `categorical_distributions.png`: Bar charts for all categorical variables
- `eda_report.txt`: Comprehensive statistical summary

**Analysis Components:**

- Descriptive statistics (mean, median, std, min, max)
- Distribution analysis (skewness, kurtosis)
- Correlation analysis between all numeric features
- Categorical feature value distribution
- Data quality metrics (missing values percentage)
- Key findings and anomalies

### 3.3 Machine Learning Modeling Phase

**Delivered Outputs:**

- `best_model.pkl`: Serialized best-performing model
- `model_report.txt`: Model comparison and performance metrics
- **Training metrics:**
  - Train/test split: 80/20
  - Feature scaling: StandardScaler
  - Models compared: 5 regression algorithms

**Model Performance Metrics:**

- **MSE (Mean Squared Error)**: Measures average squared prediction error
- **RMSE (Root Mean Squared Error)**: Square root of MSE, interpretable in original units
- **MAE (Mean Absolute Error)**: Average absolute deviation between predictions and actuals
- **R² Score**: Proportion of variance explained by the model (0-1, higher is better)

**Model Selection Logic:**

1. Train all 5 regression models
2. Evaluate on test set
3. Compare R² scores
4. Select model with highest R² (best variance explanation)
5. Save for production deployment

---

## 4. Recommended Data Wrangling Processes

For real estate data with missing and inconsistent values:

### 4.1 Missing Values Treatment

- **Numeric columns**: Impute with mean or median
- **Categorical columns**: Impute with mode or 'Unknown'
- **High-missingness features** (>30%): Consider removal or specialized imputation

### 4.2 Inconsistency Resolution

- **Currency/Price columns**: Standardize to single currency and numeric format
- **Date formats**: Convert to ISO 8601 standard
- **Categorical text**: Lowercase, trim whitespace, standardize spellings
- **Location data**: Validate against known neighborhood lists

### 4.3 Outlier Handling

- **Numeric features**: Apply IQR method (1.5 × IQR)
  - Lower bound: Q1 - 1.5 × IQR
  - Upper bound: Q3 + 1.5 × IQR
  - Cap rather than remove (preserves data)
- **Price anomalies**: Cross-validate with area metrics (price/m²)

### 4.4 Feature Engineering

- **Price per unit area**: price / area (M²)
- **Price quartiles**: Segment prices into affordable/mid/premium/luxury
- **Age of property**: Year - construction_year
- **Neighborhood encoding**: Map locations to index

---

## 5. Recommended EDA Approaches

### 5.1 Univariate Analysis

- Distribution of property prices (skewness indicates market concentration)
- Distribution of property sizes (affects affordability)
- Age distribution (newer vs. established properties)
- Neighborhood concentration (geographic patterns)

### 5.2 Bivariate Analysis

- Price vs. Area (should show positive correlation)
- Price vs. Bedrooms/Bathrooms (utility factors)
- Price vs. Age (depreciation/appreciation patterns)
- Price vs. Neighborhood (location premium)

### 5.3 Multivariate Analysis

- Correlation between all numeric features
- Feature interactions (e.g., area × location × age)
- Clustering to identify market segments

### 5.4 Key Metrics to Identify

- **Market concentration**: % of properties in top 3 neighborhoods
- **Price variance**: Coefficient of variation (std/mean) by neighborhood
- **Feature correlations**: Which factors most influence price
- **Data quality**: % missing values by feature

---

## 6. Recommended Machine Learning Models

### Why Regression (not Classification)?

We're predicting **continuous price values**, not categorical labels. Regression models are optimal.

### Model Recommendations by Use Case

| Model                 | Best For                                    | Trade-offs                         |
| --------------------- | ------------------------------------------- | ---------------------------------- |
| **Linear Regression** | Baseline, interpretability                  | Poor with non-linear patterns      |
| **Ridge/Lasso**       | Feature importance, regularization          | Limited to linear relationships    |
| **Random Forest**     | Interaction capture, robustness             | Less interpretable                 |
| **Gradient Boosting** | Maximum accuracy, handling complex patterns | Prone to overfitting, needs tuning |

### Recommended Selection Strategy

1. **Start with Linear Regression**: Establish baseline R² score
2. **Train ensemble methods**: Random Forest and Gradient Boosting
3. **Compare on test set**: Select highest R² with acceptable generalization
4. **Validate with cross-validation**: 5-fold CV to ensure stability

### Why Not These Models?

- **Classification models** (Logistic, SVM): Price is continuous, not categorical
- **Neural Networks**: Overkill for real estate, less interpretable than ensembles
- **Time Series models**: Only applicable if temporal trends are critical

---

## 7. Expected Insights from Bogotá Real Estate Data

Based on typical Colombian real estate markets:

### Potential Findings

1. **Market Segmentation**: 3-4 clear price segments (affordable/mid/premium/luxury)
2. **Location Premium**: Neighborhoods like Rosario, Usaquén command 40-60% price premiums
3. **Size Correlation**: Strong positive correlation between area and price (r > 0.7)
4. **Age Factor**: Newer properties typically 15-25% more expensive
5. **Missing Data**: High missingness in owner info, some amenities data incomplete
6. **Outliers**: Some ultra-luxury properties or suspiciously low prices

### Typical Data Quality Issues

- Price inconsistencies (USD vs COP, undeclared improvements)
- Missing neighborhood codes or coordinates
- Incomplete amenity lists
- Date format variations
- Duplicate listings under different names

---

## 8. Execution Instructions

### Installation

```bash
pip install -r requirements.txt
```

### Running the Pipeline

```bash
python agent.py
```

### Configuration

Edit `agent.py` main function:

```python
DATA_FILE = "inmuebles_bogota.xlsx"
TARGET_COLUMN = None  # Auto-detect or specify "precio" / "price"
```

### Output Files

All results saved to `analysis_results/`:

- `prepared_data.csv`: Clean dataset
- `correlation_matrix.png`: Feature correlations
- `numeric_distributions.png`: Numeric distributions
- `categorical_distributions.png`: Categorical distributions
- `eda_report.txt`: Statistical summary
- `model_report.txt`: Model performance comparison
- `best_model.pkl`: Production-ready model

---

## 9. Requirements

- Python 3.8+
- pandas: Data manipulation
- numpy: Numerical computing
- matplotlib, seaborn: Visualization
- scikit-learn: Machine learning

See `requirements.txt` for full dependency list.

---

## 10. Architecture Rationale

### Why Orchestrator Pattern?

✓ **Separation of Concerns**: Each skill has a single responsibility  
✓ **Reusability**: Skills can be used independently in other projects  
✓ **Testability**: Each component can be tested in isolation  
✓ **Maintainability**: Changes to one skill don't break others  
✓ **Scalability**: Easy to add new skills or stages

### Why These Specific Algorithms?

✓ **Linear/Ridge/Lasso**: Fast baselines, interpretable, good for feature importance  
✓ **Random Forest**: Handles non-linearity, no scaling required, robust  
✓ **Gradient Boosting**: State-of-art for tabular data, sequential error correction  
✓ **Comparison approach**: Prevents model bias, validates robustness

---

**Document Version**: 1.0  
**Last Updated**: 2024  
**Language**: English
