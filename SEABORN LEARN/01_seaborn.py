# seaborn Library..


# Now compare matplotlib and seaborn library..


import seaborn as sns
import matplotlib.pyplot as plt


varl = [1,2,3,4,5,6,7,8]
var2 = [2,3,4,5,6,8,1,3]

# using graph matplotlib library...
plt.plot(varl,var2)
# plt.show()


# using graph seaborn library..

varl = [1,2,3,4,5,6,7,8]
var2 = [2,3,4,5,6,8,1,3]

sns.lineplot(x=varl,y=var2)
# plt.show()