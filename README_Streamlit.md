# Data Science Job Salaries - Streamlit Dashboard

## 🚀 Quick Start

### Method 1: Using the Batch File (Easiest)
1. Double-click on `run_dashboard.bat`
2. Wait for the installation to complete
3. The dashboard will open automatically in your browser

### Method 2: Manual Installation
1. Open Command Prompt or PowerShell
2. Navigate to the project directory:
   ```bash
   cd "d:\UF projects\Data Analyst & Data Science\Project 1"
   ```
3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the dashboard:
   ```bash
   streamlit run streamlit_dashboard.py
   ```

## 📊 Dashboard Features

### 🎯 Key Metrics
- **Average Salary**: Real-time calculation based on filters
- **Median Salary**: Middle value of salary distribution
- **Total Jobs**: Number of positions matching criteria
- **YoY Growth**: Year-over-year salary growth percentage

### 🎛️ Interactive Filters
- **Year Selection**: Choose specific years (2020-2022)
- **Experience Level**: Filter by career stage
- **Company Size**: Small, Medium, or Large companies
- **Remote Work**: No Remote, Hybrid, or Fully Remote
- **Salary Range**: Custom salary range slider

### 📈 Visualization Tabs

#### 1. Salary Distribution
- Salary histogram with mean/median indicators
- Salary range pie chart
- Historical salary trend line chart

#### 2. Experience Analysis
- Average salary by experience level
- Experience level distribution
- Salary box plots by experience

#### 3. Company & Remote Work
- Company size salary comparison
- Remote work salary analysis
- Experience vs Company size heatmap

#### 4. Geographic View
- Top countries by job postings
- Salary comparison by country
- Remote work trends over time

#### 5. Job Titles
- Highest paying job titles
- Most common job titles
- Job title bubble chart analysis

### 📋 Data Table
- Interactive table with filtered data
- Sortable columns
- Download filtered data as CSV

## 🎨 Dashboard Highlights

### Key Insights Displayed
- **24.7% salary growth** in 2022
- **Executive-level premium**: 223% over entry-level
- **Remote work advantage**: $16K premium for fully remote
- **Company size impact**: Large companies pay 53% more

### Interactive Features
- **Real-time filtering**: All visualizations update instantly
- **Hover information**: Detailed tooltips on charts
- **Responsive design**: Works on all screen sizes
- **Data export**: Download filtered results

## 🔧 Technical Details

### Technologies Used
- **Streamlit**: Web application framework
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations

### Data Source
- **Original Dataset**: Data Science Job Salaries.csv
- **Records**: 607 job postings
- **Time Period**: 2020-2022
- **Geography**: Global (USD conversion applied)

### Performance Features
- **Data caching**: Faster load times with `@st.cache_data`
- **Responsive charts**: Optimized for quick rendering
- **Efficient filtering**: Vectorized operations

## 📱 Browser Compatibility

The dashboard works best with:
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

## 🛠️ Troubleshooting

### Common Issues

#### Dashboard doesn't start
1. Make sure Python is installed
2. Check that you're in the correct directory
3. Verify all packages are installed

#### Charts don't display
1. Refresh the browser
2. Check internet connection (for some Plotly features)
3. Clear browser cache

#### Slow performance
1. Reduce data range with filters
2. Close other browser tabs
3. Restart the dashboard

#### Port already in use
```bash
streamlit run streamlit_dashboard.py --server.port 8502
```

### Getting Help

If you encounter issues:
1. Check the terminal for error messages
2. Ensure all data files are present
3. Verify Python version (3.8+ recommended)

## 📊 Data Dictionary

| Column | Description | Type |
|--------|-------------|------|
| work_year | Year of job posting | Integer |
| experience_level | EN=Entry, MI=Mid, SE=Senior, EX=Executive | String |
| employment_type | FT=Full-time, PT=Part-time, CT=Contract, FL=Freelance | String |
| job_title | Position title | String |
| salary | Original salary | Integer |
| salary_currency | Original currency code | String |
| salary_in_usd | Salary converted to USD | Integer |
| employee_residence | Employee's country code | String |
| remote_ratio | 0=No remote, 50=Hybrid, 100=Fully remote | Integer |
| company_location | Company's country code | String |
| company_size | S=Small, M=Medium, L=Large | String |

## 🎯 Usage Tips

### For Job Seekers
1. Use filters to see salaries for your experience level
2. Compare remote vs on-site compensation
3. Identify high-paying job titles
4. Analyze geographic salary differences

### For Employers
1. Benchmark competitive salaries
2. Analyze market trends by year
3. Compare compensation across company sizes
4. Understand remote work premium

### For Researchers
1. Export filtered data for further analysis
2. Use interactive charts for presentations
3. Explore correlations between factors
4. Track salary evolution over time

## 📈 Future Enhancements

Potential features to add:
- [ ] Predictive salary modeling
- [ ] Cost of living adjustments
- [ ] Skills-based salary analysis
- [ ] Industry-specific comparisons
- [ ] Real-time data integration

## 📞 Support

For questions or issues with the dashboard:
1. Check this README first
2. Review the terminal output
3. Consult the Streamlit documentation
4. Contact your project mentor

---

**Built by Vinay Sharma • Data Science Intern • Unified Mentor**
