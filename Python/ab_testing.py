# Import required libraries
from database_connection import load_data
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import (
    proportion_effectsize,
    proportions_ztest,
    confint_proportions_2indep
)
import numpy as np
import math

# Load funnel data
df = load_data()

# Calculate baseline and target entry rates
baseline_rate = (df['max_stage'] >= 1).mean()
target_rate = baseline_rate + 0.03

# Calculate required sample size
effect_size = proportion_effectsize(
    target_rate, baseline_rate
)

sample_size = math.ceil(
    NormalIndPower().solve_power(
        effect_size=effect_size,
        alpha=0.05,
        power=0.80,
        ratio=1
    )
)

print("\nA/B TESTING REQUIREMENTS")
print(f"Baseline Entry Rate: {baseline_rate:.2%}")
print(f"Target Entry Rate: {target_rate:.2%}")
print(f"Orders Required Per Group: {sample_size}")
print(f"Total Orders Required: {sample_size * 2}")

# Simulate control and treatment groups
rng = np.random.default_rng(42)

control = rng.binomial(sample_size, baseline_rate)
treatment = rng.binomial(sample_size, target_rate)

control_rate = control / sample_size
treatment_rate = treatment / sample_size

# Perform hypothesis testing
z_stat, p_value = proportions_ztest(
    [treatment, control],
    [sample_size, sample_size]
)

# Calculate 95% confidence interval
lower, upper = confint_proportions_2indep(
    treatment, sample_size,
    control, sample_size,
    compare='diff',
    method='newcomb'
)

print("\nSIMULATED A/B TEST RESULTS")
print(f"Control Entry Rate: {control_rate:.2%}")
print(f"Treatment Entry Rate: {treatment_rate:.2%}")
print(f"Absolute Uplift: {(treatment_rate-control_rate)*100:.2f} pp")
print(f"P-value: {p_value:.4f}")
print(f"95% Confidence Interval: {lower*100:.2f} to {upper*100:.2f} pp")

if p_value < 0.05:
    print("Result: Statistically significant difference")
else:
    print("Result: No statistically significant difference")

# Project business impact at the target improvement
baseline_conversion = (df['max_stage'] == 5).mean()
downstream_conversion = baseline_conversion / baseline_rate

projected_conversion = target_rate * downstream_conversion

baseline_revenue = baseline_conversion * len(df) * 500
projected_revenue = projected_conversion * len(df) * 500

print("\nPROJECTED BUSINESS IMPACT")
print(f"Baseline Conversion: {baseline_conversion:.2%}")
print(f"Projected Conversion: {projected_conversion:.2%}")
print(f"Revenue Growth: {(projected_revenue/baseline_revenue-1):.2%}")
print(f"Monthly Revenue Gain: Rs. {projected_revenue-baseline_revenue:,.2f}")

print("\nNote: Simulated experiment, not actual customer results.")