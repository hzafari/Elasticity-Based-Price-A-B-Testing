## Elasticity-Based Price Testing for Subscription Services

This project demonstrates how to design and analyze a pricing experiment for a subscription product using A/B testing, statistical inference, and Bayesian analysis.

The goal is to determine whether increasing the subscription price from $29 to $39 leads to higher revenue per user.

The project simulates a realistic scenario where different regions respond differently to price changes, capturing price elasticity effects.

## === Project Workflow ===

The experiment follows a typical data science experimentation pipeline:

1-Power Analysis – Determine required sample size
2-Synthetic Data Generation – Simulate experiment data
3-Hypothesis Testing – Evaluate statistical significance
4-Bayesian Simulation – Estimate probability that the new price wins
5-Visualization – Compare revenue distributions and regional effects

## === Problem Statement ===

Subscription businesses frequently face this question:

### If we increase the subscription price, will total revenue increase or decrease?

Higher prices may reduce conversions, but if the revenue gained per customer compensates for that drop, the overall revenue may increase.

This project evaluates the following pricing experiment:

Group	    Price
-----------------
Control	    $29
Variant	    $39

The objective is to determine whether the $39 price generates higher average revenue per user.

## === Experiment Design ===

Users are randomly assigned to one of two groups:

Group	                Description
----------------------------------------------
Control	             see subscription price $29
Variant	             see subscription price $39

Each user either:

    - Converts (subscribes)
    - Does not convert

Revenue per user is calculated as:

Revenue = Price × Conversion

Example:

User	Price	Converted	Revenue
--------------------------------------
1	    29	        Yes	    29
2	    39	        No	    0
3	    39	        Yes	    39


=========  Step 1 — Power Analysis =========

Before running the experiment, we estimate how many users are required to detect a meaningful difference.

Parameters used:

Parameter	                    Value
-----------------------------------------
Significance Level (α)      	0.05
Statistical Power	            0.80
Expected Effect Size	        0.08


So we required sample size per Group: 2450

This means:

2450 users in Control
2450 users in Variant


========= Step 2 — Synthetic Data Generation =========

Since this is a demonstration project, we generate synthetic experiment data.

Each user record contains:

user_id
group
region
conversion
revenue

Users are assigned to regions:

- North America
- EMEA
- APAC

Conversion probabilities vary by region to simulate price elasticity.

Example:

Region	        Conversion Rate ($39)
--------------------------------------
North America	        4.5%
EMEA	                3.8%
APAC	                2.5%

This reflects real-world behavior where some markets are more price sensitive.

========= Step 3 — Hypothesis Testing =========

We test whether the new price increases revenue.

Null Hypothesis (H0)
 #### Average Revenue per User ($29) = Average Revenue per User ($39)


Alternative Hypothesis (H1)
#### Average Revenue per User ($39) ≠ Average Revenue per User ($29)

## === Statistical method used: ===

Two-sample t-test

Python implementation:

stats.ttest_ind(control_revenue, variant_revenue)

Decision rule:

If p-value < 0.05 → statistically significant


========= Step 4 — Bayesian Simulation =========

In addition to traditional hypothesis testing, we estimate:

What is the probability that the $39 price performs better?

We simulate 50,000 posterior samples of conversion rates and compare expected revenues.

Example result:

Probability Variant Wins: 72%

This means there is a 72% probability that the $39 price generates higher revenue.

========= Step 5 — Results =========

Final metrics include:

Metric	                                Description
------------------------------------------------------------
Control ARPU	                Revenue per user at $29
Variant ARPU	                Revenue per user at $39
Uplift	                        Percentage revenue increase
P-value	                        Statistical significance
Bayesian Probability	        Probability $39 performs better



output:
==============================
        FINAL REPORT
==============================
Control ARPU:   $1.47
Variant ARPU:   $1.62
Total Uplift:   +10.2%
Bayesian Prob:  71% chance $39 is better
==============================

## Interpretation:

The higher price increases revenue per user

The experiment suggests the price increase is beneficial


## === Visualizations ===

The project generates interactive Plotly visualizations.

Revenue Distribution

A box plot comparing revenue for both pricing groups.

$29 vs $39 revenue distribution
Regional Elasticity

A bar chart showing revenue uplift by region.

Example interpretation:

Region	Uplift
North America	Positive
EMEA	Neutral
APAC	Negative

This reveals regional price sensitivity.

## === How to Run ====
Install dependencies
pip install numpy pandas scipy plotly statsmodels
Run the experiment
python price_optimization_test.py

The program will:

Run power analysis
Generate experiment data
Perform statistical tests
Print the final report

Display visualizations

# === Concepts Demonstrated ===

This project demonstrates key data science and experimentation concepts:

A/B testing
Price elasticity
Power analysis
Hypothesis testing
Bayesian inference
Revenue per user analysis
Segment-level analysis

