import matplotlib.pyplot as plt

lang=['c#','c++','python','java','go','rust']
vote=[40,20,5,10,10,15]
expoldes =[0.3,0,0,0,0,0]
# plt.pie(x, explode=None, labels=None, colors=None,
#        autopct=None, shadow=False, startangle=0,
#        counterclock=True, wedgeprops=None, pctdistance=0.6,
#        labeldistance=1.1, textprops=None, radius=1,
#        normalize=True)
# labels- use to show what to label 
plt.pie(vote,labels=lang)
# # explode - to take a particular pie outside the piechart 
plt.pie(vote,labels=lang,explode=expoldes)
# autopct - use to show the percentage style 
plt.pie(vote,labels=lang,explode=expoldes,autopct='%.2f%%')
# startangle: rotate chart, degrees CCW
# counterclock: draw wedges counterclockwise (default True)
# shadow: ugly drop shadow (never use in serious work)
# radius: pie size
# wedgeprops: dict of wedge style (e.g. {'edgecolor':'black','linewidth':1})
# pctdistance: distance of % labels from center
# labeldistance: distance of labels from center
plt.show()