import streamlit as st
import pickle
scaler=pickle.load(open("scaler.pkl",'rb'))
model=pickle.load(open("model.pkl",'rb'))
st.title("Predicting the Iris Flower species")
sl=st.number_input("Enter the Sepal Length",min_value=0.0,step=0.1)
sw=st.number_input("Enter the Sepal Width",min_value=0.0,step=0.1)
pl=st.number_input("Enter the Petal Length ",min_value=0.0,step=0.1)
pw=st.number_input("Enter the petal Width",min_value=0.0,step=0.1)
input=scaler.transform([[sl,sw,pl,pw]])
button=st.button("Predict")
if button:
    op=model.predict(input)
    if op==1:
        st.write("Versicolor")
    elif op==0:
        st.write("Setosa")
    else:
        st.write("Virginica")
