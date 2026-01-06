# World GDP Growth Analysis - Data Science Project

A comprehensive educational data science project analyzing GDP growth trends across countries and regions over the past decades. This project demonstrates fundamental data science concepts including data loading, cleaning, statistical analysis, and visualization.

## 📊 Project Overview

This project analyzes annual GDP growth rates for countries worldwide from 1960 to 2024. Through exploratory data analysis and targeted insights, we examine:

- **Regional economic patterns**: Which regions have experienced the strongest growth?
- **Income group dynamics**: How do growth rates differ across income levels?
- **Temporal trends**: How has global economic growth changed over time?
- **Crisis impacts**: What was the effect of major economic crises (2008, 2020)?
- **Country comparisons**: Which countries have the highest/lowest growth rates?

## 🎯 Learning Objectives

This project is designed to be educational and help you understand:

1. **Data Loading and Cleaning**: Working with real-world CSV files, handling missing values, and data type conversions
2. **Data Reshaping**: Converting data from wide format to long format for easier analysis
3. **Statistical Analysis**: Calculating descriptive statistics, identifying patterns, and comparing groups
4. **Data Visualization**: Creating meaningful charts and plots to communicate insights
5. **Code Organization**: Structuring a data science project with modular, reusable code

## 📁 Project Structure

```
World-GDP-Analyzer/
├── data/                          # Raw data files
│   ├── API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv
│   ├── Metadata_Country_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv
│   └── Metadata_Indicator_API_NY.GDP.MKTP.KD.ZG_DS2_en_csv_v2_51.csv
├── notebooks/                     # Jupyter notebooks
│   └── GDP_Analysis_Exploration.ipynb
├── src/                           # Source code modules
│   ├── __init__.py
│   ├── data_loader.py            # Functions to load CSV files
│   ├── data_cleaner.py           # Data cleaning and preprocessing
│   ├── analysis.py               # Statistical analysis functions
│   ├── visualizations.py         # Plotting functions
│   └── utils.py                  # Utility functions
├── outputs/                       # Generated outputs
│   └── figures/                  # Saved visualizations
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download this repository**

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

   This will install:
   - `pandas`: Data manipulation and analysis
   - `numpy`: Numerical computing
   - `matplotlib`: Basic plotting
   - `seaborn`: Statistical visualizations
   - `jupyter`: Interactive notebook environment

3. **Verify installation**:
   ```bash
   python -c "import pandas, numpy, matplotlib, seaborn; print('All packages installed successfully!')"
   ```

## 📖 Usage Guide

### Option 1: Interactive Jupyter Notebook (Recommended for Learning)

The Jupyter notebook provides an interactive, step-by-step exploration of the data:

1. **Start Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

2. **Open the notebook**:
   - Navigate to `notebooks/GDP_Analysis_Exploration.ipynb`
   - Click to open it

3. **Run cells sequentially**:
   - Each cell builds on the previous ones
   - Read the markdown cells for explanations
   - Modify code cells to experiment

### Option 2: Using Python Scripts

You can also use the modules directly in your own Python scripts:

```python
from src.data_cleaner import get_cleaned_dataset
from src.analysis import get_top_growing_countries, get_regional_comparison
from src.visualizations import plot_regional_comparison

# Load and clean data
df = get_cleaned_dataset()

# Perform analysis
top_countries = get_top_growing_countries(df, n=10)
regional_stats = get_regional_comparison(df)

# Create visualizations
plot_regional_comparison(df, save=True)
```

### Option 3: Command Line Testing

Each module can be run directly to test functionality:

```bash
# Test data loading
python src/data_loader.py

# Test data cleaning
python src/data_cleaner.py

# Test analysis functions
python src/analysis.py

