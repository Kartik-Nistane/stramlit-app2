# #Streamlit + langchain +ollama(gemma2:2b)
# import os
# import streamlit as st


# # #import ollama LLM from langchain community package
# # from langchain_community.llms import Ollama
# from langchain_ollama import OllamaLLM
# #import prompt template to structure input
# from langchain_core.prompts import ChatPromptTemplate

# #import output parser to convert model output into strings
# from langchain_core.output_parsers import StrOutputParser

# #step 1:creates prompt templates
# # this defines how the ai should behaves 
# # how it  recieves user input

# prompt =ChatPromptTemplate.from_messages
# (
#     [
#        #system messages defines AI 
#        ("system","Your are a helpful assistant.please respond to the question asked"),
#        #User message contains placeholder {question}
#        ("human","Question:{question}")
#     ]
# )

# #step 2:streamlit app ui
# #app title
# st.title("Kartik:Langchain with gemma model(ollama)")
# #text input box for user question
# input_text=st.text_input("please ask the question ??")
# #step3:load ollama model
# #load local gemma model

# llm=OllamaLLM(model="gemma2:2b")

# #convert model ouput to string
# output_parser=StrOutputParser()

# #creates langchain pipeline(Prompts->Model->Output)
# chain =prompt| llm|output_parser

# #run model when user inputs questions
# if(input_text):
#     response=chain.invoke({"question":input_text})
#     st.write(response)

    

# import streamlit as st
# from langchain_ollama import OllamaLLM
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# # Prompt template
# prompt = ChatPromptTemplate.from_messages(
#     [
#         ("system", "You are a helpful assistant. Please respond clearly."),
#         ("human", "Question: {question}")
#     ]
# )

# # Streamlit UI
# st.title("Kartik 😊")

# input_text = st.text_input("Ask your question:")

# # New Ollama import
# llm = OllamaLLM(model="gemma2:2b")

# output_parser = StrOutputParser()

# chain = prompt | llm | output_parser
# send_button = st.button("Send")
# if  send_button and input_text:
#     response = chain.invoke({"question": input_text})
#     st.write(response)


import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Page config
st.set_page_config(page_title="Kartik AI", page_icon="🤖")

st.title("🤖😊 Kartik AI Assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box (like ChatGPT)
user_input = st.chat_input("Type your message here...")

# Load model
llm = OllamaLLM(model="gemma2:2b")
output_parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("human", "{question}")
    ]
)

chain = prompt | llm | output_parser

# When user sends message
if user_input:

    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate response
    response = chain.invoke({"question": user_input})

    # Add assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)

