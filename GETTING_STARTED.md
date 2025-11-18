# Getting Started Guide

## Quick Start (5 minutes)

### 1. Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Git

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/[your-username]/Frameworks_Assignment.git
cd Frameworks_Assignment

# Install dependencies
pip install -r requirements.txt
```

### 3. Download the Dataset
- Visit: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
- Download the `metadata.csv` file
- Place it in the `data/` folder (create if needed)

### 4. Run the Application

```bash
streamlit run src/app.py
```

The app will open in your browser at `http://localhost:8501`

---

## Project Structure

```
Frameworks_Assignment/
├── data/                          # Dataset directory
│   └── metadata.csv              # CORD-19 metadata (download from Kaggle)
│
├── notebooks/                     # Jupyter notebooks
│   └── analysis.ipynb            # Exploratory data analysis notebook
│
├── src/                          # Source code
│   ├── data_processing.py        # Data loading & cleaning module
│   └── app.py                    # Main Streamlit application
│
├── README.md                     # Project overview
├── FINDINGS_REPORT.md            # Detailed analysis findings
├── requirements.txt              # Python dependencies
├── GETTING_STARTED.md            # This file
└── .gitignore                    # Git ignore rules
```

---

## Detailed Usage

### Option 1: Streamlit Application (Recommended)

The interactive dashboard is the primary way to explore the data.

```bash
streamlit run src/app.py
```

**Features:**
- 📈 Overview: General statistics and time-series trends
- 📊 Analysis: Journal rankings, source distribution, statistics
- 💬 Word Cloud: Visual representation of paper title keywords
- 📋 Data Sample: Browse papers and data quality metrics

**Interactive Elements:**
- Year range slider to filter data
- Adjustable visualization parameters
- Data export capabilities
- Responsive layout on all screen sizes

### Option 2: Jupyter Notebook

For interactive exploration and learning:

```bash
jupyter notebook notebooks/analysis.ipynb
```

**Notebook Sections:**
1. Data loading and exploration
2. Data cleaning and preparation
3. Statistical analysis and visualizations
4. Insights and findings

### Option 3: Python Script

For programmatic access:

```python
from src.data_processing import CORD19DataProcessor

# Initialize processor
processor = CORD19DataProcessor('data/metadata.csv')

# Load data
df = processor.load_data()

# Explore data
processor.explore_data()

# Clean data
df_cleaned = processor.clean_data()

# Get statistics
stats = processor.get_statistics()
print(stats)
```

---

## Data Processing Module

### Key Functions

#### `load_data()`
Loads metadata.csv into pandas DataFrame
```python
df = processor.load_data()
```

#### `explore_data()`
Prints comprehensive data exploration summary
```python
processor.explore_data()
```

#### `clean_data()`
Handles missing values, converts dates, creates features
```python
df_cleaned = processor.clean_data()
```

#### `get_statistics()`
Returns key statistics about the dataset
```python
stats = processor.get_statistics()
```

#### `get_publications_by_year()`
Returns publication count by year
```python
yearly = processor.get_publications_by_year()
```

#### `get_top_journals(n=10)`
Returns top N journals by publication count
```python
top_10 = processor.get_top_journals(10)
```

---

## Troubleshooting

### Issue: "metadata.csv not found"
**Solution**: 
1. Download from Kaggle: https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
2. Create `data/` folder if it doesn't exist
3. Place `metadata.csv` in the `data/` folder

### Issue: "ModuleNotFoundError"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Streamlit app won't start
**Solution**: 
```bash
# Make sure you're in the project root directory
cd Frameworks_Assignment

# Try running with verbose output
streamlit run src/app.py --logger.level=debug
```

### Issue: Out of memory with large dataset
**Solution**: The app has caching enabled. If still having issues:
1. Use the notebook with data sampling
2. Filter year range to reduce dataset size
3. Process data in chunks

---

## Performance Tips