# Test visualizations
python src/visualizations.py
```

## 📚 Detailed Learning Sections

### 1. Understanding the Data

#### Data Source
The data comes from the World Bank's World Development Indicators (WDI) database. The indicator `NY.GDP.MKTP.KD.ZG` represents:
- **GDP growth (annual %)**: The percentage change in GDP from one year to the next
- **Constant prices**: Adjusted for inflation (base year 2015)
- **US Dollars**: Converted to a common currency for comparison

#### Data Structure
- **Main Data File**: Contains GDP growth rates with countries as rows and years (1960-2024) as columns
- **Country Metadata**: Includes region, income group, and special notes for each country
- **Indicator Metadata**: Explains what the indicator measures and its source

#### Key Data Characteristics
- **Time Period**: 1960-2024 (65 years of data)
- **Countries**: ~260 countries and territories
- **Missing Values**: Some countries don't have data for all years (especially early years)
- **Data Quality**: Official statistics from national statistical organizations

### 2. Data Cleaning Concepts

#### Why Clean Data?
Real-world data is rarely ready for analysis. Common issues include:
- **Missing values**: Empty cells or "N/A" entries
- **Wrong data types**: Numbers stored as text
- **Inconsistent formats**: Different date formats, country name variations
- **Structural issues**: Data in wide format when long format is needed

#### Our Cleaning Process

1. **Loading Data**:
   - Skip header rows (rows 0-3 contain metadata)
   - Read CSV with proper encoding

2. **Merging Metadata**:
   - Combine main data with country metadata using country codes
   - This adds region and income group information

3. **Type Conversion**:
   - Convert year columns from strings to integers
   - Convert GDP growth values from strings to floats
   - Handle empty strings by converting to NaN (Not a Number)

4. **Reshaping Data**:
   - **Wide Format** (original): One row per country, many year columns
   - **Long Format** (cleaned): One row per country-year observation
   - Long format is better for time series analysis

5. **Filtering**:
   - Remove aggregate regions (e.g., "Arab World", "Africa Eastern and Southern")
   - Keep only individual countries for clearer analysis

6. **Adding Derived Columns**:
   - **Decade**: Group years into decades (1960s, 1970s, etc.)
   - **Crisis Periods**: Flag years of major crises (2008-2009, 2020)

#### Code Example: Reshaping Data

```python
# Wide format (original)
# Country Name | 1960 | 1961 | 1962 | ...
# United States | 2.5  | 2.3  | 3.1  | ...

