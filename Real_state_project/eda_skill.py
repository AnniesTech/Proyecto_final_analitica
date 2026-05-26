"""
Exploratory Data Analysis (EDA) Skill for Real Estate Data

This skill handles:
- Statistical analysis and summaries
- Data distribution visualization
- Correlation analysis
- Feature relationships
- Pattern identification
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import logging
from typing import Dict, Any, Tuple
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EDASkill:
    """Handles exploratory data analysis and visualization."""
    
    def __init__(self, df: pd.DataFrame):
        """Initialize the skill with a prepared dataset."""
        self.df = df
        self.output_dir = "analysis_results"
        self.eda_insights = {}
        self._create_output_dir()
    
    def _create_output_dir(self) -> None:
        """Create output directory for visualizations."""
        os.makedirs(self.output_dir, exist_ok=True)
        logger.info(f"Output directory: {self.output_dir}")
    
    def generate_descriptive_statistics(self) -> Dict[str, Any]:
        """Generate comprehensive descriptive statistics."""
        logger.info("Generating descriptive statistics...")
        
        # Only correlate numeric columns
        numeric_df = self.df.select_dtypes(include=[np.number])
        correlation = numeric_df.corr().to_dict() if len(numeric_df.columns) > 0 else {}
        
        stats = {
            "shape": self.df.shape,
            "columns": list(self.df.columns),
            "data_types": self.df.dtypes.astype(str).to_dict(),
            "missing_percent": (self.df.isnull().sum() / len(self.df) * 100).to_dict(),
            "numeric_summary": numeric_df.describe().to_dict() if len(numeric_df.columns) > 0 else {},
            "correlation": correlation
        }
        
        self.eda_insights["descriptive_stats"] = stats
        logger.info("Descriptive statistics generated")
        return stats
    
    def analyze_distributions(self) -> Dict[str, Any]:
        """Analyze the distribution of key variables."""
        logger.info("Analyzing data distributions...")
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        distribution_info = {}
        
        for col in numeric_cols:
            distribution_info[col] = {
                "skewness": float(self.df[col].skew()),
                "kurtosis": float(self.df[col].kurtosis()),
                "mean": float(self.df[col].mean()),
                "median": float(self.df[col].median()),
                "std": float(self.df[col].std()),
                "min": float(self.df[col].min()),
                "max": float(self.df[col].max()),
            }
        
        self.eda_insights["distributions"] = distribution_info
        logger.info("Distribution analysis complete")
        return distribution_info
    
    def analyze_categorical_features(self) -> Dict[str, Any]:
        """Analyze categorical features."""
        logger.info("Analyzing categorical features...")
        
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        categorical_info = {}
        
        for col in categorical_cols:
            categorical_info[col] = {
                "unique_count": int(self.df[col].nunique()),
                "top_5_values": self.df[col].value_counts().head(5).to_dict(),
                "value_distribution": self.df[col].value_counts().to_dict()
            }
        
        self.eda_insights["categorical_features"] = categorical_info
        logger.info("Categorical analysis complete")
        return categorical_info
    
    def visualize_correlations(self, figsize: Tuple = (12, 10)) -> str:
        """Generate correlation matrix heatmap."""
        logger.info("Creating correlation matrix visualization...")
        
        numeric_df = self.df.select_dtypes(include=[np.number])
        
        if len(numeric_df.columns) < 2:
            logger.warning("Not enough numeric columns for correlation analysis")
            return None
        
        plt.figure(figsize=figsize)
        sns.heatmap(numeric_df.corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0)
        plt.title("Correlation Matrix - Real Estate Data")
        plt.tight_layout()
        
        output_path = f"{self.output_dir}/correlation_matrix.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Correlation visualization saved: {output_path}")
        return output_path
    
    def visualize_numeric_distributions(self, figsize: Tuple = (15, 10)) -> str:
        """Generate distribution plots for numeric columns."""
        logger.info("Creating numeric distributions visualization...")
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) == 0:
            logger.warning("No numeric columns found")
            return None
        
        n_cols = min(len(numeric_cols), 4)
        n_rows = (len(numeric_cols) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=figsize)
        axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
        
        for idx, col in enumerate(numeric_cols):
            axes[idx].hist(self.df[col].dropna(), bins=30, edgecolor='black', alpha=0.7)
            axes[idx].set_title(f"Distribution of {col}")
            axes[idx].set_xlabel(col)
            axes[idx].set_ylabel("Frequency")
        
        # Hide unused subplots
        for idx in range(len(numeric_cols), len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        output_path = f"{self.output_dir}/numeric_distributions.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Distribution visualization saved: {output_path}")
        return output_path
    
    def visualize_categorical_distributions(self, figsize: Tuple = (15, 10)) -> str:
        """Generate distribution plots for categorical columns."""
        logger.info("Creating categorical distributions visualization...")
        
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        if len(categorical_cols) == 0:
            logger.warning("No categorical columns found")
            return None
        
        n_cols = min(len(categorical_cols), 3)
        n_rows = (len(categorical_cols) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=figsize)
        axes = axes.flatten() if len(categorical_cols) > 1 else [axes]
        
        for idx, col in enumerate(categorical_cols):
            self.df[col].value_counts().head(10).plot(kind='bar', ax=axes[idx], edgecolor='black')
            axes[idx].set_title(f"Distribution of {col}")
            axes[idx].set_xlabel(col)
            axes[idx].set_ylabel("Count")
            axes[idx].tick_params(axis='x', rotation=45)
        
        # Hide unused subplots
        for idx in range(len(categorical_cols), len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        output_path = f"{self.output_dir}/categorical_distributions.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        logger.info(f"Categorical distribution visualization saved: {output_path}")
        return output_path
    
    def identify_key_insights(self) -> Dict[str, Any]:
        """Identify and summarize key insights from the data."""
        logger.info("Identifying key insights...")
        
        insights = {
            "data_quality": {
                "total_records": len(self.df),
                "complete_records": len(self.df.dropna()),
                "missing_records_percent": (1 - len(self.df.dropna()) / len(self.df)) * 100
            },
            "key_findings": []
        }
        
        # Numeric insights
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            skew = self.df[col].skew()
            if abs(skew) > 1:
                insights["key_findings"].append(
                    f"Column '{col}' is highly skewed ({skew:.2f}) - may need transformation"
                )
        
        # Categorical insights
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if self.df[col].nunique() < 5:
                insights["key_findings"].append(
                    f"Column '{col}' has low cardinality ({self.df[col].nunique()} unique values)"
                )
        
        self.eda_insights["key_insights"] = insights
        logger.info("Key insights identified")
        return insights
    
    def generate_summary_report(self) -> Dict[str, Any]:
        """Generate a comprehensive EDA summary report."""
        logger.info("Generating comprehensive EDA report...")
        
        report = {
            "dataset_overview": self.generate_descriptive_statistics(),
            "distributions": self.analyze_distributions(),
            "categorical_features": self.analyze_categorical_features(),
            "key_insights": self.identify_key_insights()
        }
        
        self.eda_insights["summary_report"] = report
        return report
    
    def execute_pipeline(self) -> Dict[str, Any]:
        """Execute the complete EDA pipeline."""
        logger.info("=" * 50)
        logger.info("Starting EDA Pipeline")
        logger.info("=" * 50)
        
        self.generate_summary_report()
        self.visualize_correlations()
        self.visualize_numeric_distributions()
        self.visualize_categorical_distributions()
        
        logger.info("=" * 50)
        logger.info("EDA Pipeline Complete")
        logger.info("=" * 50)
        
        return self.eda_insights
    
    def save_report(self, output_path: str = "analysis_results/eda_report.txt") -> None:
        """Save the EDA report to a text file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("EXPLORATORY DATA ANALYSIS REPORT - REAL ESTATE DATA\n")
            f.write("=" * 80 + "\n\n")
            
            for section, content in self.eda_insights.items():
                f.write(f"\n{section.upper()}\n")
                f.write("-" * 80 + "\n")
                f.write(str(content) + "\n")
        
        logger.info(f"EDA report saved to {output_path}")
