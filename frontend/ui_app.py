import streamlit as st
import requests, json

st.title('Smart Embedded TestGen - Prototype UI')

spec_path = st.text_input('Path to spec file', 'data/specs/ecu_spec_en.txt')
if st.button('Generate tests'):
    resp = requests.post('http://127.0.0.1:8000/generate', json={'spec_path': spec_path})
    st.write(resp.json())

st.markdown('Use the backend API (Flask) on port 8000 before using this UI.')
