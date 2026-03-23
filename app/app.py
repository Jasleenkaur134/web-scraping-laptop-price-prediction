import streamlit as st
import pickle
import pandas as pd
model=pickle.load(open("../model/price_model.pkl","rb"))
st.title("laptop prediction app")
ram=st.selectbox("Ram(GB)",[4,8,16,32])
storage=st.selectbox("Storage(GB)",[256,512,1024])
processor=st.selectbox("Processor",["i3","i5","i7"])
if st.button('predict price'):
    data=pd.DataFrame({
        "ram":[ram],
        "storage":[storage],
        "processor":[processor]
    })
    prediction=model.predict(data)
    st.success(f"estimated laptop price:{int(prediction[0])}")