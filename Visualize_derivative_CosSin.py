# Visualize derivatives in Python (Advanced Version)

import numpy as np
import matplotlib.pyplot as plt

# Define the function
def expr(x):
    return np.sin(x)

# Define the derivative
def expr_der(x):
    return np.cos(x)

# Create values
values = np.linspace(-10, 10, 1000)

# Dark theme
plt.style.use('dark_background')

# Create figure
plt.figure(figsize=(12, 7))

# Plot function
plt.plot(values, expr(values),
         label='f(x) = sin(x)',
         linewidth=3)

# Point of tangency
x1 = -5
y1 = expr(x1)
slope = expr_der(x1)

# Tangent line
xrange = np.linspace(x1 - 5, x1 + 5, 100)

def line(x, x1, y1):
    return slope * (x - x1) + y1

plt.plot(xrange,
         line(xrange, x1, y1),
         '--',
         linewidth=2.5,
         label=f'Tangent line at x={x1}')

# Normal line
normal_slope = -1/slope

def normal_line(x):
    return normal_slope*(x-x1)+y1

plt.plot(xrange,
         normal_line(xrange),
         ':',
         linewidth=2,
         label='Normal line')

# Point of tangency
plt.scatter(x1,
            y1,
            s=200,
            c='red',
            edgecolors='white',
            zorder=5)

# Annotation
plt.annotate(
    f'({x1}, {y1:.3f})\nSlope={slope:.3f}',
    xy=(x1, y1),
    xytext=(x1+1.5, y1+0.5),
    arrowprops=dict(arrowstyle='->'),
    fontsize=10
)

# Shade area under curve
plt.fill_between(
    values,
    expr(values),
    alpha=0.15
)

# Find maxima/minima
max_points = [np.pi/2 - 2*np.pi,
              np.pi/2,
              np.pi/2 + 2*np.pi]

min_points = [-np.pi/2,
              -np.pi/2 + 2*np.pi]

for x in max_points:
    if -10 <= x <= 10:
        plt.scatter(x, 1,
                    s=100,
                    marker='*',
                    label='Maximum')

for x in min_points:
    if -10 <= x <= 10:
        plt.scatter(x, -1,
                    s=100,
                    marker='X',
                    label='Minimum')

# Axes
plt.axhline(0, linewidth=1)
plt.axvline(0, linewidth=1)

# Grid
plt.grid(True, linestyle='--', alpha=0.3)

# Labels
plt.xlabel('x', fontsize=13)
plt.ylabel('y', fontsize=13)
plt.title(
    'Advanced Visualization of Function, Tangent and Derivative',
    fontsize=16
)

plt.xlim(-10, 10)
plt.ylim(-1.5, 2.5)

plt.legend()
plt.show()

# Information
print("Function: f(x)=sin(x)")
print("Derivative: f'(x)=cos(x)")
print(f"x = {x1}")
print(f"f(x) = {y1:.6f}")
print(f"f'(x) = {slope:.6f}")
print(f"Normal slope = {normal_slope:.6f}")