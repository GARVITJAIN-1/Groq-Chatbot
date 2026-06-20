import os
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()

os.environ['LANGCHAIN_API_KEY']=os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGCHAIN_PROJECT']="Q&A Chatbot with Ollama"
os.environ["LANGCHAIN_TRACING_V2"] = "true"

## Prompt template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please response to the user queries"),
        ("user","Question: {question}")
    ]
)

def generate_response(question,llm,temperature,max_tokens):
    model = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name=llm,
        temperature=temperature,
        max_tokens=max_tokens
    )
    output_parser=StrOutputParser()
    chain=prompt|model|output_parser
    answer=chain.invoke({"question":question})
    return answer

## title of the app
st.title("Enhanced Q&A Chatbot with Groq")
st.sidebar.title("Settings")
llm=st.sidebar.selectbox("Select an Groq model",["llama-3.1-8b-instant","llama-3.3-70b-versatile"])
temperature=st.sidebar.slider("Temperature",min_value=0.0,max_value=1.0,value=0.7)
max_tokens=st.sidebar.slider("Max Tokens",min_value=50,max_value=300,value=150)

## Main interface for user input
st.write("Go ahead and ask any question")
user_input=st.text_input("You:")

if user_input:
    response=generate_response(user_input,llm,temperature,max_tokens)
    st.write(response)
else:
    st.write("Please provide the query")