# Long format (after melting)
# Country Name | Year | GDP_Growth
# United States | 1960 | 2.5
# United States | 1961 | 2.3
# United States | 1962 | 3.1
```

### 3. Statistical Analysis Methods

#### Descriptive Statistics

**Mean (Average)**:
- Sum of all values divided by count
- Sensitive to outliers
- Formula: `mean = sum(values) / count(values)`

**Median**:
- Middle value when sorted
- More robust to outliers
- Better for skewed distributions

**Standard Deviation**:
- Measure of variability
- Higher std = more volatility
- Formula: `std = sqrt(mean((x - mean(x))^2))`

**When to Use Each**:
- **Mean**: When data is normally distributed, no extreme outliers
- **Median**: When data has outliers or is skewed
- **Std**: To understand volatility and risk

#### Group Comparisons

We compare groups using:
- **Groupby operations**: Aggregate data by region, income group, decade
- **Statistical tests**: Compare means between groups
- **Visual comparisons**: Box plots, bar charts

#### Time Series Analysis

- **Trends**: Overall direction over time (increasing, decreasing, stable)
- **Cycles**: Repeating patterns (business cycles)
- **Volatility**: How much growth rates fluctuate
- **Crisis detection**: Identify periods of significant decline

### 4. Visualization Best Practices

#### Choosing the Right Chart Type

1. **Time Series Data** → Line plots
   - Show trends over time
   - Multiple lines for comparisons

2. **Categorical Comparisons** → Bar charts
   - Compare groups (regions, income groups)
   - Horizontal bars for many categories

3. **Distributions** → Histograms, box plots
   - Understand data spread
   - Identify outliers

4. **Two-Dimensional Patterns** → Heatmaps
   - Show relationships between two variables
   - Use color intensity to represent values

5. **Relationships** → Scatter plots
   - Show correlation between variables
   - Identify clusters

#### Visualization Principles

- **Clarity**: Make it easy to understand
- **Accuracy**: Don't mislead with scales or colors
- **Simplicity**: Remove unnecessary elements
- **Labels**: Always label axes and include titles
- **Colors**: Use color meaningfully (e.g., red for negative, green for positive)

#### Example: Creating a Good Visualization

```python
# Good practices:
fig, ax = plt.subplots(figsize=(12, 6))  # Appropriate size
ax.plot(years, growth, linewidth=2)      # Clear line
ax.set_xlabel('Year', fontsize=12)       # Label axes
ax.set_ylabel('GDP Growth (%)', fontsize=12)
ax.set_title('GDP Growth Over Time', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)                  # Subtle grid
ax.axhline(y=0, color='red', linestyle='--')  # Reference line
plt.tight_layout()                        # Prevent label cutoff
```

### 5. Key Findings and Insights

#### Regional Patterns

- **East Asia & Pacific**: Highest average growth, driven by China and other emerging economies
- **South Asia**: Strong growth, particularly India
- **Sub-Saharan Africa**: High growth but also high volatility
- **Europe & Central Asia**: Moderate, stable growth
- **Latin America & Caribbean**: Moderate growth with some volatility

#### Income Group Dynamics

- **Lower income countries**: Higher average growth (catch-up effect) but more volatility
- **High income countries**: Lower but more stable growth
- **Middle income countries**: Transitioning economies with varying patterns

#### Temporal Trends

- **1960s-1970s**: Strong global growth
- **1980s**: Slower growth, debt crises
- **1990s**: Recovery and emerging market growth
- **2000s**: Strong growth until 2008 crisis
- **2010s**: Recovery and continued growth
- **2020**: Severe contraction due to COVID-19

#### Crisis Impacts

- **2008 Financial Crisis**: Global average growth dropped significantly
- **2020 COVID-19**: Even more severe impact, affecting virtually all countries
- **Recovery patterns**: Vary by country and region

## 🔍 Project Components Explained

### `src/data_loader.py`
Functions to load CSV files:
- `load_gdp_data()`: Loads main GDP data file
- `load_country_metadata()`: Loads country metadata
- `load_indicator_metadata()`: Loads indicator description

### `src/data_cleaner.py`
Data preprocessing functions:
- `clean_gdp_data()`: Main cleaning function
- `filter_countries()`: Remove aggregates
- `add_decade_column()`: Create decade groupings
- `add_crisis_periods()`: Flag crisis years
- `get_cleaned_dataset()`: One function to get fully cleaned data

### `src/analysis.py`
Statistical analysis functions:
- `get_descriptive_stats()`: Calculate mean, median, std by group
- `get_top_growing_countries()`: Identify fastest growers
- `get_regional_comparison()`: Compare regions
- `analyze_crisis_impact()`: Measure crisis effects
- `get_growth_volatility()`: Calculate volatility measures

### `src/visualizations.py`
Plotting functions:
- `plot_country_timeseries()`: Single country over time
- `plot_multiple_countries()`: Compare multiple countries
- `plot_regional_comparison()`: Regional bar chart
- `plot_heatmap_countries()`: Heatmap visualization
- All functions can save plots to `outputs/figures/`

### `src/utils.py`
Helper functions:
- `print_summary()`: Print dataset summary
- `get_available_regions()`: List all regions
- `get_available_countries()`: List all countries

## 🎓 Learning Path

### Beginner Level
1. Start with the Jupyter notebook
2. Run cells sequentially
3. Read markdown explanations
4. Modify country lists to explore different data

### Intermediate Level
1. Create your own analysis functions
2. Combine multiple data sources
3. Experiment with different visualizations
4. Perform correlation analysis

### Advanced Level
1. Add time series forecasting
2. Implement machine learning models
3. Create interactive dashboards
4. Combine with other economic indicators

## 🛠️ Troubleshooting

### Common Issues

**Import Errors**:
- Make sure you're running from the project root directory
- Check that all packages are installed: `pip install -r requirements.txt`

**File Not Found**:
- Ensure CSV files are in the `data/` directory
- Check file names match exactly (case-sensitive)

**Memory Issues**:
- The dataset is large but should work on most modern computers
- If issues occur, filter data early: `df = df[df['Year'] >= 2000]`

**Visualization Not Showing**:
- In Jupyter: Make sure `%matplotlib inline` is run
- In scripts: Add `plt.show()` at the end

## 📈 Next Steps for Further Learning

### Extend the Analysis

1. **Add More Indicators**:
   - GDP per capita
   - Inflation rates
   - Unemployment rates
   - Trade data

2. **Advanced Techniques**:
   - Time series forecasting (ARIMA, Prophet)
   - Clustering countries by growth patterns
   - Correlation analysis between indicators
   - Panel data regression

3. **Interactive Dashboards**:
   - Use Streamlit or Dash
   - Create web-based visualizations
   - Add filters and interactivity

4. **Machine Learning**:
   - Predict future growth rates
   - Classify countries by growth patterns
   - Identify growth drivers

### Recommended Resources

- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **Matplotlib Gallery**: https://matplotlib.org/stable/gallery/
- **Seaborn Tutorials**: https://seaborn.pydata.org/tutorial.html
- **Data Science Handbook**: https://jakevdp.github.io/PythonDataScienceHandbook/

## 📝 Practice Exercises

Try these exercises to deepen your understanding:

1. **Find the Most Stable Countries**:
   - Identify countries with lowest growth volatility
   - What characteristics do they share?

2. **Crisis Recovery Analysis**:
   - Compare growth rates 2 years before and after 2008 crisis
   - Which countries recovered fastest?

3. **Regional Trends**:
   - Plot average growth by region over time
   - Identify regions with improving/declining trends

4. **Custom Visualization**:
   - Create a new visualization function
   - Show growth distribution by income group over time

5. **Data Export**:
   - Export cleaned data to a new CSV
   - Create summary statistics table

## 🤝 Contributing

This is an educational project. Feel free to:
- Add new analysis functions
- Create additional visualizations
- Improve documentation
- Share your findings

## 📄 License

This project is for educational purposes. The data is from the World Bank and is publicly available.

## 🙏 Acknowledgments

- **Data Source**: World Bank World Development Indicators
- **Indicator**: GDP growth (annual %) - NY.GDP.MKTP.KD.ZG
- **Last Updated**: December 2024

## 📧 Contact

For questions or suggestions about this educational project, please open an issue in the repository.

---

**Happy Learning!** 🎉

This project demonstrates that data science is not just about writing code—it's about asking questions, exploring data, and telling stories with numbers. Keep experimenting and learning!