### For Large Datasets
1. The app caches data to avoid reprocessing
2. Year filtering reduces data volume
3. Visualizations are generated on demand

### For Better Performance
```bash
# Run with threading disabled (more stable)
streamlit run src/app.py --client.showErrorDetails=true

# Use specific Python version (3.9+)
python3.9 -m streamlit run src/app.py
```

---

## Data Dictionary

### Main Columns (from metadata.csv)

| Column | Description | Type |
|--------|-------------|------|
| cord_uid | Unique identifier | String |
| title | Paper title | String |
| authors | Comma-separated authors | String |
| abstract | Paper abstract | String |
| publish_time | Publication date | Date |
| journal | Publishing journal | String |
| source_x | Data source | String |

### Derived Columns (created during cleaning)

| Column | Description | Type |
|--------|-------------|------|
| year | Extracted from publish_time | Integer |
| title_word_count | Number of words in title | Integer |
| abstract_word_count | Number of words in abstract | Integer |

---

## Common Tasks

### Analyze Papers from a Specific Year

```python
from src.data_processing import CORD19DataProcessor

processor = CORD19DataProcessor('data/metadata.csv')
df = processor.load_data()
df_cleaned = processor.clean_data()

# Filter by year
year_2021 = df_cleaned[df_cleaned['year'] == 2021]
print(f"Papers in 2021: {len(year_2021)}")
```

### Get All Papers from a Specific Journal

```python
# Find papers from "Nature" journal
nature_papers = df_cleaned[df_cleaned['journal'] == 'Nature']
print(nature_papers[['title', 'year', 'authors']])
```

### Find Papers with Specific Keywords

```python
# Find papers with 'vaccine' in title
vaccine_papers = df_cleaned[df_cleaned['title'].str.contains('vaccine', case=False, na=False)]
print(f"Papers mentioning vaccine: {len(vaccine_papers)}")
```

### Export Filtered Data

```python
# Export to CSV
df_filtered = df_cleaned[df_cleaned['year'] >= 2020]
df_filtered.to_csv('data/covid_2020_onwards.csv', index=False)

# Export to Excel (requires openpyxl)
df_filtered.to_excel('data/covid_2020_onwards.xlsx', index=False)
```

---

## Development & Customization

### Adding Custom Visualizations

Edit `src/app.py` to add new visualizations:

```python
# Example: Add custom chart
st.subheader("My Custom Analysis")
# Add your code here
fig, ax = plt.subplots()
# Create visualization
st.pyplot(fig)
```

### Modifying Data Processing

Edit `src/data_processing.py` to add new features:

```python
# Add in clean_data() method
df_cleaned['new_feature'] = df_cleaned['column'].apply(some_function)
```

### Installing Additional Libraries

```bash
pip install [package_name]
# Then add to requirements.txt
```

---

## Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Guide](https://matplotlib.org/stable/contents.html)
- [CORD-19 Dataset Info](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

### Tutorials
- [Streamlit Tutorial](https://docs.streamlit.io/library/get-started)
- [Pandas Getting Started](https://pandas.pydata.org/docs/getting_started/index.html)
- [Data Visualization Best Practices](https://matplotlib.org/stable/tutorials/index.html)

---

## Support & FAQ

### Q: Can I use a different dataset?
**A**: Yes! Modify the file path in `data_processing.py` and adapt the column names.

### Q: How do I schedule the app to run automatically?
**A**: Use Windows Task Scheduler or Linux cron jobs with `streamlit run` command.

### Q: Can I deploy this to production?
**A**: Yes! Use Streamlit Cloud, Heroku, AWS, or your preferred platform.

### Q: How do I add authentication?
**A**: Consider using `streamlit-authenticator` package for user login.

---

## Contributing

To contribute improvements:
1. Create a new branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

---

## License

This project is provided as an educational assignment. See LICENSE file for details.

---

**Last Updated**: November 18, 2025
**Version**: 1.0
**Status**: Ready for deployment
