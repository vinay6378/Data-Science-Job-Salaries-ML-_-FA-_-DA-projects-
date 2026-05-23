import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt

# Set page configuration
st.set_page_config(
    page_title="Data Science Job Salaries Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load and prepare data
@st.cache_data
def load_data():
    df = pd.read_csv('Data Science Job Salaries.csv')
    
    # Remove unnecessary column
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)
    
    # Create meaningful labels
    experience_labels = {
        'EN': 'Entry-level',
        'MI': 'Mid-level', 
        'SE': 'Senior-level',
        'EX': 'Executive-level'
    }
    
    employment_labels = {
        'FT': 'Full-time',
        'PT': 'Part-time',
        'CT': 'Contract',
        'FL': 'Freelance'
    }
    
    company_size_labels = {
        'S': 'Small (<50)',
        'M': 'Medium (50-250)',
        'L': 'Large (>250)'
    }
    
    remote_labels = {
        0: 'No Remote Work',
        50: 'Hybrid',
        100: 'Fully Remote'
    }
    
    # Add labeled columns
    df['experience_level_label'] = df['experience_level'].map(experience_labels)
    df['employment_type_label'] = df['employment_type'].map(employment_labels)
    df['company_size_label'] = df['company_size'].map(company_size_labels)
    df['remote_work_label'] = df['remote_ratio'].map(remote_labels)
    
    # Create salary ranges
    df['salary_range'] = pd.cut(df['salary_in_usd'], 
                                bins=[0, 50000, 100000, 150000, 200000, float('inf')],
                                labels=['< $50K', '$50K-$100K', '$100K-$150K', '$150K-$200K', '>$200K'])
    
    # Top job titles
    top_jobs = df['job_title'].value_counts().head(10).index.tolist()
    df['job_title_category'] = df['job_title'].apply(lambda x: x if x in top_jobs else 'Other')
    
    return df

df = load_data()

# Header
st.markdown('<h1 class="main-header">💰 Data Science Job Salaries Analysis</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666; font-size: 1.1rem;">Comprehensive Analysis of Data Science Compensation Trends (2020-2022)</p>', unsafe_allow_html=True)

# Sidebar filters
st.sidebar.markdown("## 🎛️ Filters")
st.sidebar.markdown("---")

# Year filter
selected_years = st.sidebar.multiselect(
    "Select Years",
    options=sorted(df['work_year'].unique()),
    default=sorted(df['work_year'].unique())
)

# Experience level filter
selected_experience = st.sidebar.multiselect(
    "Experience Level",
    options=sorted(df['experience_level_label'].unique()),
    default=sorted(df['experience_level_label'].unique())
)

# Company size filter
selected_company_size = st.sidebar.multiselect(
    "Company Size",
    options=sorted(df['company_size_label'].unique()),
    default=sorted(df['company_size_label'].unique())
)

# Remote work filter
selected_remote = st.sidebar.multiselect(
    "Remote Work Type",
    options=sorted(df['remote_work_label'].unique()),
    default=sorted(df['remote_work_label'].unique())
)

# Salary range filter
salary_min, salary_max = st.sidebar.slider(
    "Salary Range (USD)",
    min_value=int(df['salary_in_usd'].min()),
    max_value=int(df['salary_in_usd'].max()),
    value=(int(df['salary_in_usd'].min()), int(df['salary_in_usd'].max())),
    step=5000
)

# Apply filters
filtered_df = df[
    (df['work_year'].isin(selected_years)) &
    (df['experience_level_label'].isin(selected_experience)) &
    (df['company_size_label'].isin(selected_company_size)) &
    (df['remote_work_label'].isin(selected_remote)) &
    (df['salary_in_usd'].between(salary_min, salary_max))
]

