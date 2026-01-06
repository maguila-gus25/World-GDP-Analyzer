"""
Analysis Module
Contains functions for statistical analysis of GDP growth data
"""

import pandas as pd
import numpy as np
from .data_cleaner import get_cleaned_dataset


def get_descriptive_stats(df, groupby_col='Country Name'):
    """
    Calculate descriptive statistics for GDP growth.
    
    This function computes common statistical measures:
    - Mean: Average growth rate
    - Median: Middle value (less affected by outliers)
    - Std: Standard deviation (measure of volatility)
    - Min/Max: Extreme values
    - Count: Number of observations
    
    Args:
        df (pd.DataFrame): GDP data in long format
        groupby_col (str): Column to group by (default: Country Name)
        
    Returns:
        pd.DataFrame: Summary statistics by group
    """
    stats = df.groupby(groupby_col)['GDP_Growth'].agg([
        ('Mean', 'mean'),
        ('Median', 'median'),
        ('Std', 'std'),
        ('Min', 'min'),
        ('Max', 'max'),
        ('Count', 'count')
    ]).round(2)
    
    return stats.sort_values('Mean', ascending=False)


def get_top_growing_countries(df, n=10, metric='mean'):
    """
    Identify countries with highest average GDP growth.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        n (int): Number of top countries to return
        metric (str): Metric to use ('mean', 'median', 'max')
        
    Returns:
        pd.DataFrame: Top N countries by growth
    """
    if metric == 'mean':
        top_countries = df.groupby('Country Name')['GDP_Growth'].mean().nlargest(n)
    elif metric == 'median':
        top_countries = df.groupby('Country Name')['GDP_Growth'].median().nlargest(n)
    elif metric == 'max':
        top_countries = df.groupby('Country Name')['GDP_Growth'].max().nlargest(n)
    else:
        raise ValueError("metric must be 'mean', 'median', or 'max'")
    
    return top_countries.to_frame('GDP_Growth').reset_index()


def get_slowest_growing_countries(df, n=10, metric='mean'):
    """
    Identify countries with lowest average GDP growth.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        n (int): Number of countries to return
        metric (str): Metric to use ('mean', 'median', 'min')
        
    Returns:
        pd.DataFrame: Bottom N countries by growth
    """
    if metric == 'mean':
        bottom_countries = df.groupby('Country Name')['GDP_Growth'].mean().nsmallest(n)
    elif metric == 'median':
        bottom_countries = df.groupby('Country Name')['GDP_Growth'].median().nsmallest(n)
    elif metric == 'min':
        bottom_countries = df.groupby('Country Name')['GDP_Growth'].min().nsmallest(n)
    else:
        raise ValueError("metric must be 'mean', 'median', or 'min'")
    
    return bottom_countries.to_frame('GDP_Growth').reset_index()


def get_regional_comparison(df):
    """
    Compare GDP growth across different regions.
    
    This aggregates data by region to see which parts of the world
    have experienced the strongest economic growth.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        
    Returns:
        pd.DataFrame: Regional summary statistics
    """
    # Filter out rows with missing regions
    regional_df = df[df['Region'].notna()].copy()
    
    regional_stats = regional_df.groupby('Region')['GDP_Growth'].agg([
        ('Mean_Growth', 'mean'),
        ('Median_Growth', 'median'),
        ('Std_Growth', 'std'),
        ('Count', 'count')
    ]).round(2)
    
    return regional_stats.sort_values('Mean_Growth', ascending=False)


def get_income_group_comparison(df):
    """
    Compare GDP growth across income groups.
    
    This helps understand if there's a relationship between
    current income level and growth rates.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        
    Returns:
        pd.DataFrame: Income group summary statistics
    """
    # Filter out rows with missing income groups
    income_df = df[df['IncomeGroup'].notna()].copy()
    
    income_stats = income_df.groupby('IncomeGroup')['GDP_Growth'].agg([
        ('Mean_Growth', 'mean'),
        ('Median_Growth', 'median'),
        ('Std_Growth', 'std'),
        ('Count', 'count')
    ]).round(2)
    
    return income_stats.sort_values('Mean_Growth', ascending=False)


def get_decade_comparison(df):
    """
    Compare GDP growth across different decades.
    
    This helps identify periods of global economic expansion or contraction.
    
    Args:
        df (pd.DataFrame): GDP data with Decade column
        
    Returns:
        pd.DataFrame: Decade summary statistics
    """
    decade_stats = df.groupby('Decade')['GDP_Growth'].agg([
        ('Mean_Growth', 'mean'),
        ('Median_Growth', 'median'),
        ('Std_Growth', 'std'),
        ('Count', 'count')
    ]).round(2)
    
    return decade_stats.sort_index()


