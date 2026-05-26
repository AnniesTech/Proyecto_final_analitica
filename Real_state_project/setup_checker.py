"""
Setup Checker and Dependency Validator

This script validates all required dependencies before running the pipeline.
Run this before executing agent.py to ensure all libraries are installed.
"""

import sys
import subprocess
from typing import Tuple, List


class DependencyChecker:
    """Check and validate all project dependencies."""
    
    REQUIRED_PACKAGES = {
        'pandas': 'Data manipulation and analysis',
        'numpy': 'Numerical computing',
        'sklearn': 'Machine learning (scikit-learn)',
        'matplotlib': 'Data visualization',
        'seaborn': 'Statistical data visualization',
        'openpyxl': 'Excel file handling',
        'PIL': 'Image processing (Pillow)',
    }
    
    IMPORT_NAMES = {
        'sklearn': 'scikit-learn',
        'PIL': 'Pillow',
    }
    
    def __init__(self):
        """Initialize the dependency checker."""
        self.missing_packages = []
        self.installed_packages = []
    
    def check_imports(self) -> bool:
        """Check if all required packages can be imported."""
        print("\n" + "="*60)
        print("CHECKING DEPENDENCIES")
        print("="*60 + "\n")
        
        for package, description in self.REQUIRED_PACKAGES.items():
            try:
                __import__(package)
                self.installed_packages.append(package)
                status = "✓ INSTALLED"
                print(f"{status:15} {package:15} - {description}")
            except ImportError:
                self.missing_packages.append(package)
                status = "✗ MISSING"
                print(f"{status:15} {package:15} - {description}")
        
        return len(self.missing_packages) == 0
    
    def install_missing_packages(self) -> bool:
        """Attempt to install missing packages."""
        if not self.missing_packages:
            print("\n✓ All dependencies are installed!")
            return True
        
        print(f"\n⚠ Found {len(self.missing_packages)} missing package(s):")
        for pkg in self.missing_packages:
            print(f"  - {pkg}")
        
        print("\n" + "="*60)
        print("INSTALLING MISSING DEPENDENCIES")
        print("="*60 + "\n")
        
        try:
            # Install from requirements.txt
            print("Running: pip install -r requirements.txt")
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "--upgrade"],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode == 0:
                print("\n✓ Dependencies installed successfully!")
                return True
            else:
                print(f"\n✗ Installation failed with error:")
                print(result.stderr)
                return False
                
        except subprocess.TimeoutExpired:
            print("\n✗ Installation timed out. Please try manually:")
            print("  python -m pip install -r requirements.txt")
            return False
        except Exception as e:
            print(f"\n✗ Installation error: {str(e)}")
            print("\nPlease install manually:")
            print("  python -m pip install -r requirements.txt")
            return False
    
    def validate_versions(self) -> bool:
        """Validate that installed package versions are compatible."""
        print("\n" + "="*60)
        print("VALIDATING PACKAGE VERSIONS")
        print("="*60 + "\n")
        
        try:
            import pandas as pd
            print(f"✓ pandas {pd.__version__}")
            
            import numpy as np
            print(f"✓ numpy {np.__version__}")
            
            import sklearn
            print(f"✓ scikit-learn {sklearn.__version__}")
            
            import matplotlib
            print(f"✓ matplotlib {matplotlib.__version__}")
            
            import seaborn as sns
            print(f"✓ seaborn {sns.__version__}")
            
            import openpyxl
            print(f"✓ openpyxl {openpyxl.__version__}")
            
            return True
            
        except Exception as e:
            print(f"✗ Version validation error: {str(e)}")
            return False
    
    def run_full_check(self) -> bool:
        """Run complete dependency check and installation."""
        print("\n" + "█"*60)
        print("█ REAL ESTATE PIPELINE - DEPENDENCY CHECK")
        print("█"*60)
        
        # Step 1: Check imports
        all_installed = self.check_imports()
        
        # Step 2: If missing, attempt to install
        if not all_installed:
            installed = self.install_missing_packages()
            if not installed:
                print("\n" + "="*60)
                print("MANUAL INSTALLATION REQUIRED")
                print("="*60)
                print("\nPlease run:")
                print("  python -m pip install --upgrade pip")
                print("  python -m pip install -r requirements.txt")
                return False
            
            # Re-check after installation
            print("\n" + "-"*60)
            print("RE-CHECKING AFTER INSTALLATION")
            print("-"*60 + "\n")
            self.missing_packages = []
            self.installed_packages = []
            all_installed = self.check_imports()
        
        # Step 3: Validate versions
        if all_installed:
            versions_valid = self.validate_versions()
        else:
            versions_valid = False
        
        # Summary
        print("\n" + "="*60)
        if all_installed and versions_valid:
            print("✓ ALL CHECKS PASSED - READY TO RUN AGENT")
        else:
            print("✗ SOME CHECKS FAILED - PLEASE RESOLVE ERRORS ABOVE")
        print("="*60 + "\n")
        
        return all_installed and versions_valid


def main():
    """Main entry point for dependency check."""
    checker = DependencyChecker()
    success = checker.run_full_check()
    
    if success:
        print("\n🚀 You can now run: python agent.py\n")
        sys.exit(0)
    else:
        print("\n⚠ Please resolve the errors above before running agent.py\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
