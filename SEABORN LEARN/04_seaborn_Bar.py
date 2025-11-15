
# Sea Plot in seaborn...

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df1 = sns.load_dataset("penguins")
print(df1)

#order me krna hai to...
order1=["Gentoo","Adelie","chinstrap species"]


            #( x=df1.species,y=df1.body_mass_g)  aise bhi likh skte hai...
sns.barplot(x="species",y="body_mass_g",data=df1,hue="sex",order=order1,hue_order=["Female","Male"],palette="Accent",saturation=0.8)  # yaha order sequence me krta hai...# hue order- ish parameter se category wala order change hoga..#palette ye color change krta hai ...# saturation parameter -> ye color thoda sa dull kr deta hai(0-1)...









plt.show()