def analyze_crisis_impact(df, crisis_col='Crisis_2008'):
    """
    Analyze the impact of economic crises on GDP growth.
    
    Compares growth rates during crisis periods vs. normal periods.
    
    Args:
        df (pd.DataFrame): GDP data with crisis period columns
        crisis_col (str): Name of crisis column to analyze
        
    Returns:
        pd.DataFrame: Comparison of crisis vs. non-crisis periods
    """
    crisis_df = df[df[crisis_col] == True]['GDP_Growth']
    normal_df = df[df[crisis_col] == False]['GDP_Growth']
    
    comparison = pd.DataFrame({
        'Crisis_Period': [
            crisis_df.mean(),
            crisis_df.median(),
            crisis_df.std(),
            len(crisis_df)
        ],
        'Normal_Period': [
            normal_df.mean(),
            normal_df.median(),
            normal_df.std(),
            len(normal_df)
        ]
    }, index=['Mean', 'Median', 'Std', 'Count'])
    
    comparison['Difference'] = comparison['Crisis_Period'] - comparison['Normal_Period']
    
    return comparison.round(2)


def get_growth_volatility(df):
    """
    Calculate growth volatility (standard deviation) by country.
    
    Higher volatility indicates more unstable economic growth.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        
    Returns:
        pd.DataFrame: Volatility measures by country
    """
    volatility = df.groupby('Country Name')['GDP_Growth'].agg([
        ('Volatility', 'std'),
        ('Mean_Growth', 'mean'),
        ('Count', 'count')
    ]).round(2)
    
    # Remove countries with insufficient data
    volatility = volatility[volatility['Count'] >= 10]
    
    # Calculate coefficient of variation (volatility relative to mean)
    volatility['CV'] = (volatility['Volatility'] / volatility['Mean_Growth'].abs()).round(2)
    
    return volatility.sort_values('Volatility', ascending=False)


def get_outliers(df, method='iqr', threshold=1.5):
    """
    Identify outliers in GDP growth data.
    
    Outliers can indicate:
    - Economic booms (very high growth)
    - Economic crises (very negative growth)
    - Data quality issues
    
    Args:
        df (pd.DataFrame): GDP data in long format
        method (str): Method to use ('iqr' for interquartile range, 'zscore' for z-score)
        threshold (float): Threshold for outlier detection
        
    Returns:
        pd.DataFrame: Outlier observations
    """
    if method == 'iqr':
        Q1 = df['GDP_Growth'].quantile(0.25)
        Q3 = df['GDP_Growth'].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - threshold * IQR
        upper_bound = Q3 + threshold * IQR
        
        outliers = df[(df['GDP_Growth'] < lower_bound) | (df['GDP_Growth'] > upper_bound)]
    
    elif method == 'zscore':
        z_scores = np.abs((df['GDP_Growth'] - df['GDP_Growth'].mean()) / df['GDP_Growth'].std())
        outliers = df[z_scores > threshold]
    
    else:
        raise ValueError("method must be 'iqr' or 'zscore'")
    
    return outliers.sort_values('GDP_Growth')


def get_country_timeseries(df, country_name):
    """
    Get time series data for a specific country.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        country_name (str): Name of the country
        
    Returns:
        pd.DataFrame: Time series for the country, sorted by year
    """
    country_data = df[df['Country Name'] == country_name].copy()
    return country_data.sort_values('Year')[['Year', 'GDP_Growth', 'Region', 'IncomeGroup']]


def get_correlation_by_period(df, period1_start, period1_end, period2_start, period2_end):
    """
    Calculate correlation between growth rates in two different time periods.
    
    This helps understand if countries that grew fast in one period
    also grew fast in another period.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        period1_start (int): Start year of first period
        period1_end (int): End year of first period
        period2_start (int): Start year of second period
        period2_end (int): End year of second period
        
    Returns:
        pd.DataFrame: Correlation analysis results
    """
    # Get average growth for period 1
    period1 = df[(df['Year'] >= period1_start) & (df['Year'] <= period1_end)]
    period1_avg = period1.groupby('Country Name')['GDP_Growth'].mean()
    
    # Get average growth for period 2
    period2 = df[(df['Year'] >= period2_start) & (df['Year'] <= period2_end)]
    period2_avg = period2.groupby('Country Name')['GDP_Growth'].mean()
    
    # Merge and calculate correlation
    comparison = pd.DataFrame({
        f'Period1_{period1_start}_{period1_end}': period1_avg,
        f'Period2_{period2_start}_{period2_end}': period2_avg
    })
    
    # Remove rows with missing data
    comparison = comparison.dropna()
    
    correlation = comparison.corr().iloc[0, 1]
    
    return {
        'correlation': correlation,
        'data': comparison
    }


if __name__ == "__main__":
    # Test analysis functions
    print("Loading and cleaning data...")
    df = get_cleaned_dataset()
    
    print("\n=== Descriptive Statistics ===")
    stats = get_descriptive_stats(df)
    print(stats.head(10))
    
    print("\n=== Top 10 Growing Countries ===")
    top = get_top_growing_countries(df, n=10)
    print(top)
    
    print("\n=== Regional Comparison ===")
    regional = get_regional_comparison(df)
    print(regional)
    
    print("\n=== Decade Comparison ===")
    decades = get_decade_comparison(df)
    print(decades)

