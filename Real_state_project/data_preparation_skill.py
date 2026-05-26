"""
Data Preparation Skill for Real Estate Data ETL Process

This skill handles:
- Loading the dataset
- Data cleaning (missing values, duplicates, outliers)
- Data type corrections
- Feature engineering
- Data enrichment
"""

import pandas as pd
import numpy as np
import logging
from typing import Tuple, Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataPreparationSkill:
    """Handles data loading, cleaning, and preparation for real estate analysis."""
    
    def __init__(self, file_path: str):
        """Initialize the skill with the dataset path."""
        self.file_path = file_path
        self.df = None
        self.df_cleaned = None
        self.data_quality_report = {}
    
    def load_data(self) -> pd.DataFrame:
        """Load the dataset from Excel file."""
        try:
            logger.info(f"Loading data from {self.file_path}")
            self.df = pd.read_excel(self.file_path)
            logger.info(f"Dataset loaded successfully. Shape: {self.df.shape}")
            return self.df
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise
    
    def analyze_data_quality(self) -> Dict[str, Any]:
        """Analyze and report data quality issues."""
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        report = {
            "total_rows": len(self.df),
            "total_columns": len(self.df.columns),
            "missing_values": self.df.isnull().sum().to_dict(),
            "duplicate_rows": self.df.duplicated().sum(),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "numeric_stats": self.df.describe().to_dict(),
            "categorical_info": {}
        }
        
        # Analyze categorical columns
        for col in self.df.select_dtypes(include=['object']).columns:
            report["categorical_info"][col] = {
                "unique_values": self.df[col].nunique(),
                "top_values": self.df[col].value_counts().head(5).to_dict()
            }
        
        self.data_quality_report = report
        logger.info(f"Data quality analysis complete. Missing values:\n{report['missing_values']}")
        return report
    
    def handle_missing_values(self, strategy: str = "mean") -> pd.DataFrame:
        """Handle missing values in the dataset."""
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        logger.info(f"Handling missing values with strategy: {strategy}")
        self.df_cleaned = self.df.copy()
        
        # For numeric columns: fill with mean/median
        numeric_cols = self.df_cleaned.select_dtypes(include=[np.number]).columns
        if strategy == "mean":
            for col in numeric_cols:
                self.df_cleaned[col].fillna(self.df_cleaned[col].mean(), inplace=True)
        elif strategy == "median":
            for col in numeric_cols:
                self.df_cleaned[col].fillna(self.df_cleaned[col].median(), inplace=True)
        
        # For categorical columns: fill with mode or 'Unknown'
        categorical_cols = self.df_cleaned.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            self.df_cleaned[col].fillna(self.df_cleaned[col].mode()[0] if len(self.df_cleaned[col].mode()) > 0 else 'Unknown', inplace=True)
        
        logger.info("Missing values handled successfully")
        return self.df_cleaned
    
    def remove_duplicates(self) -> pd.DataFrame:
        """Remove duplicate rows."""
        if self.df_cleaned is None:
            self.df_cleaned = self.df.copy()
        
        logger.info(f"Removing duplicates. Before: {len(self.df_cleaned)} rows")
        self.df_cleaned = self.df_cleaned.drop_duplicates()
        logger.info(f"After: {len(self.df_cleaned)} rows")
        return self.df_cleaned
    
    def handle_outliers(self, method: str = "iqr") -> pd.DataFrame:
        """Handle outliers in numeric columns."""
        if self.df_cleaned is None:
            self.df_cleaned = self.df.copy()
        
        logger.info(f"Handling outliers using {method} method")
        numeric_cols = self.df_cleaned.select_dtypes(include=[np.number]).columns
        
        if method == "iqr":
            for col in numeric_cols:
                Q1 = self.df_cleaned[col].quantile(0.25)
                Q3 = self.df_cleaned[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                # Cap outliers instead of removing
                self.df_cleaned[col] = self.df_cleaned[col].clip(lower_bound, upper_bound)
        
        logger.info("Outliers handled successfully")
        return self.df_cleaned
    
    def correct_data_types(self) -> pd.DataFrame:
        """Correct and standardize data types."""
        if self.df_cleaned is None:
            self.df_cleaned = self.df.copy()
        
        logger.info("Correcting data types")
        # Add custom logic based on column names/content
        for col in self.df_cleaned.columns:
            # Example: if column name contains price/cost/value, ensure numeric
            if any(keyword in col.lower() for keyword in ['precio', 'price', 'cost', 'valor']):
                self.df_cleaned[col] = pd.to_numeric(self.df_cleaned[col], errors='coerce')
            # Example: if column name contains area/size, ensure numeric
            elif any(keyword in col.lower() for keyword in ['area', 'size', 'superficie']):
                self.df_cleaned[col] = pd.to_numeric(self.df_cleaned[col], errors='coerce')
        
        logger.info("Data types corrected")
        return self.df_cleaned
    
    def normalize_text_columns(self) -> pd.DataFrame:
        """Normalize text columns (lowercase, strip whitespace)."""
        if self.df_cleaned is None:
            self.df_cleaned = self.df.copy()
        
        logger.info("Normalizing text columns")
        text_cols = self.df_cleaned.select_dtypes(include=['object']).columns
        for col in text_cols:
            self.df_cleaned[col] = self.df_cleaned[col].str.strip().str.lower()
        
        logger.info("Text columns normalized")
        return self.df_cleaned
    
    def execute_pipeline(self) -> Tuple[pd.DataFrame, Dict[str, Any]]:
        """Execute the complete data preparation pipeline."""
        logger.info("=" * 50)
        logger.info("Starting Data Preparation Pipeline")
        logger.info("=" * 50)
        
        self.load_data()
        quality_report = self.analyze_data_quality()
        self.handle_missing_values(strategy="mean")
        self.remove_duplicates()
        self.handle_outliers(method="iqr")
        self.correct_data_types()
        self.normalize_text_columns()
        
        logger.info("=" * 50)
        logger.info("Data Preparation Pipeline Complete")
        logger.info("=" * 50)
        
        return self.df_cleaned, quality_report
    
    def save_prepared_data(self, output_path: str = "analysis_results/prepared_data.csv") -> None:
        """Save the prepared dataset."""
        if self.df_cleaned is None:
            raise ValueError("No cleaned data available. Run execute_pipeline() first.")
        
        self.df_cleaned.to_csv(output_path, index=False)
        logger.info(f"Prepared data saved to {output_path}")
