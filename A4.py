import matplotlib.pyplot as plt
import numpy as np

variants  = ['HPPL\nonly', '+ACA\n(no NDT)', '+NDT\n(no WIS)', 'Full\nHeteroEdge']
p50_vals  = np.array([9.1,  7.2,  6.8,  6.3])
p95_vals  = np.array([23.4, 16.1, 13.7, 11.2])
p50_ci    = np.array([0.4,  0.3,  0.3,  0.2])
p95_ci    = np.array([1.1,  0.8,  0.6,  0.5])

x = np.arange(len(variants))
w = 0.35
fig, ax = plt.subplots(figsize=(7, 4))

bars1 = ax.bar(x - w/2, p50_vals, w, yerr=p50_ci, capsize=4,
               label='P50 Latency', linewidth=0.5, edgecolor='black')
bars2 = ax.bar(x + w/2, p95_vals, w, yerr=p95_ci, capsize=4,
               label='P95 Latency', linewidth=0.5, edgecolor='black',
               hatch='//')

ax.set_xticks(x)
ax.set_xticklabels(variants, fontsize=14)
ax.set_ylabel('End-to-End Latency (ms)', fontsize=14)
#ax.set_title('Ablation Study: Per-Component Latency Contribution — W2', fontsize=10)
ax.legend(fontsize=14, frameon=False)
ax.tick_params(labelsize=12)
ax.set_ylim(0, 30)
ax.grid(axis='y', alpha=0.3, linewidth=0.5)

# Annotate improvement arrows
for i in range(len(variants)-1):
    ax.annotate('', xy=(i+1+w/2, p95_vals[i+1]+p95_ci[i+1]+0.5),
                xytext=(i+w/2, p95_vals[i]+p95_ci[i]+0.5),
                arrowprops=dict(arrowstyle='->', color='gray', lw=0.9))

plt.tight_layout()
plt.savefig('A4fig_ablation.pdf', bbox_inches='tight', dpi=300)
plt.show()