# Import funnel dataset from PostgreSQL
# Import funnel dataset from PostgreSQL
from database_connection import load_data

df = load_data()
# Calculate orders reaching each funnel stage
total_orders = len(df)
workflow_entered = (df['max_stage'] >= 1).sum()
login_attempted = (df['max_stage'] >= 2).sum()
bank_connected = (df['max_stage'] >= 3).sum()
verification_completed = (df['max_stage'] >= 4).sum()
completed_orders = (df['max_stage'] == 5).sum()
# Display baseline order counts
print("Total Orders:", total_orders)
print("Workflow Entered:", workflow_entered)
print("Bank Login Attempted:", login_attempted)
print("Bank Connected:", bank_connected)
print("Verification Completed:", verification_completed)
print("Completed Orders:", completed_orders)

# Calculate baseline stage conversion rates
entry_rate = workflow_entered / total_orders
login_rate = login_attempted / workflow_entered
connection_rate = bank_connected / login_attempted
verification_rate = verification_completed / bank_connected
completion_rate = completed_orders / verification_completed
overall_rate = completed_orders / total_orders

print("\nBaseline Conversion Rates")
print(f"Workflow Entry Rate: {entry_rate:.2%}")
print(f"Bank Login Rate: {login_rate:.2%}")
print(f"Bank Connection Rate: {connection_rate:.2%}")
print(f"Verification Rate: {verification_rate:.2%}")
print(f"Order Completion Rate: {completion_rate:.2%}")
print(f"Overall Conversion Rate: {overall_rate:.2%}")

# Calculate baseline revenue
revenue_per_order = 500
days = 30

baseline_revenue = completed_orders * revenue_per_order
daily_revenue = baseline_revenue / days

print("\nBaseline Revenue")
print(f"Monthly Revenue: Rs. {baseline_revenue:,.2f}")
print(f"Daily Revenue: Rs. {daily_revenue:,.2f}")

# Calculate revenue impact of stage-wise improvements
import pandas as pd

rates = {
    "Workflow Entry": entry_rate,
    "Bank Login": login_rate,
    "Bank Connection": connection_rate,
    "Verification": verification_rate,
    "Order Completion": completion_rate
}

results = []

for stage, rate in rates.items():

    # Simulate a one-percentage-point improvement
    new_orders = completed_orders * (rate + 0.01) / rate
    extra_orders = new_orders - completed_orders
    extra_revenue = extra_orders * revenue_per_order

    results.append({
        "Stage": stage,
        "Extra Orders": round(extra_orders, 2),
        "Monthly Revenue Gain": round(extra_revenue, 2),
        "Daily Revenue Gain": round(extra_revenue / days, 2)
    })

impact = pd.DataFrame(results)
impact = impact.sort_values("Daily Revenue Gain", ascending=False)

print("\nRevenue Optimization Opportunities")
print(impact.to_string(index=False))

# Visualize revenue optimization opportunities
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))

bars = plt.barh(
    impact["Stage"],
    impact["Daily Revenue Gain"],
    color="teal"
)

plt.bar_label(bars, fmt="%.2f", padding=5)
plt.gca().invert_yaxis()

plt.xlabel("Additional Daily Revenue (Rs.)")
plt.title("Revenue Impact of 1 Percentage Point Improvement")
plt.xlim(0, 600)

plt.tight_layout()
plt.savefig("revenue_optimization.png", dpi=300)
plt.show()

# Estimate combined revenue improvement

improved_entry = entry_rate + 0.01
improved_connection = connection_rate + 0.01

# Calculate expected completed orders
new_orders = (
    total_orders * improved_entry * login_rate *
    improved_connection * verification_rate * completion_rate
)

new_revenue = new_orders * 500
revenue_gain = new_revenue - (completed_orders * 500)

print("\nCombined Revenue Improvement")
print(f"Expected Completed Orders: {new_orders:.0f}")
print(f"New Conversion Rate: {new_orders / total_orders:.2%}")
print(f"Projected Monthly Revenue: Rs. {new_revenue:,.2f}")
print(f"Additional Monthly Revenue: Rs. {revenue_gain:,.2f}")
print(f"Additional Daily Revenue: Rs. {revenue_gain / 30:,.2f}")

# Export revenue optimization results to Power BI
impact.to_csv("revenue_optimization.csv", index=False)