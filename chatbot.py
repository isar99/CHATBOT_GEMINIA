from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
import html

load_dotenv()

def add_sys_msg():
    sys_msg = "You are helpful IA GEMINI Chatbot"
    st.session_state.chat_history = [
        SystemMessage(content=sys_msg)
    ]

def clear_chat():
    # Optionally, add a button to clear the chat
    if st.button("Clear Chat"):
        add_sys_msg()
        st.info("Chat history cleared.")
        st.rerun()

def input_exit():
    add_sys_msg()
    st.warning("Chat has been reset.")
    st.rerun()  # Rerun to clear the input and display reset state

def display_existing_chat_msgs():
    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            usr_msg = f"You: {message.content}"
            st.markdown(
                f'<p style="color: blue;">'
                f'{html.escape(usr_msg)}</p>',
                unsafe_allow_html=True
            )
        elif isinstance(message, AIMessage):
            bot_msg = f"Bot: {message.content}"
            st.markdown(
                f'<div style="color: green; white-space: pre-wrap">'
                f'{html.escape(bot_msg)}</div>',
                unsafe_allow_html=True
            )

def generate_response_and_rerun():
    with st.spinner("Generating Response: "):
        result = llm.invoke(st.session_state.chat_history)
        st.session_state.chat_history.append(AIMessage(content=result.content))
        st.rerun()



##################  Initialising Main Function ##################
st.header("GEMINIA ChatBot")

# Initialize chat history in session state if not already present
if "chat_history" not in st.session_state:
    add_sys_msg()

# Initialize the LLM model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
)

display_existing_chat_msgs()

# Input field for user
user_input = st.text_input("You: ", key="user_input")

if st.button("Submit"):
    if user_input:
        # Append human message to chat history
        st.session_state.chat_history.append(HumanMessage(content=user_input))
        if user_input.lower() == "exit":
            input_exit()
        else:
            try:
                generate_response_and_rerun()
            except Exception as e:
                st.error(f"Error: {type(e).__name__}: {e}")
    else:
        st.warning("Please enter some input.")

clear_chat()
