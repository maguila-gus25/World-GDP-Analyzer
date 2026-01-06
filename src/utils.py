"""
Utility Functions Module
Helper functions for common operations
"""

import pandas as pd
import numpy as np


def format_number(value, decimals=2):
    """
    Format a number for display.
    
    Args:
        value (float): Number to format
        decimals (int): Number of decimal places
        
    Returns:
        str: Formatted number string
    """
    if pd.isna(value):
        return "N/A"
    return f"{value:.{decimals}f}"


def get_summary_info(df):
    """
    Get a quick summary of the dataset.
    
    Args:
        df (pd.DataFrame): GDP data
        
    Returns:
        dict: Summary information
    """
    summary = {
        'total_countries': df['Country Name'].nunique(),
        'total_observations': len(df),
        'year_range': (df['Year'].min(), df['Year'].max()),
        'missing_values': df['GDP_Growth'].isna().sum(),
        'missing_percentage': (df['GDP_Growth'].isna().sum() / len(df)) * 100,
        'mean_growth': df['GDP_Growth'].mean(),
        'median_growth': df['GDP_Growth'].median(),
        'std_growth': df['GDP_Growth'].std()
    }
    
    return summary


def print_summary(df):
    """
    Print a formatted summary of the dataset.
    
    Args:
        df (pd.DataFrame): GDP data
    """
    summary = get_summary_info(df)
    
    print("=" * 50)
    print("DATASET SUMMARY")
    print("=" * 50)
    print(f"Total Countries: {summary['total_countries']}")
    print(f"Total Observations: {summary['total_observations']:,}")
    print(f"Year Range: {summary['year_range'][0]} - {summary['year_range'][1]}")
    print(f"Missing Values: {summary['missing_values']:,} ({summary['missing_percentage']:.2f}%)")
    print(f"\nGDP Growth Statistics:")
    print(f"  Mean: {summary['mean_growth']:.2f}%")
    print(f"  Median: {summary['median_growth']:.2f}%")
    print(f"  Std Dev: {summary['std_growth']:.2f}%")
    print("=" * 50)


def get_countries_by_region(df, region):
    """
    Get list of countries in a specific region.
    
    Args:
        df (pd.DataFrame): GDP data
        region (str): Region name
        
    Returns:
        list: List of country names
    """
    countries = df[df['Region'] == region]['Country Name'].unique()
    return sorted(countries.tolist())


def get_available_regions(df):
    """
    Get list of all available regions.
    
    Args:
        df (pd.DataFrame): GDP data
        
    Returns:
        list: List of region names
    """
    regions = df['Region'].dropna().unique()
    return sorted(regions.tolist())


def get_available_countries(df):
    """
    Get list of all available countries.
    
    Args:
        df (pd.DataFrame): GDP data
        
    Returns:
        list: List of country names
    """
    countries = df['Country Name'].unique()
    return sorted(countries.tolist())

