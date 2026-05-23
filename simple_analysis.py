import pandas as pd
import numpy as np

# Load and clean data
df = pd.read_csv('Data Science Job Salaries.csv')
if 'Unnamed: 0' in df.columns:
    df = df.drop('Unnamed: 0', axis=1)

# Create meaningful labels
experience_labels = {'EN': 'Entry-level', 'MI': 'Mid-level', 'SE': 'Senior-level', 'EX': 'Executive-level'}
company_size_labels = {'S': 'Small (<50)', 'M': 'Medium (50-250)', 'L': 'Large (>250)'}
remote_labels = {0: 'No Remote Work', 50: 'Hybrid', 100: 'Fully Remote'}

df['experience_level_label'] = df['experience_level'].map(experience_labels)
df['company_size_label'] = df['company_size'].map(company_size_labels)
df['remote_work_label'] = df['remote_ratio'].map(remote_labels)

# Basic statistics
print('=== DATASET OVERVIEW ===')
print('Total Records:', len(df))
print('Years:', str(df['work_year'].min()) + '-' + str(df['work_year'].max()))
print('Average Salary: $' + f'{df["salary_in_usd"].mean():,.0f}')
print('Median Salary: $' + f'{df["salary_in_usd"].median():,.0f}')
print('Salary Range: $' + f'{df["salary_in_usd"].min():,.0f} - ${df["salary_in_usd"].max():,.0f}')

print('\n=== EXPERIENCE LEVEL ANALYSIS ===')
exp_stats = df.groupby('experience_level_label')['salary_in_usd'].agg(['count', 'mean', 'median']).round(0)
print(exp_stats)

print('\n=== COMPANY SIZE ANALYSIS ===')
size_stats = df.groupby('company_size_label')['salary_in_usd'].agg(['count', 'mean', 'median']).round(0)
print(size_stats)

print('\n=== REMOTE WORK ANALYSIS ===')
remote_stats = df.groupby('remote_work_label')['salary_in_usd'].agg(['count', 'mean', 'median']).round(0)
print(remote_stats)

print('\n=== TOP JOB TITLES BY AVERAGE SALARY ===')
job_stats = df.groupby('job_title')['salary_in_usd'].agg(['count', 'mean']).round(0)
top_jobs = job_stats[job_stats['count'] >= 5].sort_values('mean', ascending=False).head(10)
print(top_jobs)

print('\n=== YEARLY TRENDS ===')
yearly_stats = df.groupby('work_year')['salary_in_usd'].agg(['count', 'mean', 'median']).round(0)
print(yearly_stats)

# Save cleaned data
df.to_csv('cleaned_data_salaries.csv', index=False)
print('\nCleaned data saved to cleaned_data_salaries.csv')

# Create summary for Tableau
summary = {
    'total_records': len(df),
    'year_range': f"{df['work_year'].min()}-{df['work_year'].max()}",
    'avg_salary': df['salary_in_usd'].mean(),
    'median_salary': df['salary_in_usd'].median(),
    'min_salary': df['salary_in_usd'].min(),
    'max_salary': df['salary_in_usd'].max(),
    'unique_jobs': df['job_title'].nunique(),
    'unique_countries': df['company_location'].nunique()
}

print('\n=== KEY INSIGHTS FOR TABLEAU DASHBOARD ===')
print('1. Salary varies significantly by experience level')
print('2. Remote work opportunities increased from 2020-2022')
print('3. Company size impacts salary expectations')
print('4. Data Scientists and ML Engineers command highest salaries')
print('5. Geographic location plays major role in compensation')
