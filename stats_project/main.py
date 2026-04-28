# ============================================================
# HCL Project: Statistical Tests for Quality & Productivity
# Modules: t-Test | Chi-Square | Correlation
# ============================================================

import numpy as np
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# ─────────────────────────────────────────────
# MODULE 1: Independent t-Test
# ─────────────────────────────────────────────
print("=" * 55)
print("MODULE 1: t-Test — Machine X vs Machine Y")
print("=" * 55)

machine_x = [23.4, 24.1, 22.8, 25.0, 23.7, 24.5,
             22.9, 23.6, 24.2, 23.1, 24.8, 23.3]
machine_y = [26.1, 25.4, 27.0, 26.8, 25.9, 27.3,
             26.4, 25.7, 26.9, 26.2, 27.1, 25.6]

t_stat, p_val = stats.ttest_ind(machine_x, machine_y)

print(f"Machine X Mean : {np.mean(machine_x):.2f} min")
print(f"Machine Y Mean : {np.mean(machine_y):.2f} min")
print(f"t-statistic    : {t_stat:.4f}")
print(f"p-value        : {p_val:.6f}")
print(f"Decision       : {'Reject H0 — Significant difference' if p_val < 0.05 else 'Fail to reject H0'}")

# Box Plot
fig, ax = plt.subplots(figsize=(7, 5))
bp = ax.boxplot([machine_x, machine_y],
                tick_labels=["Machine X", "Machine Y"],
                patch_artist=True, widths=0.5,
                boxprops=dict(facecolor="#AED6F1", color="#2471A3"),
                medianprops=dict(color="#1A5276", linewidth=2))
bp['boxes'][1].set_facecolor("#A9DFBF")
ax.set_title("Production Time: Machine X vs Machine Y", fontsize=13, fontweight='bold')
ax.set_ylabel("Production Time (minutes)")
ax.set_xlabel("Machine")
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig("outputs/module1_boxplot.png", dpi=150)
plt.close()
print("Graph saved → outputs/module1_boxplot.png")

# ─────────────────────────────────────────────
# MODULE 2: Chi-Square Test
# ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("MODULE 2: Chi-Square — Customer Satisfaction")
print("=" * 55)

observed = np.array([[32, 18],   # Basic
                     [45, 15],   # Standard
                     [55,  5]])  # Premium

chi2, p_chi, dof, expected = stats.chi2_contingency(observed)

print(f"Observed Table :\n{observed}")
print(f"Expected Table :\n{np.round(expected, 2)}")
print(f"Chi2 value     : {chi2:.4f}")
print(f"Degrees of Freedom: {dof}")
print(f"p-value        : {p_chi:.6f}")
print(f"Decision       : {'Reject H0 — Association exists' if p_chi < 0.05 else 'Fail to reject H0'}")

# Stacked Bar Chart
services = ['Basic', 'Standard', 'Premium']
satisfied = observed[:, 0]
not_satisfied = observed[:, 1]
x = np.arange(len(services))

fig, ax = plt.subplots(figsize=(7, 5))
ax.bar(x, satisfied, color='#2ECC71', label='Satisfied', width=0.5)
ax.bar(x, not_satisfied, bottom=satisfied, color='#E74C3C', label='Not Satisfied', width=0.5)
ax.set_xticks(x)
ax.set_xticklabels(services)
ax.set_title("Customer Satisfaction by Service Type", fontsize=13, fontweight='bold')
ax.set_ylabel("Number of Customers")
ax.set_xlabel("Service Type")
ax.legend()
ax.grid(axis='y', alpha=0.4)
for i, (s, ns) in enumerate(zip(satisfied, not_satisfied)):
    ax.text(i, s / 2, str(s), ha='center', va='center', fontweight='bold', color='white')
    ax.text(i, s + ns / 2, str(ns), ha='center', va='center', fontweight='bold', color='white')
plt.tight_layout()
plt.savefig("outputs/module2_bar.png", dpi=150)
plt.close()
print("Graph saved → outputs/module2_bar.png")

# ─────────────────────────────────────────────
# MODULE 3: Pearson Correlation
# ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("MODULE 3: Correlation — Temperature vs Defects")
print("=" * 55)

temperature = [22, 25, 28, 30, 33, 35, 37, 38, 40, 42, 36]
defects     = [3,  5,  7,  9,  11, 13, 15, 17, 20, 22, 8]

# Without outlier (Day 11)
temp_clean = temperature[:-1]
def_clean  = defects[:-1]

r, p_corr = stats.pearsonr(temp_clean, def_clean)
r_all, _  = stats.pearsonr(temperature, defects)
slope, intercept, _, _, _ = stats.linregress(temp_clean, def_clean)

print(f"r (all data)       : {r_all:.4f}")
print(f"r (outlier removed): {r:.4f}")
print(f"p-value            : {p_corr:.6f}")
print(f"R² (explained var) : {r**2:.4f}")
print(f"Direction          : Positive")
print(f"Strength           : Very Strong")
print(f"Decision           : {'Significant correlation' if p_corr < 0.05 else 'Not significant'}")

# Scatter Plot
x_line = np.linspace(min(temperature) - 1, max(temperature) + 1, 100)
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(temp_clean, def_clean, color='#2471A3', s=80, zorder=5, label='Data points')
ax.scatter([temperature[-1]], [defects[-1]], color='#E74C3C', s=100,
           marker='X', zorder=6, label=f'Outlier (Day 11 — maintenance)')
ax.plot(x_line, slope * x_line + intercept, 'r--', linewidth=1.5,
        label=f'Trend line (r = {r:.3f})')
ax.set_title("Temperature vs Product Defects", fontsize=13, fontweight='bold')
ax.set_xlabel("Temperature (°C)")
ax.set_ylabel("Defective Units")
ax.legend()
ax.grid(alpha=0.4)
plt.tight_layout()
plt.savefig("outputs/module3_scatter.png", dpi=150)
plt.close()
print("Graph saved → outputs/module3_scatter.png")

print("\n" + "=" * 55)
print("All modules complete. Check the outputs/ folder.")
print("=" * 55)
