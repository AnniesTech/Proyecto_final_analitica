"""
Orchestrator Agent for Real Estate ETL Pipeline

This is the main orchestrator that coordinates:
- Data Preparation (ETL and Data Wrangling)
- Exploratory Data Analysis (EDA)
- Machine Learning Modeling

The agent delegates to specialized skills based on the pipeline stage.
"""

import logging
import sys
from pathlib import Path
from typing import Dict

# Import skills
from data_preparation_skill import DataPreparationSkill
from eda_skill import EDASkill
from ml_modeling_skill import MLModelingSkill

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def check_dependencies() -> bool:
    """Check if all required dependencies are installed."""
    logger.info("Checking dependencies...")
    
    required_packages = {
        'pandas': 'pandas',
        'numpy': 'numpy',
        'sklearn': 'scikit-learn',
        'matplotlib': 'matplotlib',
        'seaborn': 'seaborn',
        'openpyxl': 'openpyxl',
    }
    
    missing = []
    
    for import_name, package_name in required_packages.items():
        try:
            __import__(import_name)
            logger.info(f"  ✓ {package_name}")
        except ImportError:
            missing.append(package_name)
            logger.error(f"  ✗ {package_name} NOT FOUND")
    
    if missing:
        logger.error("\n" + "="*70)
        logger.error("MISSING DEPENDENCIES DETECTED")
        logger.error("="*70)
        logger.error(f"\nMissing packages: {', '.join(missing)}\n")
        logger.error("To install all dependencies, run:")
        logger.error("  python setup_checker.py")
        logger.error("  or")
        logger.error("  pip install -r requirements.txt\n")
        logger.error("="*70 + "\n")
        return False
    
    logger.info("\n✓ All dependencies are installed and ready!\n")
    return True


