import matplotlib.pyplot as plt
import numpy as np

# --- Academic Styling ---
plt.rcParams.update({
    "text.usetex": True,            # Use LaTeX for all text
    "font.family": "serif",         # Match LaTeX serif font
    "font.serif": ["Computer Modern Roman"],
    "axes.edgecolor": "#333333",    # Slightly softer than pure black
    "grid.alpha": 0.5,
    "legend.edgecolor": "0.1",      # Distinct border for legend
})

# Data coordinates
static_mec = np.array([(0,0), (5,5), (10,9.8), (12,11.4), (14,12.1), (16,12.3), (18,12.4), (20,12.4)])
ml_static = np.array([(0,0), (5,5), (10,9.9), (14,13.8), (16,14.7), (18,14.7), (20,14.7)])
hetero_edge = np.array([(0,0), (5,5), (10,10), (15,15), (18,18.1), (20,18.1)])
ideal = np.array([(0,0), (20,20)])

# Create figure with physical dimensions (approx 8.5cm wide for single column)
fig, ax = plt.subplots(figsize=(8, 5)) # Standard single-column width in inches

# --- Plotting ---
ax.plot(ideal[:,0], ideal[:,1], color='black', linestyle='--', linewidth=0.8, label='Ideal', alpha=0.7)
ax.plot(static_mec[:,0], static_mec[:,1], color='blue', linestyle='--', linewidth=1.2, label='Static MEC', marker='o', markersize=3, markevery=2)
ax.plot(ml_static[:,0], ml_static[:,1], color='red', linestyle='-.', linewidth=1.2, label='ML-Static', marker='s', markersize=3, markevery=2)
ax.plot(hetero_edge[:,0], hetero_edge[:,1], color='#1a851a', linestyle='-', linewidth=2.0, label='HeteroEdge')

# --- Axis Refinement ---
ax.set_xlabel(r'Input Traffic Rate (Gbps)', fontsize=16)
ax.set_ylabel(r'Parsed Throughput (Gbps)', fontsize=16)
ax.set_xlim(0, 20)
ax.set_ylim(0, 20)

# Ticks: Inward-facing is common in high-quality journals
ax.tick_params(axis='both', which='major', labelsize=15, direction='in', top=True, right=True)

# Grid: Dotted to match TikZ grid style={dotted}
ax.grid(True, linestyle=':', linewidth=0.5, color='gray')

# Legend: Precision placement
ax.legend(loc='upper left', fontsize=16, frameon=True, fancybox=False, framealpha=1, borderpad=0.4)

# Output for Manuscript
plt.tight_layout()
# Use .pdf or .eps for vector graphics in LaTeX papers
plt.savefig('Fig11_A8throughput_figure.pdf', dpi=300, bbox_inches='tight')
plt.show()