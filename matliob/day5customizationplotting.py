import matplotlib.pyplot as plt


year= [2006 + x for x in range(16)]
weight=[89,90,78,77,76,78,90,91,92,93,94,89,90,87,88,90]

plt.plot(year,weight,linestyle='--',color='darkblue',linewidth=2)
# customaztion of chart
# for title 
# synatax-plt.set_title("Main Title", fontsize=14, fontweight='bold', pad=10, loc='center')
# pad-spacing above plotting 
plt.title("weight gain or loss per year", fontsize=20 , pad=10,fontweight='bold')
# for axis 
# syntax-ax.set_xlabel("X axis label", fontsize=12, labelpad=8)
#        ax.set_ylabel("Y axis label", fontsize=12, labelpad=8)
plt.xlabel("years" ,fontsize=15 , labelpad=5)
plt.ylabel("weight per yr" ,fontsize=15 , labelpad=5)
plt.yticks(weight ,[f'{x}kg'for x in weight])
plt.show()