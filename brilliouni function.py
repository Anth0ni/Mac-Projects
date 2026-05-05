import numpy as np
import matplotlib.pyplot as plt

# Define the temperature range (T)
T = np.linspace(0, 1000, 1000)

# Define the magnetic field range (H)
H = np.linspace(-10, 10, 20)

# Calculate the magnetization at each point
M = 4.4413e-6 * T

# Plot the magnetization curve
plt.plot(T, M)
plt.xlabel('Temperature (K)')
plt.ylabel('Magnetization (J/T)')
plt.title('Magnetization Curve')
plt.show()