"""
Machine Learning Modeling Skill for Real Estate Price Prediction

This skill handles:
- Feature engineering and selection
- Model training (regression for price prediction)
- Model evaluation and comparison
- Hyperparameter tuning
- Model persistence and prediction
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, Any, Tuple
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MLModelingSkill:
    """Handles machine learning model training and evaluation."""
    
    def __init__(self, df: pd.DataFrame, target_column: str = None):
        """Initialize the skill with prepared dataset."""
        self.df = df
        self.target_column = target_column
        self.X = None
        self.y = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = StandardScaler()
        self.models = {}
        self.best_model = None
        self.model_performance = {}
        self.output_dir = "analysis_results"
        self._create_output_dir()
    
    def _create_output_dir(self) -> None:
        """Create output directory for models."""
        os.makedirs(self.output_dir, exist_ok=True)
        logger.info(f"Output directory: {self.output_dir}")
    
    def identify_target_column(self) -> str:
        """Identify the target column for regression."""
        if self.target_column:
            return self.target_column
        
        logger.info("Attempting to identify target column...")
        
        # Look for price-related columns
        price_keywords = ['precio', 'price', 'valor', 'costo', 'cost', 'valor_total', 'total_price']
        for keyword in price_keywords:
            matching_cols = [col for col in self.df.columns if keyword.lower() in col.lower()]
            if matching_cols:
                self.target_column = matching_cols[0]
                logger.info(f"Target column identified: {self.target_column}")
                return self.target_column
        
        # If no price column found, raise error
        raise ValueError("No target column found. Please specify target_column or add a price column.")
    
    def prepare_features(self) -> Tuple[pd.DataFrame, pd.Series]:
        """Prepare features and target for modeling."""
        logger.info("Preparing features and target...")
        
        if not self.target_column:
            self.identify_target_column()
        
        # Separate features and target
        self.y = self.df[self.target_column].copy()
        self.X = self.df.drop(columns=[self.target_column]).copy()
        
        # Encode categorical variables
        categorical_cols = self.X.select_dtypes(include=['object']).columns
        label_encoders = {}
        
        for col in categorical_cols:
            le = LabelEncoder()
            self.X[col] = le.fit_transform(self.X[col].astype(str))
            label_encoders[col] = le
        
        # Handle any remaining missing values
        self.X = self.X.fillna(self.X.mean())
        
        logger.info(f"Features shape: {self.X.shape}, Target shape: {self.y.shape}")
        return self.X, self.y
    
    def split_data(self, test_size: float = 0.2, random_state: int = 42) -> None:
        """Split data into training and testing sets."""
        logger.info(f"Splitting data: {test_size*100}% test size")
        
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=test_size, random_state=random_state
        )
        
        # Scale features
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)
        
        logger.info(f"Training set size: {len(self.X_train)}, Test set size: {len(self.X_test)}")
    
    def train_linear_regression(self) -> Dict[str, Any]:
        """Train linear regression model."""
        logger.info("Training Linear Regression model...")
        
        model = LinearRegression()
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        performance = self._evaluate_model(y_pred, "Linear Regression")
        
        self.models["Linear Regression"] = model
        self.model_performance["Linear Regression"] = performance
        
        return performance
    
    def train_ridge_regression(self, alpha: float = 1.0) -> Dict[str, Any]:
        """Train Ridge regression model."""
        logger.info(f"Training Ridge Regression model (alpha={alpha})...")
        
        model = Ridge(alpha=alpha)
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        performance = self._evaluate_model(y_pred, "Ridge Regression")
        
        self.models["Ridge Regression"] = model
        self.model_performance["Ridge Regression"] = performance
        
        return performance
    
    def train_lasso_regression(self, alpha: float = 1.0) -> Dict[str, Any]:
        """Train Lasso regression model."""
        logger.info(f"Training Lasso Regression model (alpha={alpha})...")
        
        model = Lasso(alpha=alpha)
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        performance = self._evaluate_model(y_pred, "Lasso Regression")
        
        self.models["Lasso Regression"] = model
        self.model_performance["Lasso Regression"] = performance
        
        return performance
    
    def train_random_forest(self, n_estimators: int = 100, max_depth: int = None) -> Dict[str, Any]:
        """Train Random Forest model."""
        logger.info(f"Training Random Forest model (n_estimators={n_estimators})...")
        
        model = RandomForestRegressor(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        performance = self._evaluate_model(y_pred, "Random Forest")
        
        self.models["Random Forest"] = model
        self.model_performance["Random Forest"] = performance
        
        return performance
    
    def train_gradient_boosting(self, n_estimators: int = 100, learning_rate: float = 0.1) -> Dict[str, Any]:
        """Train Gradient Boosting model."""
        logger.info(f"Training Gradient Boosting model (n_estimators={n_estimators})...")
        
        model = GradientBoostingRegressor(n_estimators=n_estimators, learning_rate=learning_rate, random_state=42)
        model.fit(self.X_train, self.y_train)
        
        y_pred = model.predict(self.X_test)
        performance = self._evaluate_model(y_pred, "Gradient Boosting")
        
        self.models["Gradient Boosting"] = model
        self.model_performance["Gradient Boosting"] = performance
        
        return performance
    
    def _evaluate_model(self, y_pred: np.ndarray, model_name: str) -> Dict[str, float]:
        """Evaluate model performance."""
        mse = mean_squared_error(self.y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(self.y_test, y_pred)
        r2 = r2_score(self.y_test, y_pred)
        
        performance = {
            "MSE": float(mse),
            "RMSE": float(rmse),
            "MAE": float(mae),
            "R2": float(r2)
        }
        
        logger.info(f"{model_name} - RMSE: {rmse:.4f}, R2: {r2:.4f}")
        return performance
    
    def compare_models(self) -> Dict[str, Dict[str, float]]:
        """Compare all trained models."""
        logger.info("Comparing all models...")
        
        comparison = {}
        for model_name, metrics in self.model_performance.items():
            comparison[model_name] = metrics
        
        # Find best model by R2 score
        best_model_name = max(comparison, key=lambda x: comparison[x]["R2"])
        self.best_model = {
            "name": best_model_name,
            "model": self.models[best_model_name],
            "performance": comparison[best_model_name]
        }
        
        logger.info(f"Best model: {best_model_name} (R2: {self.best_model['performance']['R2']:.4f})")
        return comparison
    
    def execute_pipeline(self) -> Dict[str, Any]:
        """Execute the complete ML modeling pipeline."""
        logger.info("=" * 50)
        logger.info("Starting ML Modeling Pipeline")
        logger.info("=" * 50)
        
        # Prepare data
        self.prepare_features()
        self.split_data()
        
        # Train multiple models
        self.train_linear_regression()
        self.train_ridge_regression()
        self.train_lasso_regression()
        self.train_random_forest()
        self.train_gradient_boosting()
        
        # Compare models
        comparison = self.compare_models()
        
        logger.info("=" * 50)
        logger.info("ML Modeling Pipeline Complete")
        logger.info("=" * 50)
        
        return {
            "model_comparison": comparison,
            "best_model": self.best_model
        }
    
    def save_best_model(self, output_path: str = None) -> str:
        """Save the best model to disk."""
        if not self.best_model:
            raise ValueError("No best model selected. Run execute_pipeline() first.")
        
        if output_path is None:
            output_path = f"{self.output_dir}/best_model.pkl"
        
        with open(output_path, 'wb') as f:
            pickle.dump(self.best_model['model'], f)
        
        logger.info(f"Best model saved: {output_path}")
        return output_path
    
    def generate_model_report(self, output_path: str = "analysis_results/model_report.txt") -> None:
        """Generate a comprehensive model report."""
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("MACHINE LEARNING MODEL REPORT - REAL ESTATE PRICE PREDICTION\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("DATASET INFORMATION\n")
            f.write("-" * 80 + "\n")
            f.write(f"Total Records: {len(self.df)}\n")
            f.write(f"Training Records: {len(self.X_train)}\n")
            f.write(f"Testing Records: {len(self.X_test)}\n")
            f.write(f"Number of Features: {self.X.shape[1]}\n")
            f.write(f"Target Variable: {self.target_column}\n\n")
            
            f.write("MODEL COMPARISON\n")
            f.write("-" * 80 + "\n")
            for model_name, metrics in self.model_performance.items():
                f.write(f"\n{model_name}:\n")
                for metric, value in metrics.items():
                    f.write(f"  {metric}: {value:.4f}\n")
            
            f.write(f"\n\nBEST MODEL: {self.best_model['name']}\n")
            f.write("-" * 80 + "\n")
            for metric, value in self.best_model['performance'].items():
                f.write(f"  {metric}: {value:.4f}\n")
        
        logger.info(f"Model report saved: {output_path}")
