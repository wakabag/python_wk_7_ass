"""
CORD-19 Data Explorer - Streamlit Application

Interactive dashboard for exploring COVID-19 research papers metadata
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from data_processing import CORD19DataProcessor

# Set page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Title and description
st.markdown("# 📊 CORD-19 Data Explorer")
st.markdown("**Exploring COVID-19 Research Papers Metadata**")
st.markdown("---")

# Initialize data processor
@st.cache_resource
def load_data():
    """Load and cache data to avoid reprocessing"""
    processor = CORD19DataProcessor('../data/metadata.csv')
    df = processor.load_data()
    
    if df is not None:
        df_cleaned = processor.clean_data()
        return processor
    else:
        st.error("❌ Could not load metadata.csv. Please ensure the file is in the data/ folder.")
        st.stop()

# Load data
processor = load_data()
df_cleaned = processor.get_cleaned_data()

# Sidebar for navigation and controls
st.sidebar.title("🎛️ Controls & Navigation")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select View:",
    ["📈 Overview", "📊 Analysis", "💬 Word Cloud", "📋 Data Sample"]
)

# PAGE 1: OVERVIEW
if page == "📈 Overview":
    st.header("Dataset Overview")
    
    # Display statistics
    stats = processor.get_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📑 Total Papers", f"{stats['total_papers']:,}")
    
    with col2:
        st.metric("📅 Year Range", stats['year_range'])
    
    with col3:
        st.metric("📰 Journals", f"{stats['total_journals']:,}")
    
    with col4:
        avg_title = stats['avg_title_length']
        if isinstance(avg_title, float):
            st.metric("✍️ Avg Title Length", f"{avg_title:.1f} words")
        else:
            st.metric("✍️ Avg Title Length", "N/A")
    
    st.markdown("---")
    
    # Publications over time
    st.subheader("📈 Publications Over Time")
    
    publications_by_year = processor.get_publications_by_year()
    
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(publications_by_year.index, publications_by_year.values, color='steelblue', alpha=0.7, edgecolor='navy')
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title('COVID-19 Research Papers by Publication Year', fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # Format y-axis as integers
    ax.yaxis.set_major_locator(plt.MaxNLocator(integer=True))
    
    st.pyplot(fig)
    
    # Year range slider
    st.subheader("📅 Filter by Year Range")
    
    min_year = int(publications_by_year.index.min())
    max_year = int(publications_by_year.index.max())
    
    year_range = st.slider(
        "Select year range:",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        step=1
    )
    
    # Filter data by year range
    df_filtered = df_cleaned[
        (df_cleaned['year'] >= year_range[0]) & 
        (df_cleaned['year'] <= year_range[1])
    ]
    
    st.info(f"📌 Showing {len(df_filtered):,} papers from {year_range[0]} to {year_range[1]}")


# PAGE 2: ANALYSIS
elif page == "📊 Analysis":
    st.header("Data Analysis")
    
    # Top journals
    st.subheader("🏆 Top Publishing Journals")
    
    n_journals = st.slider("Number of journals to display:", min_value=5, max_value=20, value=10)
    
    top_journals = processor.get_top_journals(n_journals)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    top_journals.plot(kind='barh', ax=ax, color='coral', edgecolor='darkred')
    ax.set_xlabel('Number of Publications', fontsize=11, fontweight='bold')
    ax.set_ylabel('Journal', fontsize=11, fontweight='bold')
    ax.set_title(f'Top {n_journals} Journals Publishing COVID-19 Research', fontsize=13, fontweight='bold')
    ax.invert_yaxis()
    ax.grid(axis='x', alpha=0.3)
    
    st.pyplot(fig)
    
    st.markdown("---")
    
    # Source distribution
    st.subheader("📍 Publication Sources")
    
    n_sources = st.slider("Number of sources to display:", min_value=5, max_value=15, value=8)
    
    top_sources = processor.get_top_sources(n_sources)
    
    if top_sources is not None and len(top_sources) > 0:
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = plt.cm.Set3(range(len(top_sources)))
        ax.pie(top_sources.values, labels=top_sources.index, autopct='%1.1f%%', 
               colors=colors, startangle=90)
        ax.set_title(f'Top {n_sources} Paper Sources', fontsize=13, fontweight='bold')
        
        st.pyplot(fig)
    else:
        st.warning("Source data not available in this dataset")
    
    st.markdown("---")
    
    # Additional statistics
    st.subheader("📊 Paper Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if 'title_word_count' in df_cleaned.columns:
            fig, ax = plt.subplots()
            df_cleaned['title_word_count'].hist(bins=30, ax=ax, color='skyblue', edgecolor='navy')
            ax.set_xlabel('Words in Title', fontweight='bold')
            ax.set_ylabel('Frequency', fontweight='bold')
            ax.set_title('Distribution of Title Lengths', fontweight='bold')
            st.pyplot(fig)
    
    with col2:
        if 'abstract_word_count' in df_cleaned.columns:
            fig, ax = plt.subplots()
            # Only plot abstracts with content
            abstract_counts = df_cleaned[df_cleaned['abstract_word_count'] > 0]['abstract_word_count']
            if len(abstract_counts) > 0:
                abstract_counts.hist(bins=30, ax=ax, color='lightcoral', edgecolor='darkred')
            ax.set_xlabel('Words in Abstract', fontweight='bold')
            ax.set_ylabel('Frequency', fontweight='bold')
            ax.set_title('Distribution of Abstract Lengths', fontweight='bold')
            st.pyplot(fig)


# PAGE 3: WORD CLOUD
elif page == "💬 Word Cloud":
    st.header("Word Cloud Analysis")
    st.write("Visualization of the most frequent words in paper titles")
    
    st.markdown("---")
    
    # Get titles for word cloud
    titles_text = processor.get_titles_for_wordcloud()
    
    if titles_text:
        try:
            # Create word cloud
            wordcloud = WordCloud(
                width=1200, 
                height=600, 
                background_color='white',
                colormap='viridis',
                max_words=100
            ).generate(titles_text)
            
            fig, ax = plt.subplots(figsize=(14, 7))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            ax.set_title('Word Cloud of Paper Titles', fontsize=14, fontweight='bold', pad=20)
            
            st.pyplot(fig)
            
            st.info("💡 The size of each word represents its frequency in paper titles")
            
        except Exception as e:
            st.error(f"Error generating word cloud: {str(e)}")
    else:
        st.warning("No title data available for word cloud")
    
    st.markdown("---")
    
    # Word frequency analysis
    st.subheader("📝 Top Words in Titles")
    
    n_words = st.slider("Number of top words to display:", min_value=10, max_value=50, value=20)
    
    # Simple word frequency
    from collections import Counter
    
    # Get all words from titles
    words = []
    for title in df_cleaned['title'].dropna():
        words.extend(str(title).lower().split())
    
    # Remove common words
    common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                    'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
                    'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
                    'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these',
                    'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which',
                    'who', 'when', 'where', 'why', 'how', 'as', 'if', 'while', 'during',
                    'before', 'after', 'above', 'below', 'up', 'down', 'out', 'off', 'over',
                    'under', 'again', 'further', 'then', 'once', '-', '–', '—', ',', '.'}
    
    filtered_words = [word for word in words if word not in common_words and len(word) > 3]
    
    word_freq = Counter(filtered_words)
    top_words = dict(word_freq.most_common(n_words))
    
    if top_words:
        fig, ax = plt.subplots(figsize=(12, 6))
        words_list = list(top_words.keys())
        counts = list(top_words.values())
        
        ax.barh(words_list, counts, color='teal', edgecolor='darkslategray')
        ax.set_xlabel('Frequency', fontweight='bold')
        ax.set_title(f'Top {n_words} Words in Paper Titles', fontweight='bold')
        ax.invert_yaxis()
        ax.grid(axis='x', alpha=0.3)
        
        st.pyplot(fig)


# PAGE 4: DATA SAMPLE
elif page == "📋 Data Sample":
    st.header("Data Sample & Details")
    
    # Display sample data
    st.subheader("📋 Recent Papers Sample")
    
    n_rows = st.slider("Number of rows to display:", min_value=5, max_value=50, value=10)
    
    sample_data = processor.get_data_sample(n_rows)
    
    if sample_data is not None:
        # Display as table
        st.dataframe(sample_data, use_container_width=True)
        
        # Download option
        csv = sample_data.to_csv(index=False)
        st.download_button(
            label="📥 Download Sample as CSV",
            data=csv,
            file_name="cord19_sample.csv",
            mime="text/csv"
        )
    else:
        st.warning("No sample data available")
    
    st.markdown("---")
    
    # Data quality report
    st.subheader("🔍 Data Quality Report")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Missing Values:**")
        missing = df_cleaned.isnull().sum()
        missing_pct = (missing / len(df_cleaned)) * 100
        missing_df = pd.DataFrame({
            'Column': missing.index,
            'Count': missing.values,
            '%': missing_pct.values
        })
        missing_df = missing_df[missing_df['Count'] > 0].sort_values('Count', ascending=False)
        
        if len(missing_df) > 0:
            st.dataframe(missing_df, use_container_width=True)
        else:
            st.success("✓ No missing values!")
    
    with col2:
        st.write("**Dataset Info:**")
        info_data = {
            'Metric': [
                'Total Rows',
                'Total Columns',
                'Duplicate Titles',
                'Memory Usage'
            ],
            'Value': [
                f"{len(df_cleaned):,}",
                f"{len(df_cleaned.columns)}",
                f"{df_cleaned.duplicated(subset=['title']).sum()}",
                f"{df_cleaned.memory_usage(deep=True).sum() / 1024**2:.2f} MB"
            ]
        }
        st.dataframe(pd.DataFrame(info_data), use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray; font-size: 0.85em;'>
    <p>CORD-19 Data Explorer | Built with Streamlit | Dataset: COVID-19 Open Research Challenge</p>
</div>
""", unsafe_allow_html=True)
