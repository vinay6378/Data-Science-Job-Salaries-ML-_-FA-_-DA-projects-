import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Load the dataset
df = pd.read_csv('Data Science Job Salaries.csv')

# Data Cleaning and Preprocessing
print("=== DATA CLEANING AND PREPROCESSING ===")

# Remove unnecessary index column if it exists
if 'Unnamed: 0' in df.columns:
    df = df.drop('Unnamed: 0', axis=1)

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check for duplicates
print(f"\nNumber of duplicate rows: {df.duplicated().sum()}")

# Remove duplicates if any
df = df.drop_duplicates()

# Create meaningful labels for categorical variables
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

# Add labeled columns for better visualization
df['experience_level_label'] = df['experience_level'].map(experience_labels)
df['employment_type_label'] = df['employment_type'].map(employment_labels)
df['company_size_label'] = df['company_size'].map(company_size_labels)
df['remote_work_label'] = df['remote_ratio'].map(remote_labels)

# Create salary ranges for analysis
df['salary_range'] = pd.cut(df['salary_in_usd'], 
                            bins=[0, 50000, 100000, 150000, 200000, float('inf')],
                            labels=['< $50K', '$50K-$100K', '$100K-$150K', '$150K-$200K', '>$200K'])

# Extract top job titles
top_jobs = df['job_title'].value_counts().head(10).index.tolist()
df['job_title_category'] = df['job_title'].apply(lambda x: x if x in top_jobs else 'Other')

print(f"\nDataset shape after cleaning: {df.shape}")
print(f"Date range: {df['work_year'].min()} - {df['work_year'].max()}")

# Exploratory Data Analysis
print("\n=== EXPLORATORY DATA ANALYSIS ===")

# 1. Salary Distribution Analysis
plt.figure(figsize=(15, 10))

