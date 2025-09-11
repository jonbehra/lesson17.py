import streamlit as st

col1, col2, col3, col4, col5 = st.columns(5, gap="small", vertical_alignment="center")

with col1:
    st.header("Kolona 1")
    st.write("Kjo eshte kolona1")

with col2:
    st.header("Kolona 2")
    st.write("Kjo eshte kolona2")

with col3:
    st.header("Kolona 3")
    st.write("Kjo eshte kolona3")

with col4:
    st.header("Kolona 4")
    st.write("Kjo eshte kolona4")

with col5:
    st.header("Kolona 5")
    st.write("Kjo eshte kolona5")

st.sidebar.header("Sidebar")
st.sidebar.write("This is the sidebar")
st.sidebar.radio("Go to", ["Home","Contact Us", "Settings"])

with st.form("my_form", clear_on_submit=True):
    name = st.text_input('name')
    surname = st.text_input('surname')
    age = st.slider('Age', min_value=0, max_value = 100)
    email = st.text_input('Email')
    terms = st.checkbox('I agree to th terms and conditions')
    submit_button = st.form_submit_button(label='Submit')

if submit_button:
    st.write(f'Name:{name}')
    st.write(f'Age:{age}')
    st.write(f'Surnmae:{surname}')
    st.write(f'Email:{email}')

    if terms:
        st.write('You agreed to the terms and conditions')
    else:
        st.write('You didnt agree to the terms and conditions')

tab1,tab2,tab3 = st.tabs(["Tab1", "Tab2", "Tab3"])

with tab1:
    st.write("Tab 1 babo")

with tab2:
    with st.form("your_form", clear_on_submit=True):
        name = st.text_input('name')
        surname = st.text_input('surname')
        age = st.slider('Age', min_value=0, max_value = 100)
        email = st.text_input('Email')
        terms = st.checkbox('I agree to th terms and conditions')
        submit_button = st.form_submit_button(label='Submit')

    if submit_button:
        st.write(f'Name:{name}')
        st.write(f'Age:{age}')
        st.write(f'Surnmae:{surname}')
        st.write(f'Email:{email}')

    if terms:
        st.write('You agreed to the terms and conditions')
    else:
        st.write('You didnt agree to the terms and conditions')
 

with tab3:
    st.write("Ja ska ma e fundit o")