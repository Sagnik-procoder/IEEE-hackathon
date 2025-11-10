import matplotlib.pyplot as plt
import numpy as np

# 7x7 color matrix
colors = [
    ["green", "green", "red", "red", "yellow", "yellow", "red"],
    ["yellow", "red", "green", "green", "red", "green", "red"],
    ["green", "red", "green", "green", "green", "green", "red"],
    ["red", "yellow", "red", "red", "yellow", "yellow", "green"],
    ["red", "red", "red", "green", "red", "green", "red"],
    ["green", "yellow", "green", "yellow", "green", "yellow", "red"],
    ["yellow", "red", "red", "yellow", "green", "red", "green"]
]

# Create a 7x7 grid using matplotlib
fig, ax = plt.subplots(figsize=(6, 6))

# Draw colored squares
for i in range(7):
    for j in range(7):
        ax.add_patch(plt.Rectangle((j, 6 - i), 1, 1, color=colors[i][j], ec='black'))

# Set grid limits and remove ticks
ax.set_xlim(0, 7)
ax.set_ylim(0, 7)
ax.set_xticks(range(8))
ax.set_yticks(range(8))
ax.grid(True, which='both', color='black', linewidth=0.5)
ax.set_xticklabels([])
ax.set_yticklabels([])
ax.set_aspect('equal')

plt.title("Plant Health Status Grid")
plt.show()
