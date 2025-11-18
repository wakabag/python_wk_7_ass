"""
Data Processing Module for CORD-19 Dataset

This module handles:
- Loading the metadata.csv file
- Cleaning and preparing data
- Feature engineering
- Data validation
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings

warnings.filterwarnings('ignore')


class CORD19DataProcessor:
    """
    Process and clean CORD-19 metadata dataset
    """
    
    def __init__(self, data_path='data/metadata.csv'):
        """
        Initialize the data processor
        
        Args:
            data_path: Path to metadata.csv file
        """
        self.data_path = data_path
        self.df = None
        self.df_cleaned = None
    
    def load_data(self):
        """
        Load metadata.csv file into pandas DataFrame
        
        Returns:
            DataFrame with raw data
        """
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"✓ Data loaded successfully: {self.df.shape[0]} rows, {self.df.shape[1]} columns")
            return self.df
        except FileNotFoundError:
            print(f"✗ Error: {self.data_path} not found")
            print("Please download metadata.csv from https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge")
            return None
    
    def explore_data(self):
        """
        Perform basic data exploration and print summary
        """
        if self.df is None:
            print("Please load data first using load_data()")
            return
        
        print("\n" + "="*60)
        print("DATA EXPLORATION SUMMARY")
        print("="*60)
        
        print(f"\nShape: {self.df.shape}")
        print(f"\nColumn Names and Types:")
        print(self.df.dtypes)
        
        print(f"\nFirst few rows:")
        print(self.df.head())
        
        print(f"\nMissing Values:")
        missing = self.df.isnull().sum()
        missing_pct = (missing / len(self.df)) * 100
        missing_df = pd.DataFrame({
            'Column': missing.index,
            'Missing_Count': missing.values,
            'Percentage': missing_pct.values
        })
        print(missing_df[missing_df['Missing_Count'] > 0].to_string(index=False))
        
        print(f"\nBasic Statistics:")
        print(self.df.describe())
    
    def clean_data(self):
        """
        Clean and prepare data for analysis
        
        Returns:
            Cleaned DataFrame
        """
        if self.df is None:
            print("Please load data first using load_data()")
            return None
        
        self.df_cleaned = self.df.copy()
        
        # 1. Handle missing values in key columns
        print("\n" + "="*60)
        print("DATA CLEANING")
        print("="*60)
        
        # Fill missing values strategically
        if 'title' in self.df_cleaned.columns:
            self.df_cleaned['title'] = self.df_cleaned['title'].fillna('Unknown Title')
            print("✓ Filled missing titles")
        
        if 'abstract' in self.df_cleaned.columns:
            self.df_cleaned['abstract'] = self.df_cleaned['abstract'].fillna('')
            print("✓ Filled missing abstracts")
        
        if 'journal' in self.df_cleaned.columns:
            self.df_cleaned['journal'] = self.df_cleaned['journal'].fillna('Unknown Journal')
            print("✓ Filled missing journals")
        
        if 'source_x' in self.df_cleaned.columns:
            self.df_cleaned['source_x'] = self.df_cleaned['source_x'].fillna('Unknown Source')
            print("✓ Filled missing sources")
        
        # 2. Convert publish_time to datetime and extract year
        if 'publish_time' in self.df_cleaned.columns:
            self.df_cleaned['publish_time'] = pd.to_datetime(
                self.df_cleaned['publish_time'], 
                errors='coerce'
            )
            self.df_cleaned['year'] = self.df_cleaned['publish_time'].dt.year
            
            # Remove rows with invalid dates (NaT)
            valid_dates = self.df_cleaned['year'].notna()
            invalid_count = (~valid_dates).sum()
            if invalid_count > 0:
                print(f"✓ Removed {invalid_count} rows with invalid dates")
                self.df_cleaned = self.df_cleaned[valid_dates].copy()
            
            print(f"✓ Converted publish_time to datetime and extracted year")
            print(f"  Year range: {self.df_cleaned['year'].min()} - {self.df_cleaned['year'].max()}")
        
        # 3. Create new features
        if 'title' in self.df_cleaned.columns:
            self.df_cleaned['title_word_count'] = self.df_cleaned['title'].str.split().str.len()
            print("✓ Created title_word_count feature")
        
        if 'abstract' in self.df_cleaned.columns:
            self.df_cleaned['abstract_word_count'] = self.df_cleaned['abstract'].str.split().str.len()
            print("✓ Created abstract_word_count feature")
        
        # 4. Remove duplicates
        initial_count = len(self.df_cleaned)
        self.df_cleaned = self.df_cleaned.drop_duplicates(subset=['title'], keep='first')
        duplicates_removed = initial_count - len(self.df_cleaned)
        if duplicates_removed > 0:
            print(f"✓ Removed {duplicates_removed} duplicate titles")
        
        print(f"\n✓ Cleaning complete! Final shape: {self.df_cleaned.shape}")
        return self.df_cleaned
    
    def get_cleaned_data(self):
        """
        Get cleaned DataFrame
        
        Returns:
            Cleaned DataFrame or None if not cleaned yet
        """
        return self.df_cleaned
    
    def get_publications_by_year(self):
        """
        Count publications by year
        
        Returns:
            Series with year as index and counts as values
        """
        if self.df_cleaned is None:
            return None
        
        return self.df_cleaned['year'].value_counts().sort_index()
    
    def get_top_journals(self, n=10):
        """
        Get top N journals by publication count
        
        Args:
            n: Number of top journals to return
            
        Returns:
            Series with top journals
        """
        if self.df_cleaned is None:
            return None
        
        return self.df_cleaned['journal'].value_counts().head(n)
    
    def get_top_sources(self, n=10):
        """
        Get top N sources by publication count
        
        Args:
            n: Number of top sources to return
            
        Returns:
            Series with top sources
        """
        if self.df_cleaned is None:
            return None
        
        # Handle different possible column names
        if 'source_x' in self.df_cleaned.columns:
            return self.df_cleaned['source_x'].value_counts().head(n)
        elif 'source' in self.df_cleaned.columns:
            return self.df_cleaned['source'].value_counts().head(n)
        else:
            return None
    
    def get_titles_for_wordcloud(self):
        """
        Get concatenated titles for word cloud
        
        Returns:
            String of all titles separated by space
        """
        if self.df_cleaned is None:
            return ""
        
        return ' '.join(self.df_cleaned['title'].astype(str).values)
    
    def get_data_sample(self, n=10):
        """
        Get sample of data
        
        Args:
            n: Number of rows to return
            
        Returns:
            DataFrame with sample data
        """
        if self.df_cleaned is None:
            return None
        
        cols = ['title', 'journal', 'year', 'abstract_word_count', 'title_word_count']
        available_cols = [col for col in cols if col in self.df_cleaned.columns]
        
        return self.df_cleaned[available_cols].head(n)
    
    def get_statistics(self):
        """
        Get overall dataset statistics
        
        Returns:
            Dictionary with statistics
        """
        if self.df_cleaned is None:
            return None
        
        stats = {
            'total_papers': len(self.df_cleaned),
            'year_range': f"{int(self.df_cleaned['year'].min())} - {int(self.df_cleaned['year'].max())}",
            'total_journals': self.df_cleaned['journal'].nunique(),
            'total_authors': self.df_cleaned['authors'].notna().sum() if 'authors' in self.df_cleaned.columns else 'N/A',
            'avg_title_length': self.df_cleaned['title_word_count'].mean() if 'title_word_count' in self.df_cleaned.columns else 'N/A',
            'avg_abstract_length': self.df_cleaned['abstract_word_count'].mean() if 'abstract_word_count' in self.df_cleaned.columns else 'N/A',
        }
        
        return stats


def main():
    """
    Example usage of CORD19DataProcessor
    """
    # Initialize processor
    processor = CORD19DataProcessor('data/metadata.csv')
    
    # Load data
    df = processor.load_data()
    if df is not None:
        # Explore data
        processor.explore_data()
        
        # Clean data
        df_cleaned = processor.clean_data()
        
        # Get statistics
        stats = processor.get_statistics()
        print("\n" + "="*60)
        print("STATISTICS")
        print("="*60)
        for key, value in stats.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
