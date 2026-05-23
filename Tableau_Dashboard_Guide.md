# Data Science Job Salaries - Tableau Dashboard Guide

## Project Overview
This dashboard analyzes Data Science job salaries from 2020-2022, providing insights into compensation trends across different dimensions.

## Dataset Information
- **Total Records**: 607
- **Time Period**: 2020-2022
- **Average Salary**: $112,298
- **Median Salary**: $101,570
- **Salary Range**: $2,859 - $600,000

## Key Dimensions Available
1. **Experience Level**: Entry-level, Mid-level, Senior-level, Executive-level
2. **Company Size**: Small (<50), Medium (50-250), Large (>250)
3. **Remote Work**: No Remote Work, Hybrid, Fully Remote
4. **Employment Type**: Full-time, Part-time, Contract, Freelance
5. **Geographic**: Company Location, Employee Residence
6. **Job Titles**: 50+ unique roles
7. **Time**: Year (2020, 2021, 2022)

## Recommended Dashboard Layout

### Dashboard 1: Salary Overview Dashboard
**Purpose**: High-level salary trends and distributions

**Visualizations**:
1. **KPI Cards** (Top Row):
   - Average Salary
   - Median Salary  
   - Total Job Postings
   - Salary Growth Rate

2. **Salary Distribution** (Left):
   - Histogram of salary distribution
   - Box plot by experience level
   - Salary range pie chart

3. **Trend Analysis** (Right):
   - Line chart: Average salary by year
   - Area chart: Job postings by year
   - Combination: Salary trends with job volume

### Dashboard 2: Experience & Company Analysis
**Purpose**: Deep dive into experience and company factors

**Visualizations**:
1. **Experience Level Analysis** (Top):
   - Bar chart: Average salary by experience level
   - Treemap: Job count by experience level
   - Heat map: Experience vs Company Size

2. **Company Size Analysis** (Bottom):
   - Box plots: Salary distribution by company size
   - Stacked bar: Experience levels within company sizes
   - Scatter plot: Company size vs salary ranges

### Dashboard 3: Remote Work & Geographic Analysis
**Purpose**: Analyze remote work trends and geographic patterns

**Visualizations**:
1. **Remote Work Trends** (Left):
   - Pie chart: Remote work distribution
   - Line chart: Remote work adoption over years
   - Box plot: Salary by remote work type

2. **Geographic Analysis** (Right):
   - Map view: Average salary by country
   - Bar chart: Top 10 countries by job postings
   - Heat map: Salary ranges by location

### Dashboard 4: Job Title Deep Dive
**Purpose**: Analyze specific roles and career paths

**Visualizations**:
1. **Top Job Titles** (Top):
   - Bar chart: Top 10 jobs by average salary
   - Bar chart: Top 10 most common job titles
   - Bubble chart: Job titles (size = count, color = avg salary)

2. **Career Progression** (Bottom):
   - Sankey diagram: Career paths between experience levels
   - Salary progression by job title
   - Experience level distribution within job titles

## Key Insights to Highlight

### 1. Salary Growth Trends
- **2020**: $95,813 average
- **2021**: $99,854 average (+4.2%)
- **2022**: $124,522 average (+24.7%)

### 2. Experience Level Impact
- **Executive-level**: $199,392 average
- **Senior-level**: $138,617 average  
- **Mid-level**: $87,996 average
- **Entry-level**: $61,643 average

### 3. Remote Work Premium
- **Fully Remote**: $122,457 average
- **No Remote Work**: $106,355 average
- **Hybrid**: $80,823 average

### 4. Company Size Effects
- **Large (>250)**: $119,243 average
- **Medium (50-250)**: $116,905 average
- **Small (<50)**: $77,633 average

## Tableau Calculated Fields to Create

### 1. Salary Categories
```tableau
IF [salary_in_usd] < 50000 THEN "< $50K"
ELSEIF [salary_in_usd] < 100000 THEN "$50K-$100K"
ELSEIF [salary_in_usd] < 150000 THEN "$100K-$150K"
ELSEIF [salary_in_usd] < 200000 THEN "$150K-$200K"
ELSE "> $200K"
END
```

### 2. Year-over-Year Growth
```tableau
(ZN(AVG([salary_in_usd])) - LOOKUP(ZN(AVG([salary_in_usd])), -1)) 
/ ABS(LOOKUP(ZN(AVG([salary_in_usd])), -1))
```

### 3. Experience Level Sort
```tableau
CASE [experience_level]
WHEN 'EN' THEN 1
WHEN 'MI' THEN 2
WHEN 'SE' THEN 3
WHEN 'EX' THEN 4
END
```

## Filters to Include
1. **Year Range Slider**: 2020-2022
2. **Experience Level Multi-select**
3. **Company Size Multi-select**
4. **Remote Work Type Multi-select**
5. **Salary Range Slider**
6. **Country/Location Multi-select**
7. **Job Title Search**

## Color Schemes Recommendations
- **Salary**: Green gradient (low to high)
- **Experience Level**: Sequential (Entry → Executive)
- **Company Size**: Blue shades (S → M → L)
- **Remote Work**: Orange to Blue gradient
- **Years**: Sequential time colors

## Interactive Features
1. **Dashboard Actions**:
   - Click experience level to filter other charts
   - Hover over job titles for detailed stats
   - Click country to focus geographic analysis

2. **Tooltips**:
   - Job title, experience level, company size
   - Salary statistics (mean, median, range)
   - Count of positions
   - Year information

## Story Points to Create
1. **Executive Summary**: Key findings and trends
2. **Salary Evolution**: How compensation changed 2020-2022
3. **Experience Premium**: Value of seniority and expertise
4. **Remote Revolution**: Impact of remote work on salaries
5. **Geographic Insights**: Regional salary variations
6. **Career Planning**: Job title analysis and progression

## Export Options
- **PDF Reports**: For stakeholder presentations
- **Image Files**: For reports and presentations
- **Data Extracts**: For further analysis
- **Web Embedding**: For internal sharing

## Performance Considerations
- Use data extracts instead of live connections
- Optimize calculated fields
- Limit filter interactions for better performance
- Consider aggregating data for geographic views

## Next Steps
1. Connect to cleaned_data_salaries.csv
2. Build individual worksheets
3. Create dashboard layouts
4. Add interactivity and filters
5. Test performance
6. Prepare presentation materials
