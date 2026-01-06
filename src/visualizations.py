"""
Visualization Module
Contains functions for creating various charts and plots
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os


# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


def get_output_path(filename):
    """
    Get the full path to save output figures.
    
    Args:
        filename (str): Name of the output file
        
    Returns:
        str: Full path to save the figure
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    output_dir = os.path.join(project_root, 'outputs', 'figures')
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, filename)


def plot_country_timeseries(df, country_name, save=False, filename=None):
    """
    Plot GDP growth over time for a specific country.
    
    Time series plots help visualize trends, cycles, and patterns
    in economic growth over time.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        country_name (str): Name of the country to plot
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    country_data = df[df['Country Name'] == country_name].copy()
    country_data = country_data.sort_values('Year')
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    ax.plot(country_data['Year'], country_data['GDP_Growth'], 
            marker='o', linewidth=2, markersize=4)
    ax.axhline(y=0, color='red', linestyle='--', alpha=0.5, label='Zero Growth')
    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('GDP Growth (%)', fontsize=12)
    ax.set_title(f'GDP Growth Over Time: {country_name}', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.legend()
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = f'{country_name.replace(" ", "_")}_timeseries.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_multiple_countries(df, country_names, save=False, filename=None):
    """
    Plot GDP growth for multiple countries on the same chart.
    
    This allows for easy comparison between countries.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        country_names (list): List of country names to plot
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    fig, ax = plt.subplots(figsize=(14, 8))
    
    for country in country_names:
        country_data = df[df['Country Name'] == country].copy()
        country_data = country_data.sort_values('Year')
        ax.plot(country_data['Year'], country_data['GDP_Growth'], 
               marker='o', linewidth=2, markersize=3, label=country, alpha=0.7)
    
    ax.axhline(y=0, color='black', linestyle='--', alpha=0.3)
    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('GDP Growth (%)', fontsize=12)
    ax.set_title('GDP Growth Comparison: Multiple Countries', fontsize=14, fontweight='bold')
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'multiple_countries_comparison.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_regional_comparison(df, save=False, filename=None):
    """
    Create a bar chart comparing average GDP growth by region.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    from .analysis import get_regional_comparison
    
    regional_stats = get_regional_comparison(df)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    colors = sns.color_palette("husl", len(regional_stats))
    bars = ax.barh(regional_stats.index, regional_stats['Mean_Growth'], color=colors)
    
    ax.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
    ax.set_xlabel('Average GDP Growth (%)', fontsize=12)
    ax.set_ylabel('Region', fontsize=12)
    ax.set_title('Average GDP Growth by Region', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add value labels on bars
    for i, (idx, val) in enumerate(zip(regional_stats.index, regional_stats['Mean_Growth'])):
        ax.text(val + 0.1 if val >= 0 else val - 0.3, i, f'{val:.2f}%', 
               va='center', fontsize=9)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'regional_comparison.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_income_group_comparison(df, save=False, filename=None):
    """
    Create a box plot comparing GDP growth across income groups.
    
    Box plots show the distribution of data, including median, quartiles, and outliers.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    income_df = df[df['IncomeGroup'].notna()].copy()
    
    # Order income groups logically
    income_order = ['Low income', 'Lower middle income', 'Upper middle income', 'High income']
    income_df['IncomeGroup'] = pd.Categorical(income_df['IncomeGroup'], categories=income_order, ordered=True)
    income_df = income_df.sort_values('IncomeGroup')
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    sns.boxplot(data=income_df, x='IncomeGroup', y='GDP_Growth', ax=ax, palette='Set2')
    ax.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    ax.set_xlabel('Income Group', fontsize=12)
    ax.set_ylabel('GDP Growth (%)', fontsize=12)
    ax.set_title('GDP Growth Distribution by Income Group', fontsize=14, fontweight='bold')
    ax.tick_params(axis='x', rotation=45)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'income_group_comparison.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_decade_comparison(df, save=False, filename=None):
    """
    Create a bar chart comparing average GDP growth by decade.
    
    Args:
        df (pd.DataFrame): GDP data with Decade column
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    from .analysis import get_decade_comparison
    
    decade_stats = get_decade_comparison(df)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    colors = plt.cm.viridis(np.linspace(0, 1, len(decade_stats)))
    bars = ax.bar(decade_stats.index.astype(str), decade_stats['Mean_Growth'], color=colors)
    
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax.set_xlabel('Decade', fontsize=12)
    ax.set_ylabel('Average GDP Growth (%)', fontsize=12)
    ax.set_title('Average GDP Growth by Decade', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1 if height >= 0 else height - 0.3,
               f'{height:.2f}%', ha='center', va='bottom' if height >= 0 else 'top', fontsize=9)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'decade_comparison.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_growth_distribution(df, save=False, filename=None):
    """
    Create a histogram showing the distribution of GDP growth rates.
    
    This helps understand the overall pattern of economic growth globally.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Remove missing values
    growth_data = df['GDP_Growth'].dropna()
    
    ax.hist(growth_data, bins=50, edgecolor='black', alpha=0.7, color='steelblue')
    ax.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Zero Growth')
    ax.axvline(x=growth_data.mean(), color='green', linestyle='--', linewidth=2, 
              label=f'Mean: {growth_data.mean():.2f}%')
    ax.set_xlabel('GDP Growth (%)', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title('Distribution of GDP Growth Rates (All Countries, All Years)', 
                fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'growth_distribution.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_top_bottom_countries(df, n=15, save=False, filename=None):
    """
    Create a horizontal bar chart showing top and bottom growing countries.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        n (int): Number of countries to show in each category
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    from .analysis import get_top_growing_countries, get_slowest_growing_countries
    
    top = get_top_growing_countries(df, n=n)
    bottom = get_slowest_growing_countries(df, n=n)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 10))
    
    # Top countries
    colors_top = plt.cm.Greens(np.linspace(0.4, 0.9, len(top)))
    ax1.barh(top['Country Name'], top['GDP_Growth'], color=colors_top)
    ax1.set_xlabel('Average GDP Growth (%)', fontsize=12)
    ax1.set_title(f'Top {n} Growing Countries', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='x')
    ax1.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
    
    # Bottom countries
    colors_bottom = plt.cm.Reds(np.linspace(0.4, 0.9, len(bottom)))
    ax2.barh(bottom['Country Name'], bottom['GDP_Growth'], color=colors_bottom)
    ax2.set_xlabel('Average GDP Growth (%)', fontsize=12)
    ax2.set_title(f'Bottom {n} Growing Countries', fontsize=13, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='x')
    ax2.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'top_bottom_countries.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_crisis_impact(df, save=False, filename=None):
    """
    Visualize the impact of economic crises on GDP growth.
    
    Args:
        df (pd.DataFrame): GDP data with crisis period columns
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # 2008 Crisis
    crisis_2008 = df[df['Crisis_2008'] == True]['GDP_Growth'].dropna()
    normal_2008 = df[(df['Crisis_2008'] == False) & (df['Year'].between(2000, 2019))]['GDP_Growth'].dropna()
    
    ax1.boxplot([normal_2008, crisis_2008], labels=['Normal Period\n(2000-2019)', '2008 Crisis\n(2008-2009)'])
    ax1.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    ax1.set_ylabel('GDP Growth (%)', fontsize=12)
    ax1.set_title('Impact of 2008 Financial Crisis', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')
    
    # 2020 Crisis
    crisis_2020 = df[df['Crisis_2020'] == True]['GDP_Growth'].dropna()
    normal_2020 = df[(df['Crisis_2020'] == False) & (df['Year'].between(2010, 2019))]['GDP_Growth'].dropna()
    
    ax2.boxplot([normal_2020, crisis_2020], labels=['Normal Period\n(2010-2019)', '2020 COVID-19\n(2020)'])
    ax2.axhline(y=0, color='red', linestyle='--', alpha=0.5)
    ax2.set_ylabel('GDP Growth (%)', fontsize=12)
    ax2.set_title('Impact of 2020 COVID-19 Pandemic', fontsize=13, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'crisis_impact.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_heatmap_countries(df, countries, start_year=2000, end_year=2020, save=False, filename=None):
    """
    Create a heatmap showing GDP growth for multiple countries over time.
    
    Heatmaps are excellent for visualizing patterns across two dimensions
    (countries and years) using color intensity.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        countries (list): List of country names to include
        start_year (int): Start year for the heatmap
        end_year (int): End year for the heatmap
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    # Filter data
    filtered_df = df[
        (df['Country Name'].isin(countries)) & 
        (df['Year'] >= start_year) & 
        (df['Year'] <= end_year)
    ].copy()
    
    # Pivot to create matrix: countries as rows, years as columns
    pivot_df = filtered_df.pivot_table(
        index='Country Name', 
        columns='Year', 
        values='GDP_Growth'
    )
    
    fig, ax = plt.subplots(figsize=(16, max(8, len(countries) * 0.5)))
    
    sns.heatmap(pivot_df, annot=False, fmt='.1f', cmap='RdYlGn', center=0,
               cbar_kws={'label': 'GDP Growth (%)'}, ax=ax, linewidths=0.5)
    
    ax.set_title(f'GDP Growth Heatmap ({start_year}-{end_year})', 
                fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Year', fontsize=12)
    ax.set_ylabel('Country', fontsize=12)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = f'heatmap_{start_year}_{end_year}.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


def plot_volatility_vs_growth(df, save=False, filename=None):
    """
    Create a scatter plot showing the relationship between growth and volatility.
    
    This helps identify countries with high growth but also high instability.
    
    Args:
        df (pd.DataFrame): GDP data in long format
        save (bool): Whether to save the figure
        filename (str): Name for saved file
        
    Returns:
        matplotlib.figure.Figure: The figure object
    """
    from .analysis import get_growth_volatility
    
    volatility_df = get_growth_volatility(df)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    scatter = ax.scatter(volatility_df['Mean_Growth'], volatility_df['Volatility'],
                        s=100, alpha=0.6, c=volatility_df['CV'], cmap='viridis')
    
    ax.set_xlabel('Mean GDP Growth (%)', fontsize=12)
    ax.set_ylabel('Growth Volatility (Std Dev)', fontsize=12)
    ax.set_title('Growth vs. Volatility by Country', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Coefficient of Variation', fontsize=10)
    
    plt.tight_layout()
    
    if save:
        if filename is None:
            filename = 'volatility_vs_growth.png'
        plt.savefig(get_output_path(filename), dpi=300, bbox_inches='tight')
    
    return fig


if __name__ == "__main__":
    # Test visualization functions
    from .data_cleaner import get_cleaned_dataset
    
    print("Loading data...")
    df = get_cleaned_dataset()
    
    print("Creating sample visualizations...")
    plot_growth_distribution(df, save=True)
    plot_regional_comparison(df, save=True)
    print("Visualizations saved to outputs/figures/")

