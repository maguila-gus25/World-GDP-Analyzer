"""
Data Cleaning Module
Handles data preprocessing, cleaning, and reshaping
"""

import pandas as pd
import numpy as np
from .data_loader import load_gdp_data, load_country_metadata


def clean_gdp_data(gdp_df=None, country_meta_df=None):
    """
    Clean and prepare GDP data for analysis.
    
    This function performs several cleaning operations:
    1. Merges country metadata with GDP data
    2. Handles missing values (empty strings, NaN)
    3. Converts year columns to numeric
    4. Filters out aggregate regions if desired
    5. Reshapes data from wide to long format
    
    Args:
        gdp_df (pd.DataFrame, optional): GDP data. If None, loads from file.
        country_meta_df (pd.DataFrame, optional): Country metadata. If None, loads from file.
        
    Returns:
        pd.DataFrame: Cleaned GDP data in long format (melted)
    """
    # Load data if not provided
    if gdp_df is None:
        gdp_df = load_gdp_data()
    if country_meta_df is None:
        country_meta_df = load_country_metadata()
    
    # Merge with country metadata
    # This adds region, income group, and other metadata to each country
    merged_df = gdp_df.merge(
        country_meta_df,
        on='Country Code',
        how='left'
    )
    
    # Identify year columns (numeric strings from 1960 to 2024)
    # The first 4 columns are: Country Name, Country Code, Indicator Name, Indicator Code
    year_columns = [col for col in merged_df.columns 
                   if col.isdigit() and 1960 <= int(col) <= 2024]
    
    # Convert year columns to numeric, replacing empty strings with NaN
    for year_col in year_columns:
        merged_df[year_col] = pd.to_numeric(
            merged_df[year_col], 
            errors='coerce'
        )
    
    # Reshape from wide to long format
    # This makes analysis easier - one row per country-year observation
    id_vars = ['Country Name', 'Country Code', 'Indicator Name', 'Indicator Code',
               'Region', 'IncomeGroup', 'SpecialNotes', 'TableName']
    
    # Only include columns that exist in the dataframe
    id_vars = [col for col in id_vars if col in merged_df.columns]
    
    long_df = pd.melt(
        merged_df,
        id_vars=id_vars,
        value_vars=year_columns,
        var_name='Year',
        value_name='GDP_Growth'
    )
    
    # Convert Year to integer
    long_df['Year'] = long_df['Year'].astype(int)
    
    # Remove rows with missing GDP growth values
    # We keep NaN for now as they might be useful for some analyses
    # but we'll note them separately
    
    return long_df


def filter_countries(df, exclude_aggregates=True, exclude_regions=True):
    """
    Filter countries based on various criteria.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        exclude_aggregates (bool): Exclude aggregate regions like "Arab World"
        exclude_regions (bool): Exclude regional aggregates like "Africa Eastern and Southern"
        
    Returns:
        pd.DataFrame: Filtered dataframe
    """
    filtered_df = df.copy()
    
    if exclude_aggregates:
        # Remove rows where Region is empty (these are usually aggregates)
        filtered_df = filtered_df[filtered_df['Region'].notna()]
    
    if exclude_regions:
        # Remove known regional aggregates
        regional_keywords = ['Africa', 'Arab', 'World', 'Central', 'Eastern', 
                           'Western', 'Southern', 'Northern', 'Pacific', 
                           'Caribbean', 'European']
        mask = filtered_df['Country Name'].str.contains(
            '|'.join(regional_keywords), 
            case=False, 
            na=False
        )
        filtered_df = filtered_df[~mask]
    
    return filtered_df


def get_complete_data(df, min_years=10):
    """
    Get countries with sufficient data coverage.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        min_years (int): Minimum number of years with data required
        
    Returns:
        pd.DataFrame: Filtered dataframe with only countries meeting criteria
    """
    # Count non-null values per country
    country_counts = df.groupby('Country Name')['GDP_Growth'].count()
    
    # Get countries with at least min_years of data
    valid_countries = country_counts[country_counts >= min_years].index
    
    return df[df['Country Name'].isin(valid_countries)]


def add_decade_column(df):
    """
    Add a decade column to help with decade-based analysis.
    
    Args:
        df (pd.DataFrame): GDP data with Year column
        
    Returns:
        pd.DataFrame: Dataframe with added Decade column
    """
    df = df.copy()
    df['Decade'] = (df['Year'] // 10) * 10
    return df


def add_crisis_periods(df):
    """
    Add columns identifying major economic crisis periods.
    
    This helps analyze how countries performed during:
    - 2008 Financial Crisis
    - 2020 COVID-19 Pandemic
    - Other significant periods
    
    Args:
        df (pd.DataFrame): GDP data with Year column
        
    Returns:
        pd.DataFrame: Dataframe with crisis period indicators
    """
    df = df.copy()
    
    # 2008 Financial Crisis (2008-2009)
    df['Crisis_2008'] = df['Year'].isin([2008, 2009])
    
    # 2020 COVID-19 Pandemic
    df['Crisis_2020'] = df['Year'] == 2020
    
    # Pre-2008 (2000-2007) - period of relative stability
    df['Pre_2008'] = df['Year'].between(2000, 2007)
    
    # Post-2008 recovery (2010-2019)
    df['Post_2008'] = df['Year'].between(2010, 2019)
    
    return df


def get_cleaned_dataset():
    """
    Get a fully cleaned and prepared dataset ready for analysis.
    
    This is a convenience function that applies all cleaning steps.
    
    Returns:
        pd.DataFrame: Fully cleaned GDP dataset
    """
    # Load and clean data
    df = clean_gdp_data()
    
    # Filter out aggregates
    df = filter_countries(df, exclude_aggregates=True, exclude_regions=True)
    
    # Add derived columns
    df = add_decade_column(df)
    df = add_crisis_periods(df)
    
    return df


if __name__ == "__main__":
    # Test the cleaning functions
    print("Cleaning GDP data...")
    cleaned_df = get_cleaned_dataset()
    print(f"Cleaned data shape: {cleaned_df.shape}")
    print(f"\nColumns: {list(cleaned_df.columns)}")
    print(f"\nFirst few rows:")
    print(cleaned_df.head())
    print(f"\nData types:")
    print(cleaned_df.dtypes)
    print(f"\nMissing values:")
    print(cleaned_df.isnull().sum())

