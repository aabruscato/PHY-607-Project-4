"""
EXTRAPOLATION TUTORIAL - SOLUTION
==================================
Newton's Law of Cooling Problem
"""

import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt

# Given data
time = np.array([0, 2, 4, 6, 8, 10])  # unit is minutes
temp = np.array([500, 370, 290, 235, 200, 175])  # unit is Celsius
T_ambient = 25  # Room temperature

print("=" * 60)
print("EXTRAPOLATION SOLUTION: Newton's Law of Cooling")
print("=" * 60)

# TASK 1: Create interpolation functions with extrapolation enabled
linear_interp = interp1d(time, temp, kind='linear', fill_value='extrapolate')
cubic_interp = interp1d(time, temp, kind='cubic', fill_value='extrapolate')

print("\n✓ Interpolation functions created")


# TASK 2: Predict temperature at t = 15 minutes
t_future = 15
temp_linear_15 = linear_interp(t_future)
temp_cubic_15 = cubic_interp(t_future)

print(f"\nTemperature predictions at t = {t_future} minutes:")
print(f"  Linear interpolation:  {temp_linear_15:.1f}°C")
print(f"  Cubic interpolation:   {temp_cubic_15:.1f}°C")


# TASK 3: Find when temperature reaches 100°C
t_fine = np.linspace(0, 30, 1000)
temp_linear_fine = linear_interp(t_fine)
temp_cubic_fine = cubic_interp(t_fine)

# Find crossing points
idx_linear = np.where(temp_linear_fine <= 100)[0]
idx_cubic = np.where(temp_cubic_fine <= 100)[0]

if len(idx_linear) > 0:
    t_100_linear = t_fine[idx_linear[0]]
    print(f"\nTime to reach 100°C:")
    print(f"  Linear prediction:  {t_100_linear:.2f} minutes")
else:
    print("\nLinear extrapolation doesn't reach 100°C in the time range")

if len(idx_cubic) > 0:
    t_100_cubic = t_fine[idx_cubic[0]]
    print(f"  Cubic prediction:   {t_100_cubic:.2f} minutes")
else:
    print("\nCubic extrapolation doesn't reach 100°C in the time range")


# TASK 4: Plot the results
plt.figure(figsize=(12, 8))

# Original data
plt.scatter(time, temp, s=100, c='red', marker='o', 
            label='Measured Data', zorder=5)

# Interpolation region (0-10 minutes)
t_interp = np.linspace(0, 10, 200)
plt.plot(t_interp, linear_interp(t_interp), 'b-', linewidth=2, 
         label='Linear (interpolation)')
plt.plot(t_interp, cubic_interp(t_interp), 'g-', linewidth=2, 
         label='Cubic (interpolation)')

# Extrapolation region (10-25 minutes)
t_extrap = np.linspace(10, 25, 200)
plt.plot(t_extrap, linear_interp(t_extrap), 'b--', linewidth=2, 
         label='Linear (extrapolation)', alpha=0.7)
plt.plot(t_extrap, cubic_interp(t_extrap), 'g--', linewidth=2, 
         label='Cubic (extrapolation)', alpha=0.7)

# True physical model (Newton's Law of Cooling)
t_true = np.linspace(0, 25, 300)
T_true = T_ambient + (500 - T_ambient) * np.exp(-0.15 * t_true)
plt.plot(t_true, T_true, 'k-', linewidth=2.5, 
         label='True cooling curve', alpha=0.5)

# Mark 100°C line
plt.axhline(y=100, color='orange', linestyle=':', linewidth=2, 
            label='Safe temperature (100°C)')
plt.axhline(y=T_ambient, color='gray', linestyle=':', linewidth=1, 
            label=f'Ambient temp ({T_ambient}°C)')

# Vertical line at data boundary
plt.axvline(x=10, color='gray', linestyle='--', alpha=0.3)
plt.text(10, 450, 'Data boundary', rotation=90, va='bottom', ha='right')

plt.xlabel('Time (minutes)', fontsize=12)
plt.ylabel('Temperature (°C)', fontsize=12)
plt.title('Extrapolation in Physics: Newton\'s Law of Cooling', fontsize=14, fontweight='bold')
plt.legend(loc='best', fontsize=10)
plt.grid(True, alpha=0.3)
plt.xlim(0, 25)
plt.ylim(0, 550)

plt.tight_layout()
plt.savefig('extrapolation_results.png', dpi=150)  #might need to change this depending on where to save
print("\n✓ Plot saved as 'extrapolation_results.png'")


# Calculate true values for comparison
T_true_15 = T_ambient + (500 - T_ambient) * np.exp(-0.15 * 15)
error_linear = abs(temp_linear_15 - T_true_15)
error_cubic = abs(temp_cubic_15 - T_true_15)

print(f"\nAt t = 15 minutes:")
print(f"  True temperature:      {T_true_15:.1f}°C")
print(f"  Linear error:          {error_linear:.1f}°C")
print(f"  Cubic error:           {error_cubic:.1f}°C")



plt.show()