# Key Metrics Section
st.markdown("## 📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_salary = filtered_df['salary_in_usd'].mean()
    st.metric(
        "Average Salary",
        f"${avg_salary:,.0f}",
        delta=f"{((avg_salary - df['salary_in_usd'].mean()) / df['salary_in_usd'].mean() * 100):+.1f}% vs overall"
    )

with col2:
    median_salary = filtered_df['salary_in_usd'].median()
    st.metric(
        "Median Salary",
        f"${median_salary:,.0f}"
    )

with col3:
    total_jobs = len(filtered_df)
    st.metric(
        "Total Jobs",
        f"{total_jobs:,}",
        delta=f"{total_jobs - len(df):+,}"
    )

with col4:
    salary_growth = filtered_df.groupby('work_year')['salary_in_usd'].mean().pct_change().iloc[-1] * 100
    st.metric(
        "YoY Growth",
        f"{salary_growth:+.1f}%" if not pd.isna(salary_growth) else "N/A"
    )

# Overview Insights
st.markdown("## 🎯 Key Insights")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Salary Growth Trend</h4>
        <p>• 2020: $95,813 average</p>
        <p>• 2021: $99,854 average (+4.2%)</p>
        <p>• 2022: $124,522 average (+24.7%)</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="insight-box">
        <h4>🎯 Experience Premium</h4>
        <p>• Executive: $199,392 (+223%)</p>
        <p>• Senior: $138,617 (+125%)</p>
        <p>• Mid-level: $87,996 (+43%)</p>
        <p>• Entry: $61,643 (baseline)</p>
    </div>
    """, unsafe_allow_html=True)

# Visualizations
st.markdown("## 📈 Visual Analytics")

# Tabs for different views
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Salary Distribution", "Experience Analysis", "Company & Remote", "Geographic View", "Job Titles"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        # Salary Distribution Histogram
        fig_hist = px.histogram(
            filtered_df, 
            x='salary_in_usd', 
            nbins=30,
            title='Salary Distribution',
            labels={'salary_in_usd': 'Salary (USD)', 'count': 'Number of Jobs'}
        )
        fig_hist.add_vline(x=filtered_df['salary_in_usd'].mean(), line_dash="dash", 
                          line_color="red", annotation_text=f"Mean: ${filtered_df['salary_in_usd'].mean():,.0f}")
        fig_hist.add_vline(x=filtered_df['salary_in_usd'].median(), line_dash="dash", 
                          line_color="green", annotation_text=f"Median: ${filtered_df['salary_in_usd'].median():,.0f}")
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        # Salary Range Pie Chart
        salary_range_counts = filtered_df['salary_range'].value_counts()
        fig_pie = px.pie(
            values=salary_range_counts.values,
            names=salary_range_counts.index,
            title='Salary Range Distribution'
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Salary Trend Over Time
    fig_trend = px.line(
        filtered_df.groupby('work_year')['salary_in_usd'].mean().reset_index(),
        x='work_year',
        y='salary_in_usd',
        title='Average Salary Trend (2020-2022)',
        markers=True,
        labels={'work_year': 'Year', 'salary_in_usd': 'Average Salary (USD)'}
    )
    fig_trend.update_traces(line=dict(width=4), marker=dict(size=10))
    st.plotly_chart(fig_trend, use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        # Salary by Experience Level
        exp_salary = filtered_df.groupby('experience_level_label')['salary_in_usd'].agg(['mean', 'median', 'count']).reset_index()
        exp_salary = exp_salary.sort_values('mean', ascending=False)
        
        fig_exp = px.bar(
            exp_salary,
            x='experience_level_label',
            y='mean',
            title='Average Salary by Experience Level',
            labels={'experience_level_label': 'Experience Level', 'mean': 'Average Salary (USD)'},
            text='mean'
        )
        fig_exp.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        st.plotly_chart(fig_exp, use_container_width=True)
    
    with col2:
        # Experience Level Distribution
        exp_counts = filtered_df['experience_level_label'].value_counts()
        fig_exp_dist = px.pie(
            values=exp_counts.values,
            names=exp_counts.index,
            title='Experience Level Distribution'
        )
        st.plotly_chart(fig_exp_dist, use_container_width=True)
    
    # Salary Box Plot by Experience
    fig_box = px.box(
        filtered_df,
        x='experience_level_label',
        y='salary_in_usd',
        title='Salary Distribution by Experience Level',
        labels={'experience_level_label': 'Experience Level', 'salary_in_usd': 'Salary (USD)'}
    )
    fig_box.update_xaxes(categoryorder='array', 
                        categoryarray=['Entry-level', 'Mid-level', 'Senior-level', 'Executive-level'])
    st.plotly_chart(fig_box, use_container_width=True)

with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        # Company Size Analysis
        company_salary = filtered_df.groupby('company_size_label')['salary_in_usd'].mean().reset_index()
        company_salary = company_salary.sort_values('salary_in_usd', ascending=False)
        
        fig_company = px.bar(
            company_salary,
            x='company_size_label',
            y='salary_in_usd',
            title='Average Salary by Company Size',
            labels={'company_size_label': 'Company Size', 'salary_in_usd': 'Average Salary (USD)'},
            text='salary_in_usd'
        )
        fig_company.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        st.plotly_chart(fig_company, use_container_width=True)
    
    with col2:
        # Remote Work Analysis
        remote_salary = filtered_df.groupby('remote_work_label')['salary_in_usd'].mean().reset_index()
        remote_salary = remote_salary.sort_values('salary_in_usd', ascending=False)
        
        fig_remote = px.bar(
            remote_salary,
            x='remote_work_label',
            y='salary_in_usd',
            title='Average Salary by Remote Work Type',
            labels={'remote_work_label': 'Remote Work Type', 'salary_in_usd': 'Average Salary (USD)'},
            text='salary_in_usd'
        )
        fig_remote.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        st.plotly_chart(fig_remote, use_container_width=True)
    
    # Heatmap: Experience vs Company Size
    pivot_data = filtered_df.pivot_table(
        values='salary_in_usd',
        index='experience_level_label',
        columns='company_size_label',
        aggfunc='mean'
    )
    
    fig_heatmap = px.imshow(
        pivot_data,
        title='Average Salary: Experience Level vs Company Size',
        labels=dict(x="Company Size", y="Experience Level", color="Avg Salary (USD)"),
        color_continuous_scale='Viridis'
    )
    fig_heatmap.update_xaxes(categoryorder='array', 
                            categoryarray=['Small (<50)', 'Medium (50-250)', 'Large (>250)'])
    fig_heatmap.update_yaxes(categoryorder='array', 
                            categoryarray=['Entry-level', 'Mid-level', 'Senior-level', 'Executive-level'])
    st.plotly_chart(fig_heatmap, use_container_width=True)

with tab4:
    col1, col2 = st.columns(2)
    
    with col1:
        # Top Countries by Job Count
        top_countries = filtered_df['company_location'].value_counts().head(10)
        fig_countries = px.bar(
            x=top_countries.values,
            y=top_countries.index,
            orientation='h',
            title='Top 10 Countries by Job Postings',
            labels={'x': 'Number of Jobs', 'y': 'Country'}
        )
        st.plotly_chart(fig_countries, use_container_width=True)
    
    with col2:
        # Salary by Country (Top 10)
        country_salary = filtered_df.groupby('company_location')['salary_in_usd'].agg(['mean', 'count']).reset_index()
        country_salary = country_salary[country_salary['count'] >= 5].sort_values('mean', ascending=False).head(10)
        
        fig_country_salary = px.bar(
            country_salary,
            x='mean',
            y='company_location',
            orientation='h',
            title='Average Salary by Country (Min 5 Jobs)',
            labels={'mean': 'Average Salary (USD)', 'company_location': 'Country'}
        )
        st.plotly_chart(fig_country_salary, use_container_width=True)
    
    # Remote Work Trends by Year
    remote_trend = filtered_df.groupby(['work_year', 'remote_work_label']).size().reset_index(name='count')
    fig_remote_trend = px.line(
        remote_trend,
        x='work_year',
        y='count',
        color='remote_work_label',
        title='Remote Work Trends Over Years',
        markers=True,
        labels={'work_year': 'Year', 'count': 'Number of Jobs', 'remote_work_label': 'Remote Work Type'}
    )
    st.plotly_chart(fig_remote_trend, use_container_width=True)

with tab5:
    col1, col2 = st.columns(2)
    
    with col1:
        # Top Paying Job Titles
        job_salary = filtered_df.groupby('job_title')['salary_in_usd'].agg(['mean', 'count']).reset_index()
        job_salary = job_salary[job_salary['count'] >= 5].sort_values('mean', ascending=False).head(10)
        
        fig_top_jobs = px.bar(
            job_salary,
            x='mean',
            y='job_title',
            orientation='h',
            title='Top 10 Highest Paying Job Titles (Min 5 Jobs)',
            labels={'mean': 'Average Salary (USD)', 'job_title': 'Job Title'}
        )
        st.plotly_chart(fig_top_jobs, use_container_width=True)
    
    with col2:
        # Most Common Job Titles
        common_jobs = filtered_df['job_title'].value_counts().head(10)
        fig_common_jobs = px.bar(
            x=common_jobs.values,
            y=common_jobs.index,
            orientation='h',
            title='Top 10 Most Common Job Titles',
            labels={'x': 'Number of Jobs', 'y': 'Job Title'}
        )
        st.plotly_chart(fig_common_jobs, use_container_width=True)
    
    # Job Title Bubble Chart
    job_bubble = filtered_df.groupby('job_title').agg({
        'salary_in_usd': 'mean',
        'job_title': 'count'
    }).rename(columns={'job_title': 'count'}).reset_index()
    job_bubble = job_bubble[job_bubble['count'] >= 3].head(15)
    
    fig_bubble = px.scatter(
        job_bubble,
        x='count',
        y='salary_in_usd',
        size='count',
        hover_name='job_title',
        title='Job Title Analysis (Size = Number of Positions)',
        labels={'count': 'Number of Positions', 'salary_in_usd': 'Average Salary (USD)'}
    )
    st.plotly_chart(fig_bubble, use_container_width=True)

# Detailed Data Table
st.markdown("## 📋 Detailed Data Table")
st.markdown("Interactive table with filtered data. Click column headers to sort.")

# Display data table with options
data_display = filtered_df[['work_year', 'experience_level_label', 'job_title', 
                            'company_size_label', 'remote_work_label', 'salary_in_usd', 
                            'company_location']].copy()
data_display.columns = ['Year', 'Experience', 'Job Title', 'Company Size', 
                       'Remote Work', 'Salary (USD)', 'Location']

st.dataframe(
    data_display,
    use_container_width=True,
    hide_index=True
)

# Download filtered data
st.markdown("## 📥 Download Data")
csv = filtered_df.to_csv(index=False)
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name='filtered_data_science_salaries.csv',
    mime='text/csv'
)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p><strong>Data Science Job Salaries Dashboard</strong></p>
    <p>Analysis of 607+ data science positions from 2020-2022</p>
    <p>Built with Streamlit • Data Source: Kaggle</p>
</div>
""", unsafe_allow_html=True)
