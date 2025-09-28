import matplotlib.pyplot as plt

lang=['c#','c++','python','java','go','rust']
vote=[7,9,10,5,7,4]
# useful tools to manipulate the bar charts 
# ax.bar(x, height, width=0.8, bottom=None, align='center'/'edge', 
    #    color=None, edgecolor=None, linewidth=None, 
    #    tick_label=None, label=None, alpha=None, zorder=None, 
    #    hatch=None)
# color: single color or list for each bar
# edgecolor: outline color (useful for publications)
# linewidth: thickness of outline
# alpha: transparency
# label: for legends
# tick_label: replaces x/y ticks with custom labels
# hatch: '/', '\\', 'x', '-', 'o', '.' — patterns for printing/BW
# zorder: control stacking (higher = on top)

plt.bar(lang ,vote , color="g")
plt.show()