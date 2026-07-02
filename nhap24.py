import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots()

# Your existing limits
ax.set_xlim(0, 24)
ax.set_ylim(0, 1.08)

# Show numbers from 0 to 24 with a step of 2
ax.set_xticks(np.arange(0, 25, 2))

plt.show()