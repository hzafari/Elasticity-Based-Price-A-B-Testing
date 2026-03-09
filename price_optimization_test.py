# =================================================================
# PROJECT: Elasticity-Based Price Testing for Subscription Services
# FILE: price_optimization_test.py
# =================================================================

import numpy as np
import pandas as pd
import scipy.stats as stats
import plotly.express as px
import plotly.graph_objects as go
from statsmodels.stats.power import TTestIndPower

# ---------------------------------------------------------
# 1. POWER ANALYSIS (Pre-Experiment Design)
# ---------------------------------------------------------
def run_power_analysis(effect_size=0.1, alpha=0.05, power=0.8):
    """
    Calculates the required sample size per group to detect a 
    specific effect size with 80% confidence.
    """
    analysis = TTestIndPower()
    sample_size = analysis.solve_power(effect_size=effect_size, 
                                       power=power, 
                                       alpha=alpha, 
                                       ratio=1.0)
    print(f"[POWER ANALYSIS] Required Sample Size per Group: {int(np.ceil(sample_size))}")
    return int(np.ceil(sample_size))

# ---------------------------------------------------------
# 2. DATA SIMULATION (Synthetic Dataset Generation)
# ---------------------------------------------------------
def generate_experiment_data(n_users_per_group):
    """
    Generates synthetic data for two price points: $29 and $39.
    Simulates heterogeneous treatment effects based on geography.
    """
    np.random.seed(42)
    n_total = n_users_per_group * 2
    
    data = pd.DataFrame({
        'user_id': range(n_total),
        'group': (['Control'] * n_users_per_group) + (['Variant'] * n_users_per_group),
        'region': np.random.choice(['North America', 'EMEA', 'APAC'], n_total, p=[0.5, 0.3, 0.2])
    })

    def apply_pricing_logic(row):
        # Control: $29 | Variant: $39
        if row['group'] == 'Control':
            base_cr = 0.05  # 5% Conversion Rate
            price = 29
        else:
            # Variant: Price is $39. Logic: NA is inelastic, APAC is elastic.
            region_cr_map = {'North America': 0.045, 'EMEA': 0.038, 'APAC': 0.025}
            base_cr = region_cr_map[row['region']]
            price = 39
            
        converted = np.random.binomial(1, base_cr)
        return converted * price

    data['revenue'] = data.apply(apply_pricing_logic, axis=1)
    data['converted'] = (data['revenue'] > 0).astype(int)
    return data

# ---------------------------------------------------------
# 3. STATISTICAL INFERENCE (Frequentist & Bayesian)
# ---------------------------------------------------------
def perform_analysis(df):
    """
    Calculates T-Test for Revenue and Bayesian Probability of Winning.
    """
    control = df[df['group'] == 'Control']
    variant = df[df['group'] == 'Variant']
    
    # T-test for ARPU (Average Revenue Per User)
    t_stat, p_val = stats.ttest_ind(control['revenue'], variant['revenue'], equal_var=False)
    
    # Bayesian Simulation
    # How likely is $39 better than $29 in terms of revenue?
    samples = 50000
    a_samples = np.random.beta(control['converted'].sum() + 1, len(control) - control['converted'].sum() + 1, samples) * 29
    b_samples = np.random.beta(variant['converted'].sum() + 1, len(variant) - variant['converted'].sum() + 1, samples) * 39
    
    prob_b_wins = (b_samples > a_samples).mean()
    
    return {
        "Control ARPU": control['revenue'].mean(),
        "Variant ARPU": variant['revenue'].mean(),
        "P-Value": p_val,
        "Prob_Variant_Wins": prob_b_wins,
        "Uplift": (variant['revenue'].mean() - control['revenue'].mean()) / control['revenue'].mean()
    }

# ---------------------------------------------------------
# 4. VISUALIZATION (Plotly Dashboard)
# ---------------------------------------------------------
def plot_results(df):
    """
    Generates a box plot for Revenue and a bar chart for Regional Uplift.
    """
    # Plot 1: Revenue per User Comparison
    fig1 = px.box(df[df['revenue'] > 0], x="group", y="revenue", color="group",
                 title="Revenue per Paying User: $29 vs $39",
                 points="all", notched=True)
    fig1.show()
    
    # Plot 2: Regional Elasticity (Segmented Analysis)
    reg_analysis = df.groupby(['region', 'group'])['revenue'].mean().unstack()
    reg_analysis['uplift'] = (reg_analysis['Variant'] - reg_analysis['Control']) / reg_analysis['Control']
    
    fig2 = px.bar(reg_analysis.reset_index(), x='region', y='uplift', 
                 title="Price Elasticity by Region (% Revenue Change)",
                 color='uplift', color_continuous_scale='RdYlGn')
    fig2.show()

# ---------------------------------------------------------
# MAIN EXECUTION CALLS
# ---------------------------------------------------------
if __name__ == "__main__":
    # Cell 1: Design
    required_n = run_power_analysis(effect_size=0.08)
    
    # Cell 2: Execute Simulation
    experiment_df = generate_experiment_data(n_users_per_group=required_n)
    
    # Cell 3: Analyze
    results = perform_analysis(experiment_df)
    
    print("\n" + "="*30)
    print("      FINAL REPORT      ")
    print("="*30)
    print(f"Control ARPU:   ${results['Control ARPU']:.2f}")
    print(f"Variant ARPU:   ${results['Variant ARPU']:.2f}")
    print(f"Total Uplift:   {results['Uplift']:+.2%}")
    print(f"Bayesian Prob:  {results['Prob_Variant_Wins']:.2%} chance $39 is better.")
    print("="*30)
    
    # Cell 4: Visualize
    plot_results(experiment_df)