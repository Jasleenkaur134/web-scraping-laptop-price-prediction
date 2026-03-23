import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from  sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pickle
df=pd.read_csv("../data/clean_data.csv")
X=df[['ram','storage','processor']]
y=df['price']
# preprocessor=ColumnTransformer(
#     transformers=[('cat',OneHotEncoder(handle_unkwown='ignore'),['processor'])],
# remainder="passthrough"
# )
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['processor'])
    ],
    remainder='passthrough'
)


model=Pipeline(steps=[
    ('preprocessor',preprocessor),
    ('regressor',LinearRegression())
]
)
X_train,x_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)
model.fit(X_train,y_train)
pickle.dump(model,open("price_model.pkl",'wb'))
print("data saved and store sucessfully")