class RealEstateOrchestratorAgent:
    """Orchestrator agent that manages the complete ETL and analysis pipeline."""
    
    def __init__(self, data_file: str):
        """Initialize the orchestrator with the data file path."""
        self.data_file = data_file
        self.prepared_data = None
        self.eda_results = None
        self.ml_results = None
    
    def log_stage(self, stage_name: str, message: str = "") -> None:
        """Log the beginning of a pipeline stage."""
        logger.info("\n" + "=" * 80)
        logger.info(f"STAGE: {stage_name}")
        logger.info("=" * 80)
        if message:
            logger.info(message)
    
    def run_data_preparation(self) -> None:
        """Execute the Data Preparation stage."""
        self.log_stage(
            "DATA PREPARATION & WRANGLING",
            "Handling ETL process: loading, cleaning, and preparing data"
        )
        
        try:
            # Initialize the data preparation skill
            prep_skill = DataPreparationSkill(self.data_file)
            
            # Execute the data preparation pipeline
            self.prepared_data, quality_report = prep_skill.execute_pipeline()
            
            # Save the prepared data
            prep_skill.save_prepared_data()
            
            logger.info(f"\n✓ Data Preparation Stage Complete")
            logger.info(f"  - Records processed: {len(self.prepared_data)}")
            logger.info(f"  - Features: {self.prepared_data.shape[1]}")
            logger.info(f"  - Data quality issues resolved: {quality_report}")
            
        except Exception as e:
            logger.error(f"Error in Data Preparation stage: {str(e)}")
            raise
    
    def run_eda(self) -> None:
        """Execute the Exploratory Data Analysis stage."""
        self.log_stage(
            "EXPLORATORY DATA ANALYSIS (EDA)",
            "Analyzing data distributions, correlations, and generating insights"
        )
        
        if self.prepared_data is None:
            raise ValueError("Data preparation stage must run before EDA")
        
        try:
            # Initialize the EDA skill
            eda_skill = EDASkill(self.prepared_data)
            
            # Execute the EDA pipeline
            self.eda_results = eda_skill.execute_pipeline()
            
            # Save the EDA report
            eda_skill.save_report()
            
            logger.info(f"\n✓ EDA Stage Complete")
            logger.info(f"  - Visualizations generated: correlation_matrix.png, numeric_distributions.png, categorical_distributions.png")
            logger.info(f"  - Key insights identified: {len(self.eda_results.get('key_insights', {}).get('key_findings', []))}")
            
        except Exception as e:
            logger.error(f"Error in EDA stage: {str(e)}")
            raise
    
    def run_ml_modeling(self, target_column: str = None) -> None:
        """Execute the Machine Learning Modeling stage."""
        self.log_stage(
            "MACHINE LEARNING MODELING",
            "Training and comparing multiple regression models for price prediction"
        )
        
        if self.prepared_data is None:
            raise ValueError("Data preparation stage must run before ML modeling")
        
        try:
            # Initialize the ML modeling skill
            ml_skill = MLModelingSkill(self.prepared_data, target_column=target_column)
            
            # Execute the ML pipeline
            self.ml_results = ml_skill.execute_pipeline()
            
            # Save the best model
            ml_skill.save_best_model()
            
            # Generate model report
            ml_skill.generate_model_report()
            
            logger.info(f"\n✓ ML Modeling Stage Complete")
            logger.info(f"  - Best Model: {self.ml_results['best_model']['name']}")
            logger.info(f"  - R² Score: {self.ml_results['best_model']['performance']['R2']:.4f}")
            logger.info(f"  - RMSE: {self.ml_results['best_model']['performance']['RMSE']:.4f}")
            
        except Exception as e:
            logger.error(f"Error in ML Modeling stage: {str(e)}")
            raise
    
    def execute_full_pipeline(self, target_column: str = None) -> Dict:
        """Execute the complete ETL, EDA, and ML pipeline."""
        logger.info("\n" + "█" * 80)
        logger.info("█ REAL ESTATE DATA ANALYSIS PIPELINE - FULL ORCHESTRATION")
        logger.info("█" * 80)
        
        try:
            # Stage 1: Data Preparation
            self.run_data_preparation()
            
            # Stage 2: Exploratory Data Analysis
            self.run_eda()
            
            # Stage 3: Machine Learning Modeling
            self.run_ml_modeling(target_column=target_column)
            
            logger.info("\n" + "█" * 80)
            logger.info("█ PIPELINE EXECUTION COMPLETED SUCCESSFULLY")
            logger.info("█" * 80)
            logger.info("\nResults Summary:")
            logger.info(f"  ✓ Data prepared: {len(self.prepared_data)} records")
            logger.info(f"  ✓ EDA insights generated: {self.eda_results is not None}")
            logger.info(f"  ✓ ML model trained: {self.ml_results['best_model']['name']}")
            logger.info("\nOutput files in 'analysis_results/' directory:")
            logger.info("  - prepared_data.csv")
            logger.info("  - eda_report.txt")
            logger.info("  - model_report.txt")
            logger.info("  - correlation_matrix.png")
            logger.info("  - numeric_distributions.png")
            logger.info("  - categorical_distributions.png")
            logger.info("  - best_model.pkl")
            
            return {
                "status": "success",
                "prepared_data_shape": self.prepared_data.shape,
                "best_model": self.ml_results['best_model']['name'],
                "best_model_r2": self.ml_results['best_model']['performance']['R2']
            }
            
        except Exception as e:
            logger.error(f"Pipeline execution failed: {str(e)}")
            raise


def main():
    """Main entry point for the orchestrator agent."""
    
    # Check dependencies first
    if not check_dependencies():
        sys.exit(1)
    
    # Configuration
    DATA_FILE = "inmuebles_bogota.xlsx"
    TARGET_COLUMN = None  # Auto-detect or specify column name like "precio" or "price"
    
    try:
        # Initialize the orchestrator agent
        agent = RealEstateOrchestratorAgent(DATA_FILE)
        
        # Execute the full pipeline
        results = agent.execute_full_pipeline(target_column=TARGET_COLUMN)
        
        logger.info(f"\nFinal Results: {results}")
        
    except FileNotFoundError:
        logger.error(f"Data file not found: {DATA_FILE}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
