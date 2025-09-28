import matplotlib.pyplot as plt


year= [2006 + x for x in range(16)]
weight=[89,90,78,77,76,78,90,91,92,93,94,89,90,87,88,90]

plt.plot(year,weight,c="red",lw=0.2, linestyle='--')
plt.show()