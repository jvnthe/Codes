import matplotlib.pyplot as plt

# Data from TikZ coordinates
static_mec = [(0,0), (5,5), (10,9.8), (12,11.4), (14,12.1), (16,12.3), (18,12.4), (20,12.4)]
ml_static = [(0,0), (5,5), (10,9.9), (14,13.8), (16,14.7), (18,14.7), (20,14.7)]
hetero_edge = [(0,0), (5,5), (10,10), (15,15), (18,18.1), (20,18.1)]
ideal = [(0,0), (20,20)]

# Unpack coordinates
def unpack(data): return zip(*data)

fig, ax = plt.subplots(figsize=(6, 3.5)) # Approximate 4.5cm height ratio

# Plotting the lines
ax.plot(*unpack(static_mec), color='blue', linestyle='--', linewidth=1.5, label='Static MEC')
ax.plot(*unpack(ml_static), color='red', linestyle='-.', linewidth=1.5, label='ML-Static')
ax.plot(*unpack(hetero_edge), color='#339933', linestyle='-', linewidth=2.5, label='HeteroEdge')
ax.plot(*unpack(ideal), color='black', linestyle=(0, (5, 5)), linewidth=0.8, label='Ideal')

# Replicating TikZ Axis styling
ax.set_xlabel('Input Traffic Rate (Gbps)', fontsize=9)
ax.set_ylabel('Parsed Throughput (Gbps)', fontsize=9)
ax.set_xlim(0, 20)
ax.set_ylim(0, 20)

# Grid and Ticks
ax.grid(True, linestyle=':', alpha=0.6)
ax.tick_params(axis='both', which='major', labelsize=8)

# Legend positioning (0.05, 0.95 in TikZ is top-left with slight padding)
ax.legend(loc='upper left', fontsize=7, frameon=True, edgecolor='black', fancybox=False)

plt.tight_layout()
plt.show()