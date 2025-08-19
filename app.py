import streamlit as st
from langchain_openai import OpenAI
from dotenv import load_dotenv

import os
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.7)

st.set_page_config(page_title="AI Poet", page_icon="✨")
st.title("✨ AI Poet")

user_prompt = st.text_input("Briefly Describe the poem to be generated:")

if st.button("Click to Generate:"):
    if user_prompt is not None:
        with st.spinner("Generating..."):
            response = llm.invoke(user_prompt)
        st.write(response)


