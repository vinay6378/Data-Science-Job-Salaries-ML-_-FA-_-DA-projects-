# Tableau Dashboard Implementation - Step-by-Step Guide

## Preparation Steps

### 1. Set Up Your Data
1. Open Tableau Desktop
2. Connect to `cleaned_data_salaries.csv` (created in our analysis)
3. Verify data types:
   - `work_year`: Number (Integer)
   - `salary_in_usd`: Number (Decimal)
   - `remote_ratio`: Number (Integer)
   - All other fields: String

### 2. Create Calculated Fields
Go to Analysis → Create Calculated Field and create these:

#### Salary Category
```
IF [salary_in_usd] < 50000 THEN "< $50K"
ELSEIF [salary_in_usd] < 100000 THEN "$50K-$100K"
ELSEIF [salary_in_usd] < 150000 THEN "$100K-$150K"
ELSEIF [salary_in_usd] < 200000 THEN "$150K-$200K"
ELSE "> $200K"
END
```

#### Experience Level Order
```
CASE [experience_level]
WHEN 'EN' THEN 1
WHEN 'MI' THEN 2
WHEN 'SE' THEN 3
WHEN 'EX' THEN 4
END
```

#### Company Size Order
```
CASE [company_size]
WHEN 'S' THEN 1
WHEN 'M' THEN 2
WHEN 'L' THEN 3
END
```

#### YoY Salary Growth
```
(ZN(AVG([salary_in_usd])) - LOOKUP(ZN(AVG([salary_in_usd])), -1)) 
/ ABS(LOOKUP(ZN(AVG([salary_in_usd])), -1))
```

## Dashboard 1: Salary Overview

### Worksheet 1: KPI Cards
1. **Average Salary KPI**:
   - Drag `salary_in_usd` to Text
   - Right-click → Measure → Average
   - Format as Currency
   - Add "Average Salary" as title

2. **Median Salary KPI**:
   - Drag `salary_in_usd` to Text
   - Right-click → Measure → Median
   - Format as Currency
   - Add "Median Salary" as title

3. **Total Jobs KPI**:
   - Drag `job_title` to Text
   - Right-click → Measure → Count
   - Add "Total Job Postings" as title

4. **Salary Range KPI**:
   - Create calculated field: `STR(MIN([salary_in_usd])) + " - " + STR(MAX([salary_in_usd]))`
   - Format as Currency
   - Add "Salary Range" as title

### Worksheet 2: Salary Distribution
1. **Histogram**:
   - Drag `salary_in_usd` to Columns
   - Drag `Number of Records` to Rows
   - Right-click `salary_in_usd` → Create → Bins
   - Set bin size to 25000
   - Add reference lines for mean and median

2. **Salary by Experience**:
   - Drag `experience_level_label` to Columns
   - Drag `salary_in_usd` to Rows
   - Change to Box Plot
   - Sort by Experience Level Order

3. **Salary Range Pie Chart**:
   - Drag `Salary Category` to Color
   - Drag `Number of Records` to Angle
   - Add percentage labels

### Worksheet 3: Trend Analysis
1. **Salary Trend Line**:
   - Drag `work_year` to Columns
   - Drag `salary_in_usd` to Rows
   - Change to Line chart
   - Add trend line
   - Format axis as Currency

2. **Job Postings Trend**:
   - Drag `work_year` to Columns
   - Drag `Number of Records` to Rows
   - Change to Area chart
   - Add labels

## Dashboard 2: Experience & Company Analysis

### Worksheet 4: Experience Analysis
1. **Salary by Experience Bar Chart**:
   - Drag `experience_level_label` to Columns
   - Drag `salary_in_usd` to Rows
   - Change to Bar chart
   - Sort by Experience Level Order
   - Add data labels

2. **Experience Treemap**:
   - Drag `experience_level_label` to Detail
   - Drag `Number of Records` to Size
   - Drag `AVG(salary_in_usd)` to Color
   - Add labels

3. **Experience vs Company Size Heatmap**:
   - Drag `experience_level_label` to Columns
   - Drag `company_size_label` to Rows
   - Drag `AVG(salary_in_usd)` to Text
   - Drag `AVG(salary_in_usd)` to Color
   - Format as Currency

### Worksheet 5: Company Size Analysis
1. **Salary by Company Size Box Plots**:
   - Drag `company_size_label` to Columns
   - Drag `salary_in_usd` to Rows
   - Change to Box Plot
   - Sort by Company Size Order

2. **Experience within Company Size**:
   - Drag `company_size_label` to Columns
   - Drag `experience_level_label` to Color
   - Drag `Number of Records` to Size
   - Change to Stacked Bar

## Dashboard 3: Remote Work & Geographic Analysis

### Worksheet 6: Remote Work Analysis
1. **Remote Work Distribution**:
   - Drag `remote_work_label` to Color
   - Drag `Number of Records` to Angle
   - Create Pie Chart
   - Add percentage labels

2. **Remote Work Trends**:
   - Drag `work_year` to Columns
   - Drag `remote_work_label` to Color
   - Drag `Number of Records` to Rows
   - Change to Line chart

