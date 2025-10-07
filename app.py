from dotenv import load_dotenv
load_dotenv()  # load all the environment variables

import os
import streamlit as st
import sqlite3

import google.generativeai as genai

# configure genai api key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# function to load Google Gemini model and provides queries as response
def get_gemini_response(question,prompt):
    model=genai.GenerativeModel("gemini-2.5-pro")
    response=model.generate_content([prompt[0],question])
    return response.text

# function to retrive queries from database

def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows= cur.fetchall()
    for row in rows:
        print(row)
    return rows

# Define the prompt
prompt=["""
You are an expert in converting English questions to SQL query!
        The SQL Database has the name STUDENT and has the columns - NAME, CLASS, SECTION
        \n\nExample 1 - How many entries of records are present?,
        The SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
        \nExample 2 - Tell me all the students studing in Data Science CLASS?,
        the SQL command will be like this SELECT * FROM STUDENT where CLASS='Data Science';
        also the sql code should not have ''' in beginning or end and sql word in output  
"""] 

# streamlit app

st.set_page_config(page_title="I can Retrieve any query")
st.header("Gemini App To Retrieve Any SQL Data")

question= st.text_input("Input :",key="input")

submmit = st.button("Ask the question")

# if submit is clicked
if submmit:
    response= get_gemini_response(question,prompt)
    print(response)
    response=read_sql_query(response,"student.db")
    st.subheader('The response is')
    for row in response:
        print(row)
        st.header(row)