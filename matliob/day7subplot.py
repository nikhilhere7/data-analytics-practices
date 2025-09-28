# subplot - on one window we get multiply charts 
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(100)
fig, axs = plt.subplots(2,2)  # 2x2 grid

axs[0,0].plot(x, np.sin(x))
axs[0,0].set_title("Sine Wave")

axs[0,1].plot(x, np.cos(x), color='orange')
axs[0,1].set_title("Cosine Wave")



axs[1,1].plot(x, np.random.random(100), color='red')
axs[1,1].set_title("Exponential")

fig.suptitle("four plot",fontsize=16)
# no overlap between the graphs 
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
#  for saving the plots we use 
plt.savefig("fourplot.png",dpi=300)
plt.show()

