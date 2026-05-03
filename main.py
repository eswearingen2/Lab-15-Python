import matplotlib.pyplot as plt

# Hand-created input and output lists
x_values_5 = [1, 2, 3, 4, 5]
y_values_5 = [1, 8, 27, 64, 125]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(x_values_5, y_values_5, linewidth=3)

# Set chart title and label axes
ax.set_title("First 5 Cubes", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)

# Set size of tick labels
ax.tick_params(axis='both', labelsize=14)

# Save the plot as a png
plt.savefig('cubes_5.png')
plt.show()

# Automatically generate lists
x_values_5000 = list(range(1, 5001))
y_values_5000 = [x**3 for x in x_values_5000]

fig, ax = plt.subplots()
# Using scatter for better visualization of many points
ax.scatter(x_values_5000, y_values_5000, c=y_values_5000, cmap=plt.cm.Blues, s=10)

# Set chart title and label axes
ax.set_title("First 5000 Cubes", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)

# Set the range for each axis
ax.axis([0, 5100, 0, 5000**3 + 10_000_000_000])

# Saves the second plot as a separate png
plt.savefig('cubes_5000.png')
plt.show()

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))

# Top subplot
ax1.plot(x_values_5, y_values_5, linewidth=3)
ax1.set_title("First 5 Cubes")
ax1.set_xlabel("Value")
ax1.set_ylabel("Cube of Value")

# Bottom subplot
ax2.scatter(x_values_5000, y_values_5000, c=y_values_5000, cmap=plt.cm.Reds, s=2)
ax2.set_title("First 5000 Cubes")
ax2.set_xlabel("Value")
ax2.set_ylabel("Cube of Value")

plt.tight_layout()
plt.savefig('cubes_combined.png')
plt.show()