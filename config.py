"""
Grocery Data Analysis - Core Configuration Module

This module contains shared configuration and utilities for the project.
"""

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "Data"
PLOTS_DIR = PROJECT_ROOT / "Plots"
REPORTS_DIR = PROJECT_ROOT / "Reports and Other Files"

# Data files
APRIORI_RULES_FILE = DATA_DIR / "Apriori_rules.csv"
FP_RULES_FILE = DATA_DIR / "FP_rules.csv"
GROCERIES_DATASET_FILE = REPORTS_DIR / "Groceries_dataset.csv"
TRANSACTIONS_FILE = REPORTS_DIR / "transactions.csv"

# Application configuration
APP_TITLE = "Frequent Itemsets Mining and Association Rules"
APP_ICON = "📈"
APP_LAYOUT = "wide"

# Analysis parameters
MIN_SUPPORT = 0.01
MIN_CONFIDENCE = 0.1
DEFAULT_SORT_BY = "support"

# Colors and styling
PRIMARY_COLOR = "#FF6B6B"
SECONDARY_COLOR = "#4ECDC4"
BACKGROUND_COLOR = "#F7F7F7"

# Ensure data directories exist
DATA_DIR.mkdir(exist_ok=True)
PLOTS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)


def get_data_file_path(filename: str) -> Path:
    """Get full path to data file."""
    return DATA_DIR / filename


def get_plot_file_path(filename: str) -> Path:
    """Get full path to plot file."""
    return PLOTS_DIR / filename


def file_exists(filepath: Path) -> bool:
    """Check if file exists."""
    return filepath.exists() and filepath.is_file()
