"""
EXTRAPOLATION TUTORIAL
================================================================

WHAT IS EXTRAPOLATION?
----------------------
Extrapolation is the process of estimating values OUTSIDE the range of known 
data points. This is different from interpolation, which estimates values 
BETWEEN known data points.

In scipy, we use the same interpolation functions, but we extrapolate by:
1. Setting fill_value='extrapolate' in the interpolation function
2. Evaluating the function at points outside the original data range

KEY INTERPOLATION METHODS IN SCIPY:
-----------------------------------
1. Linear interpolation (kind='linear'): Extends the line from the endpoints
2. Polynomial interpolation (kind=2,3,etc): Uses polynomial fits
3. Cubic splines (kind='cubic'): Smooth curves through data points

WARNING: Extrapolation does not work a lot of the times, so do keep it in mind before
you use it.

Why Extrapolation Matters
----------------------------------------------
Physicists often need to:
Predict behavior at extreme conditions (very high/low temperatures, pressures, inside black holes)
Estimate unmeasured quantities from limited experimental data (have the data for a certain wavelength of light but want to predict 
the behavior at a different wavelength)
Forecast future states of a system based on current trends(stock market; not physics but some physicists do switch to it)
Understand limiting behavior of physical systems

Examples in physics:
Stellar astrophysics: Predicting properties of stars from observed data
Thermodynamics: Estimating heat capacity at unmeasured temperatures
Decay processes: Predicting when radioactive materials reach safe levels
Climate science: Projecting temperature changes


PROBLEM: Newton's Law of Cooling
=================================

You were cooking, and somehow ended up baking a spoon. You remove the metal spoon from the oven and allowed it to cool. You measure 
its temperature at several time points (you are a physicist and did this for fun):

Time (minutes):  0,   2,   4,   6,   8,  10
Temp (°C):     500, 370, 290, 235, 200, 175

The ambient room temperature is 25°C.

TASKS:
------
1. Use scipy.interpolate to create interpolation functions with:
   - Linear interpolation
   - Cubic interpolation
   
2. Extrapolate to predict the temperature at t = 15 minutes

3. Estimate when the metal will reach 100°C (safe to touch with protection)

4. Plot your data and the interpolated/extrapolated curves

(Bonus)5. Which method gives more reliable extrapolation? Why?
   [Consider Newton's Law of Cooling: T(t) = T_ambient + (T_0 - T_ambient) * exp(-kt) and compare that curve with your extrapolated one]


STARTER CODE:
-------------
"""

import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt

# Given data
time = np.array([0, 2, 4, 6, 8, 10])  # minutes
temp = np.array([500, 370, 290, 235, 200, 175])  # Celsius
T_ambient = 25  # Room temperature

# TODO: Create interpolation functions with extrapolation enabled
# Hint: Use interp1d with fill_value='extrapolate'

# linear_interp = ...
# cubic_interp = ...


# TODO: Predict temperature at t = 15 minutes
# t_future = 15


# TODO: Find when temperature reaches 100°C
# Hint: Create a fine time array and find where temp crosses 100°C
# t_fine = np.linspace(0, 30, 1000)


# TODO: Plot the results
# - Original data points (scatter)
# - Interpolated curves from 0-10 minutes
# - Extrapolated curves from 10-20 minutes
# - Horizontal line at 100°C


# BONUS QUESTION:
# The true cooling follows: T(t) = 25 + 475 * exp(-0.15*t)
# Compare your extrapolations to this true curve. 
