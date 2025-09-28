# legend plotting means the bar of the graph ,(table which is on the corner of the graph tables)
# synatx-   ax.legend(loc='upper right', fontsize=10,
        #   title="Groups", frameon=True, framealpha=0.8,
        #   ncol=2, bbox_to_anchor=(1.05,1))
# ncol: multiple columns
# bbox_to_anchor: manual positioning
# frameon / framealpha: border around legend
import matplotlib.pyplot as plt

stock_a=[100,99,101,102,103,101]
stock_b=[93,95,94,100,101,103]
stock_c=[103,105,106,93,99,95]
plt.style.use("dark_background")

plt.plot(stock_a,label='company 1',color='white')
plt.plot(stock_b,label='company 2')
plt.plot(stock_c,label='company 3')
plt.legend(loc='upper left',fontsize=10,title='stockings')
plt.show()