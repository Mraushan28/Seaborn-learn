
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df1 = sns.load_dataset("penguins").head(20)  # Seaborn ke andar kuch built-in demo datasets hote hain (jaise tips, iris, penguins, flights, titanic, etc.).. and here head is used to short dataset yaha pr sirf 20 data pr plot banega...
print(df1)

# pd.set_option('display.max_rows', None) # ye full row dikhane ke liye use hota hai
# pd.set_option('display.max_columns', None) # ye full colums dikhane ke liye use hota hai


sns.lineplot(x="bill_length_mm",y="body_mass_g",data=df1,hue="sex",style="sex", palette="rocket_r",markers=["o",">"]) # hue is using to divide category like sex ke under male and female ayega..palette ka use color change krne ke liye krte hai...marker use hota hai jab plot ke under up and down ka indicate krne ke liye...
plt.grid() # ye grid banene me help krta hai..
plt.title("This is Line Graph")

plt.show()

