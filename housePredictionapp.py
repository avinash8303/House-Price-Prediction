import joblib  
import streamlit as st
import pandas as pd

st.set_page_config(page_icon='hous.prediction.app.py',page_title='House Price Prediction',layout='wide')

with open('RF_model.joblib','rb') as file:
    model = joblib.load(file)

df = pd.read_csv('cleaned_df.csv')
df1 = pd.read_csv('with_location.csv')

with st.sidebar:
    st.title('House Price Prediction')
    st.image('house.imge.jpg',width=300)

st.header('House Price Prediction ')
st.image('house.imge.jpg',width=400)
with st.container(border=True):
    col1,col2 = st.columns(2)
    with col1:
        location = st.selectbox('location:',options=df1['location'].unique())
        sqft = st.number_input('sq.ft:',min_value=300)

    with col2:
        bath = st.selectbox('bath:',options=sorted(df['bath'].unique()))
        bhk = st.selectbox('BHK:',options=sorted(df['size'].unique()))
        balcony = st.selectbox('Balcony:',options=sorted(df['balcony'].unique()))


def get_encoded_loc(location):
    for loc,encoded in zip(df1['location'],df['encoded_loc']):
        if location == loc:
          return encoded

encoded_loc = get_encoded_loc(location)
if st.button('Predict'):
    inp_data = [[bhk,sqft,bath,balcony,encoded_loc]]
    pread = model.predict(inp_data)
    pread 
    pread = float(f'{pread[0]}')
    st.title(f'Predict price: Rs. {pread*100000}')      
