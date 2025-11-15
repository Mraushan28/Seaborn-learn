
# Histogram -> isme koi space nhi hota hai...

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df1 = sns.load_dataset("penguins")

# bins- ye proper value pr lie krta hai..
# kde- corner density..

sns.displot(df1["flipper_length_mm"],bins=[170,180,190,200,210,220,230],kde=True)
plt.show()

