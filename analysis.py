import seaborn as sns 
import matplotlib.pyplot as plt 
import pandas as pd
import numpy as np
import streamlit as st


# Title 
st.title("💎 BRilliANCE")
st.image("dimoand1.png",width=500)


tab1, tab2 = st.tabs(["Home", "Our Profile"])

with tab1:
    st.session_state.page = "Home"
    st.title("Case study  on Diamond Datesets")

        # Load Dataset
    data = sns.load_dataset("diamonds")
    st.write("Shape of the dataset:", data.shape)
       
        # Hearder
    st.header("Tabular Data of a diamond")
    if st.checkbox("Tabular Data"):
            st.table(data.head(150))

        # Hearder
    st.header("Satatical summary of a Dataframe") 
    if st.checkbox("statistics"):
            st.table(data.describe())

        # Graphs
    st.title("Graphs")
    graph = st.selectbox("Different types of graps",["scatter plot", "Bar Graph", "Histogram"])
    value=st.slider("Filter data using carat",0,6)
    data=data.loc[data['carat']>=value]
    fig,ax=plt.subplots(figsize=(10,5))
    sns.scatterplot(data=data,x="carat",y="price",hue="cut")
    st.pyplot(fig)

        # Bar chart
    if graph == "Bar Graph":
        fig,ax=plt.subplots(figsize=(5,4))
        sns.barplot(x="cut",y=data.cut.index,data=data)
        st.pyplot(fig)

        # Histogram
    if graph == "Histogram":
        fig,ax=plt.subplots(figsize=(5,3))
        sns.distplot(data.price,kde=True)
        st.pyplot(fig)


with tab2:
    st.session_state.page = "About"
    st.write("""# Diamond Education
            Diamond educationis the understanding of the 4 C`s 
            of diamonds (color, cut, carat, clarity)
            and the factors that impact diamond quality and price. """)
    st.image("dimoand2.png")

    st.write("Diamonds are made of carbon so they" 
    " form as carbon atoms under a high temperature and pressure;" 
    "they bond together to start growing crystals. Each diamond is unique and"
    " is a miracle of time, place and change. And each has specific qualities " 
    "that establish its value.")

    st.image("image.png")



# ------------------Sidebar working--------------------------------
st.sidebar.title("Welcome to Our website")
st.sidebar.text_input("Email")
st.sidebar.text_input("Password")
st.sidebar.button("Submit")