3. **Salary by Remote Work Type**:
   - Drag `remote_work_label` to Columns
   - Drag `salary_in_usd` to Rows
   - Change to Box Plot

### Worksheet 7: Geographic Analysis
1. **World Map**:
   - Drag `company_location` to Detail
   - Drag `AVG(salary_in_usd)` to Color
   - Change to Map view
   - Set color scale

2. **Top Countries Bar Chart**:
   - Drag `company_location` to Rows
   - Drag `Number of Records` to Columns
   - Filter to top 10 countries
   - Sort descending

## Dashboard 4: Job Title Analysis

### Worksheet 8: Top Job Titles
1. **Highest Paying Jobs**:
   - Drag `job_title` to Rows
   - Drag `AVG(salary_in_usd)` to Columns
   - Filter to jobs with ≥5 postings
   - Sort descending
   - Format as Currency

2. **Most Common Jobs**:
   - Drag `job_title` to Rows
   - Drag `Number of Records` to Columns
   - Filter to top 10
   - Sort descending

3. **Job Title Bubble Chart**:
   - Drag `job_title` to Detail
   - Drag `Number of Records` to Size
   - Drag `AVG(salary_in_usd)` to Color
   - Filter to top 15 jobs

## Dashboard Assembly

### Create Dashboard 1: Salary Overview
1. **Layout**: Use Tiled layout
2. **Size**: 1400 x 900 pixels
3. **Components**:
   - Top: 4 KPI cards in horizontal layout
   - Bottom left: Salary Distribution (3 charts vertical)
   - Bottom right: Trend Analysis (2 charts vertical)

### Create Dashboard 2: Experience & Company
1. **Layout**: Tiled
2. **Components**:
   - Top: Experience Analysis (3 charts)
   - Bottom: Company Size Analysis (2 charts)

### Create Dashboard 3: Remote & Geographic
1. **Layout**: Tiled
2. **Components**:
   - Left: Remote Work Analysis (3 charts vertical)
   - Right: Geographic Analysis (2 charts vertical)

### Create Dashboard 4: Job Titles
1. **Layout**: Tiled
2. **Components**:
   - Top: Job Title Analysis (3 charts)
   - Bottom: Career insights (to be added later)

## Filters and Interactions

### Add Global Filters
1. **Year Filter**:
   - Drag `work_year` to Filters
   - Set as Range filter
   - Apply to all worksheets

2. **Experience Level Filter**:
   - Drag `experience_level_label` to Filters
   - Set as Multiple Values filter
   - Apply to relevant worksheets

3. **Salary Range Filter**:
   - Drag `salary_in_usd` to Filters
   - Set as Range filter
   - Apply to all worksheets

### Create Dashboard Actions
1. **Menu → Actions → Add Action → Filter**:
   - Name: "Filter by Experience Level"
   - Source: Experience charts
   - Target: All relevant charts
   - Action: Select

2. **Menu → Actions → Add Action → Highlight**:
   - Name: "Highlight Job Titles"
   - Source: Job title charts
   - Target: All charts
   - Action: Select

## Styling and Formatting

### Color Schemes
- **Salary**: Green sequential (light to dark green)
- **Experience**: Blue sequential (light to dark blue)
- **Company Size**: Orange sequential
- **Remote Work**: Purple to orange gradient

### Fonts
- **Titles**: Tableau Medium, 12pt, bold
- **Labels**: Tableau Book, 10pt
- **Tooltips**: Tableau Book, 9pt

### Tooltips
Customize tooltips to show:
- Job title
- Experience level
- Company size
- Salary statistics
- Count of positions

## Testing and Validation

### Data Validation
1. **Check totals**: Sum of individual charts equals overall totals
2. **Verify calculations**: Double-check all calculated fields
3. **Test filters**: Ensure filters work correctly across all charts

### Performance Testing
1. **Load time**: Dashboard should load within 5 seconds
2. **Filter response**: Filters should update within 2 seconds
3. **Memory usage**: Monitor for excessive memory consumption

## Export and Sharing

### Export Options
1. **PDF**: For presentations and reports
2. **Image**: PNG for documents
3. **Workbook**: For sharing with other Tableau users
4. **Web Embed**: For internal sharing

### Publishing
1. **Tableau Server/Online**: For enterprise sharing
2. **Tableau Public**: For public sharing (remove sensitive data)
3. **Static Images**: For email and documents

## Final Review Checklist

### Content Review
- [ ] All key insights are visible
- [ ] Data is accurate and up-to-date
- [ ] Charts are properly labeled
- [ ] Color schemes are consistent

### Usability Review
- [ ] Filters work correctly
- [ ] Dashboard is responsive
- [ ] Tooltips provide useful information
- [ ] Navigation is intuitive

### Performance Review
- [ ] Dashboard loads quickly
- [ ] Filters respond promptly
- [ ] No memory issues
- [ ] Works on different screen sizes

## Next Steps

1. **Present to stakeholders**: Walk through key findings
2. **Gather feedback**: Collect suggestions for improvements
3. **Iterate**: Make necessary adjustments
4. **Maintain**: Update data regularly
5. **Expand**: Add additional analysis as needed

This comprehensive guide will help you create professional, insightful Tableau dashboards that effectively communicate the data science salary trends and insights.
