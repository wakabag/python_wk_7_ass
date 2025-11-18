# CORD-19 Data Analysis Assignment

A simple data exploration and visualization project using the CORD-19 research dataset with Streamlit.

## Project Structure

```
Frameworks_Assignment/
├── data/                 # CSV files and data storage
├── notebooks/            # Jupyter notebooks for exploration
├── src/                  # Python scripts
│   ├── data_processing.py   # Data loading and cleaning
│   └── app.py              # Main Streamlit application
├── README.md
├── requirements.txt
└── .gitignore
```

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/[your-username]/Frameworks_Assignment.git
   cd Frameworks_Assignment
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the dataset**
   - Download `metadata.csv` from https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge
   - Place it in the `data/` folder

4. **Run the Streamlit app**
   ```bash
   streamlit run src/app.py
   ```

## Features

- Interactive data exploration dashboard
- Time-series analysis of COVID-19 research publications
- Top publishing journals visualization
- Word cloud of paper titles
- Source distribution analysis
- Year range filtering

## Files Included

- **data_processing.py**: Handles data loading, cleaning, and feature engineering
- **app.py**: Main Streamlit application with interactive visualizations
- **analysis.ipynb**: Jupyter notebook for exploratory data analysis

## Key Libraries

- pandas: Data manipulation and analysis
- matplotlib & seaborn: Visualization
- streamlit: Interactive web application
- wordcloud: Word cloud generation

## Learning Outcomes

- Data loading and exploration
- Data cleaning and preparation
- Visualization creation
- Interactive web application development
- Real-world dataset analysis

## Notes

- The metadata.csv file is not included due to size. Download from Kaggle.
- This project focuses on foundational data science skills.
- All visualizations are generated from the metadata only.

## Author

Created as part of the Frameworks course assignment.

## License

MIT License
