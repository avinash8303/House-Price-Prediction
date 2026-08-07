import pandas as pd
import streamlit as st
st.set_page_config(page_icon='🤖',page_title='My First streamlit app',layout='wide')
st.title('My First streamlit App')
st.header('Header')
st.subheader('Subheader')
st.text('This is My first app')


a = 100
a

df = pd.read_csv('Student_Performance.csv')
df

tab1,tab2,tab3 = st.tabs(['Input Widget','other Widgets','Columns'])
with tab1 :
    st.subheader('Subheader')
    st.text_input('Name: ',placeholder="Enter your name")
    pwd = st.text_input('Password: ',placeholder='Enter your password',type='password')
    content = st.text_input('Address: ',placeholder='Enter the address: ')
    num = st.number_input('Enter a number: ',min_value=1,max_value=100)

with tab2:
    st.selectbox('Select Country',options=['India','UK','USA','Canada'])
    gender = st.radio('Select Gender:',options=['Male','Female','Other'])
    page = st.pills('Menu: ',options=['Page1','Page2','Page3'])
    if page == 'Page 1':
        st.write('You have selected',page)
    elif page == 'Page2':
        st.write('You have selected',page)
    elif page == 'Page3':
        st.write('You have selected',page)
    pages = st.segmented_control('Pages: ',options=['Home','Prediction','About','Contact'])
    if st.button('click me'):
        st.write('You have click this button!')
    st.image('Chart7.jpg',width=800)
    st.file_uploader('Upload a file:',type=['csv','pdf'])
    