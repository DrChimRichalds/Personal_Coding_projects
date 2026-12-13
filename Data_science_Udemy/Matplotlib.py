import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0,100)
y = x*2
z = x**2

fig = plt.figure()
ax1 = fig.add_axes([0,0,1,1])
ax1.plot(x)
ax2 = fig.add_axes([0.2,0.5,.2,.2])
ax2.plot(y)
plt.show()