# Overall salary distribution
plt.subplot(2, 3, 1)
sns.histplot(df['salary_in_usd'], bins=30, kde=True)
plt.title('Salary Distribution (USD)', fontsize=12, fontweight='bold')
plt.xlabel('Salary (USD)')
plt.ylabel('Frequency')
plt.gca().xaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Salary by experience level
plt.subplot(2, 3, 2)
sns.boxplot(data=df, x='experience_level_label', y='salary_in_usd')
plt.title('Salary by Experience Level', fontsize=12, fontweight='bold')
plt.xlabel('Experience Level')
plt.ylabel('Salary (USD)')
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Salary by company size
plt.subplot(2, 3, 3)
sns.boxplot(data=df, x='company_size_label', y='salary_in_usd')
plt.title('Salary by Company Size', fontsize=12, fontweight='bold')
plt.xlabel('Company Size')
plt.ylabel('Salary (USD)')
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Salary trends over years
plt.subplot(2, 3, 4)
yearly_avg = df.groupby('work_year')['salary_in_usd'].mean().reset_index()
sns.lineplot(data=yearly_avg, x='work_year', y='salary_in_usd', marker='o', linewidth=2)
plt.title('Average Salary Trend (2020-2022)', fontsize=12, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Average Salary (USD)')
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Salary by remote work ratio
plt.subplot(2, 3, 5)
sns.boxplot(data=df, x='remote_work_label', y='salary_in_usd')
plt.title('Salary by Remote Work Type', fontsize=12, fontweight='bold')
plt.xlabel('Remote Work Type')
plt.ylabel('Salary (USD)')
plt.xticks(rotation=45)
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

# Top 10 job titles by average salary
plt.subplot(2, 3, 6)
top_salary_jobs = df.groupby('job_title')['salary_in_usd'].mean().sort_values(ascending=False).head(10)
sns.barplot(x=top_salary_jobs.values, y=top_salary_jobs.index)
plt.title('Top 10 Jobs by Average Salary', fontsize=12, fontweight='bold')
plt.xlabel('Average Salary (USD)')
plt.ylabel('Job Title')
plt.gca().xaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

plt.tight_layout()
plt.savefig('salary_analysis_overview.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. Detailed Analysis by Category
plt.figure(figsize=(20, 12))

# Experience level distribution
plt.subplot(2, 4, 1)
exp_counts = df['experience_level_label'].value_counts()
plt.pie(exp_counts.values, labels=exp_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Experience Level Distribution', fontsize=12, fontweight='bold')

# Company size distribution
plt.subplot(2, 4, 2)
size_counts = df['company_size_label'].value_counts()
plt.pie(size_counts.values, labels=size_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Company Size Distribution', fontsize=12, fontweight='bold')

# Remote work distribution
plt.subplot(2, 4, 3)
remote_counts = df['remote_work_label'].value_counts()
plt.pie(remote_counts.values, labels=remote_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Remote Work Distribution', fontsize=12, fontweight='bold')

# Employment type distribution
plt.subplot(2, 4, 4)
emp_counts = df['employment_type_label'].value_counts()
plt.pie(emp_counts.values, labels=emp_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Employment Type Distribution', fontsize=12, fontweight='bold')

# Salary range distribution
plt.subplot(2, 4, 5)
salary_range_counts = df['salary_range'].value_counts()
sns.barplot(x=salary_range_counts.values, y=salary_range_counts.index)
plt.title('Salary Range Distribution', fontsize=12, fontweight='bold')
plt.xlabel('Count')
plt.ylabel('Salary Range')

# Top 10 most common job titles
plt.subplot(2, 4, 6)
top_jobs_count = df['job_title'].value_counts().head(10)
sns.barplot(x=top_jobs_count.values, y=top_jobs_count.index)
plt.title('Top 10 Most Common Jobs', fontsize=12, fontweight='bold')
plt.xlabel('Count')
plt.ylabel('Job Title')

# Geographic distribution (Top 10 countries)
plt.subplot(2, 4, 7)
top_countries = df['company_location'].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title('Top 10 Company Locations', fontsize=12, fontweight='bold')
plt.xlabel('Count')
plt.ylabel('Country')

# Year-over-year job count growth
plt.subplot(2, 4, 8)
year_counts = df['work_year'].value_counts().sort_index()
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title('Job Postings by Year', fontsize=12, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Number of Job Postings')

plt.tight_layout()
plt.savefig('detailed_distributions.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. Correlation and Advanced Analysis
plt.figure(figsize=(15, 10))

# Salary by experience level and company size
plt.subplot(2, 2, 1)
pivot_exp_size = df.pivot_table(values='salary_in_usd', index='experience_level_label', columns='company_size_label', aggfunc='mean')
sns.heatmap(pivot_exp_size, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Average Salary (USD)'})
plt.title('Average Salary: Experience vs Company Size', fontsize=12, fontweight='bold')
plt.xlabel('Company Size')
plt.ylabel('Experience Level')

# Salary by experience level and remote work
plt.subplot(2, 2, 2)
pivot_exp_remote = df.pivot_table(values='salary_in_usd', index='experience_level_label', columns='remote_work_label', aggfunc='mean')
sns.heatmap(pivot_exp_remote, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': 'Average Salary (USD)'})
plt.title('Average Salary: Experience vs Remote Work', fontsize=12, fontweight='bold')
plt.xlabel('Remote Work Type')
plt.ylabel('Experience Level')

# Salary trends by experience level over years
plt.subplot(2, 2, 3)
trend_data = df.groupby(['work_year', 'experience_level_label'])['salary_in_usd'].mean().reset_index()
sns.lineplot(data=trend_data, x='work_year', y='salary_in_usd', hue='experience_level_label', marker='o', linewidth=2)
plt.title('Salary Trends by Experience Level', fontsize=12, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Average Salary (USD)')
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
plt.legend(title='Experience Level', bbox_to_anchor=(1.05, 1), loc='upper left')

# Remote work trends over years
plt.subplot(2, 2, 4)
remote_trend = df.groupby(['work_year', 'remote_work_label']).size().unstack(fill_value=0)
remote_trend.plot(kind='bar', stacked=True, ax=plt.gca())
plt.title('Remote Work Trends (2020-2022)', fontsize=12, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Number of Jobs')
plt.legend(title='Remote Work Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig('correlation_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Statistical Summary
print("\n=== STATISTICAL SUMMARY ===")

# Salary statistics by experience level
print("\nAverage Salary by Experience Level:")
print(df.groupby('experience_level_label')['salary_in_usd'].agg(['count', 'mean', 'median', 'std', 'min', 'max']).round(2))

# Salary statistics by company size
print("\nAverage Salary by Company Size:")
print(df.groupby('company_size_label')['salary_in_usd'].agg(['count', 'mean', 'median', 'std', 'min', 'max']).round(2))

# Salary statistics by remote work type
print("\nAverage Salary by Remote Work Type:")
print(df.groupby('remote_work_label')['salary_in_usd'].agg(['count', 'mean', 'median', 'std', 'min', 'max']).round(2))

# Top paying job titles with minimum count
print("\nTop Paying Job Titles (with at least 5 occurrences):")
job_stats = df.groupby('job_title').agg({
    'salary_in_usd': ['count', 'mean', 'median', 'std']
}).round(2)
job_stats.columns = ['count', 'mean', 'median', 'std']
top_paying_jobs = job_stats[job_stats['count'] >= 5].sort_values('mean', ascending=False).head(10)
print(top_paying_jobs)

# Export cleaned data for Tableau
print("\n=== EXPORTING DATA FOR TABLEAU ===")
df.to_csv('cleaned_data_salaries.csv', index=False)
print("Cleaned dataset exported as 'cleaned_data_salaries.csv'")

# Create summary statistics file
summary_stats = {
    'total_records': len(df),
    'date_range': f"{df['work_year'].min()}-{df['work_year'].max()}",
    'average_salary': df['salary_in_usd'].mean(),
    'median_salary': df['salary_in_usd'].median(),
    'salary_std': df['salary_in_usd'].std(),
    'min_salary': df['salary_in_usd'].min(),
    'max_salary': df['salary_in_usd'].max(),
    'unique_job_titles': df['job_title'].nunique(),
    'unique_countries': df['company_location'].nunique(),
    'most_common_experience': df['experience_level_label'].mode()[0],
    'most_common_company_size': df['company_size_label'].mode()[0],
    'most_common_remote_type': df['remote_work_label'].mode()[0]
}

# Save summary statistics
import json
with open('summary_statistics.json', 'w') as f:
    json.dump(summary_stats, f, indent=4, default=str)

print("Summary statistics saved as 'summary_statistics.json'")
print("\nAnalysis complete! Files generated:")
print("1. salary_analysis_overview.png - Main salary analysis visualizations")
print("2. detailed_distributions.png - Detailed distribution analysis")
print("3. correlation_analysis.png - Correlation and trend analysis")
print("4. cleaned_data_salaries.csv - Cleaned dataset for Tableau")
print("5. summary_statistics.json - Key statistics summary")

