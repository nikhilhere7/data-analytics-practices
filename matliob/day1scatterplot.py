# scatter plots 
import matplotlib.pyplot as plt
import numpy as np

xdf=np.random.random(50)*100
ydf=np.random.random(50)*100
plt.scatter(xdf,ydf)
# this is used to color the dots 
plt.scatter(xdf,ydf , c='red')
# this is used to change the dots 
plt.scatter(xdf,ydf , c='red',s=150,marker="*",alpha=0.3)
plt.show()