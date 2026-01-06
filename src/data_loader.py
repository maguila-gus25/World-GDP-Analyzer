"""
Data Loading Module
Handles loading of GDP data and metadata files
"""

import pandas as pd
import os


def get_data_path(filename):
    """
    Get the full path to a data file.
    
    This function handles path resolution to ensure data files can be found
    whether running from project root or from within subdirectories.
    
    Args:
        filename (str): Name of the data file
        
    Returns:
        str: Full path to the data file
    """
    # Get the directory where this script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up one level to project root, then into data directory
    project_root = os.path.dirname(current_dir)
    return os.path.join(project_root, 'data', filename)


def load_gdp_data():
    """
    Load the main GDP growth data CSV file.
    
    The CSV file has a header structure where:
    - Row 0: Data Source
    - Row 1: Empty
    - Row 2: Last Updated Date
    - Row 3: Empty
    - Row 4: Column headers (Country Name, Country Code, Indicator Name, Indicator Code, then years)
    - Row 5+: Data rows
    
    Returns:
        pd.DataFrame: GDP data with countries as rows and years as columns
    """
    filepath = get_data_path('API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv')
    
    # Skip first 4 rows to get to the actual data
    # The header is in row 4 (0-indexed), so we use skiprows=4 and header=0
    df = pd.read_csv(filepath, skiprows=4)
    
    return df


def load_country_metadata():
    """
    Load country metadata (region, income group, special notes).
    
    This metadata helps us categorize and analyze countries by:
    - Geographic region
    - Income level (Low, Lower middle, Upper middle, High)
    - Special notes about data quality or methodology
    
    Returns:
        pd.DataFrame: Country metadata with Country Code as key
    """
    filepath = get_data_path('Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv')
    df = pd.read_csv(filepath)
    
    return df


def load_indicator_metadata():
    """
    Load indicator metadata (description of what GDP growth means).
    
    This provides context about what the indicator measures and its source.
    
    Returns:
        pd.DataFrame: Indicator metadata
    """
    filepath = get_data_path('Metadata_Indicator_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv')
    df = pd.read_csv(filepath)
    
    return df


def get_indicator_description():
    """
    Get a human-readable description of the GDP growth indicator.
    
    Returns:
        str: Description of the indicator
    """
    metadata = load_indicator_metadata()
    if not metadata.empty and 'INDICATOR_NAME' in metadata.columns:
        return metadata.iloc[0]['INDICATOR_NAME']
    return "GDP growth (annual %)"


if __name__ == "__main__":
    # Test the data loading functions
    print("Loading GDP data...")
    gdp_df = load_gdp_data()
    print(f"GDP data shape: {gdp_df.shape}")
    print(f"Columns: {list(gdp_df.columns[:10])}...")
    
    print("\nLoading country metadata...")
    country_meta = load_country_metadata()
    print(f"Country metadata shape: {country_meta.shape}")
    print(f"Columns: {list(country_meta.columns)}")
    
    print("\nLoading indicator metadata...")
    indicator_meta = load_indicator_metadata()
    print(f"Indicator metadata shape: {indicator_meta.shape}")

