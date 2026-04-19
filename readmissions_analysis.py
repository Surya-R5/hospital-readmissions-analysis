"""
Hospital Readmissions Analysis
Purpose: Analyze CMS readmissions data to identify trends and risk factors
Data Source: CMS Hospital Readmissions Reduction Program (publicly available)
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# 1. DATA LOADING AND INITIAL EXPLORATION
# ============================================================================

def load_and_validate_data(filepath):
    """Load readmissions data and perform initial quality checks"""
    print("Loading hospital readmissions data...")
    
    df = pd.read_csv(filepath)
    
    # Data quality checks
    print(f"\nDataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"Missing values:\n{df.isnull().sum()}")
    print(f"\nData types:\n{df.dtypes}")
    
    return df

# ============================================================================
# 2. EXPLORATORY DATA ANALYSIS
# ============================================================================

def analyze_readmission_trends(df):
    """Analyze readmission rates by condition and demographics"""
    
    print("\n" + "="*70)
    print("READMISSION TRENDS BY CONDITION")
    print("="*70)
    
    condition_analysis = df.groupby('condition').agg({
        'readmission_rate': ['mean', 'median', 'std', 'min', 'max'],
        'hospital_id': 'count',
        'excess_readmissions': 'sum',
        'patient_count': 'sum'
    }).round(2)
    
    print(condition_analysis.sort_values(('readmission_rate', 'mean'), ascending=False))
    
    print("\n" + "="*70)
    print("READMISSION TRENDS BY AGE GROUP")
    print("="*70)
    
    age_analysis = df.groupby('age_group').agg({
        'readmission_rate': ['mean', 'std'],
        'patient_count': 'sum',
        'excess_readmissions': 'sum'
    }).round(2)
    
    print(age_analysis)
    
    return condition_analysis, age_analysis

# ============================================================================
# 3. HIGH-RISK POPULATION IDENTIFICATION
# ============================================================================

def identify_high_risk_groups(df):
    """Identify patient groups and hospitals with highest readmission rates"""
    
    print("\n" + "="*70)
    print("HIGH-RISK HOSPITALS (Above National Average)")
    print("="*70)
    
    national_avg = df['readmission_rate'].mean()
    print(f"\nNational Average Readmission Rate: {national_avg:.2f}%")
    
    high_risk = df[df['readmission_rate'] > national_avg].sort_values(
        'excess_readmissions', ascending=False
    )[['hospital_name', 'state', 'condition', 'readmission_rate', 'excess_readmissions']].head(20)
    
    print(f"\nTop 20 High-Risk Hospitals:")
    print(high_risk)
    
    print("\n" + "="*70)
    print("READMISSION RATES BY INSURANCE TYPE")
    print("="*70)
    
    insurance_analysis = df.groupby('insurance_type').agg({
        'readmission_rate': 'mean',
        'excess_readmissions': 'sum',
        'patient_count': 'sum'
    }).round(2).sort_values('readmission_rate', ascending=False)
    
    print(insurance_analysis)
    
    return high_risk, national_avg

# ============================================================================
# 4. STATISTICAL VALIDATION
# ============================================================================

def statistical_validation(df):
    """Perform data quality and statistical validation"""
    
    print("\n" + "="*70)
    print("DATA QUALITY & STATISTICAL VALIDATION")
    print("="*70)
    
    # Check for outliers
    Q1 = df['readmission_rate'].quantile(0.25)
    Q3 = df['readmission_rate'].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df['readmission_rate'] < Q1 - 1.5*IQR) | (df['readmission_rate'] > Q3 + 1.5*IQR)]
    
    print(f"\nTotal records: {len(df)}")
    print(f"Records with missing values: {df.isnull().sum().sum()}")
    print(f"Potential outliers (IQR method): {len(outliers)}")
    print(f"Data completeness: {(1 - df.isnull().sum().sum() / (len(df)*len(df.columns))) * 100:.2f}%")
    
    # Validate rates are between 0-100
    invalid_rates = df[(df['readmission_rate'] < 0) | (df['readmission_rate'] > 100)]
    print(f"Invalid readmission rates (outside 0-100%): {len(invalid_rates)}")
    
    return outliers

# ============================================================================
# 5. PROCESS IMPROVEMENT OPPORTUNITIES
# ============================================================================

def identify_improvement_opportunities(df):
    """Identify hospitals with biggest improvement potential"""
    
    print("\n" + "="*70)
    print("PROCESS IMPROVEMENT OPPORTUNITIES")
    print("="*70)
    
    # Hospitals significantly above predicted rate
    df['improvement_gap'] = df['readmission_rate'] - df['predicted_rate']
    
    improvement_candidates = df[df['improvement_gap'] > 2].sort_values(
        'excess_readmissions', ascending=False
    )[['hospital_name', 'state', 'condition', 'improvement_gap', 'excess_readmissions']].head(15)
    
    print("\nHospitals with Highest Improvement Potential:")
    print("(Currently 2%+ above predicted rate)")
    print(improvement_candidates)
    
    # State-level summary
    state_summary = df.groupby('state').agg({
        'readmission_rate': 'mean',
        'excess_readmissions': 'sum',
        'hospital_id': 'count'
    }).round(2).sort_values('readmission_rate', ascending=False).head(10)
    
    print("\n\nTop 10 States with Highest Readmission Rates:")
    print(state_summary)
    
    return improvement_candidates, state_summary

# ============================================================================
# 6. KEY FINDINGS & BUSINESS RECOMMENDATIONS
# ============================================================================

def generate_business_summary(df, high_risk, national_avg):
    """Generate summary of findings and recommendations"""
    
    print("\n" + "="*70)
    print("KEY FINDINGS & BUSINESS RECOMMENDATIONS")
    print("="*70)
    
    total_excess = df['excess_readmissions'].sum()
    
    print(f"""
FINDING 1: READMISSION BURDEN
- National average readmission rate: {national_avg:.2f}%
- Total excess readmissions (preventable): {total_excess:.0f}
- Hospitals above benchmark: {len(df[df['readmission_rate'] > national_avg])}
- Opportunity impact: Reducing to national average could prevent {total_excess:.0f} readmissions

FINDING 2: CONDITION-SPECIFIC TRENDS
- Highest-risk conditions require targeted interventions
- Risk varies significantly by age group and insurance type
- Data-driven condition selection can maximize ROI

FINDING 3: HOSPITAL PERFORMANCE VARIATION
- Top high-risk hospitals account for {df.nlargest(20, 'excess_readmissions')['excess_readmissions'].sum():.0f} excess readmissions
- Opportunity for performance improvement programs
- Targeted training and process redesign recommended

RECOMMENDATIONS:
1. Implement readmission reduction programs in top 20 high-risk hospitals
2. Focus on conditions with highest excess readmissions
3. Tailor interventions by age group and insurance type
4. Monitor progress quarterly against national benchmarks
5. Share best practices from high-performing hospitals
    """)

# ============================================================================
# 7. MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("Hospital Readmissions Analysis - Starting Analysis")
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Load data (replace with actual filepath)
    # df = load_and_validate_data('hospital_readmissions.csv')
    
    # Note: Analysis below assumes data is loaded
    # Uncomment above line and run with actual data file
    
    print("\n✓ Analysis framework complete")
    print("✓ Ready to analyze hospital readmissions data")
    print("✓ To run: Provide CSV file path and execute")
