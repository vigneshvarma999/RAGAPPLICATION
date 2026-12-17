# import streamlit as st
# st.title("My Firs ai application")
# name=st.text_input("Enter ur name")
# if st.button("submit"):
#     st.success(f"Welcome {name}!")
# st.write("Learnig Genrative Ai")
import ollama 
response=ollama.chat(
    model="llama3.2",
    messages=[
        {"role":"user",
          "content":"Explain .net Basics"
        }
    ]
)
print(response["message"]["content"])
