
# seaborn - additional details automatic deta hai hame manual krne ki jaruat nhi hota hai.

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

varl = [1,2,3,4,5,6,7,8]
var2 = [2,3,4,5,6,8,1,3]

df= pd.DataFrame({"var1":varl,"var2":var2})
sns.lineplot(x='var1',y='var2',data=df)  # 
plt.show()

