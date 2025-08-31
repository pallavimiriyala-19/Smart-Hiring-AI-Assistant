import streamlit as st
from chatbot import TalentScoutBot
import validators

def init_session_state():
    """Initialize session state variables."""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'current_step' not in st.session_state:
        st.session_state.current_step = 'greeting'
    if 'candidate_info' not in st.session_state:
        st.session_state.candidate_info = {}
    if 'bot' not in st.session_state:
        st.session_state.bot = TalentScoutBot()

def main():
    st.set_page_config(
        page_title="TalentScout - AI Hiring Assistant",
        page_icon="👨‍💼",
        layout="centered"
    )
    
    st.title("TalentScout AI Hiring Assistant")
    st.markdown("""
    Welcome to TalentScout's AI Hiring Assistant! I'm here to help evaluate your technical skills 
    and learn more about your experience. Let's have a productive conversation!
    """)

    # Initialize session state
    init_session_state()

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get bot response
        response = st.session_state.bot.process_input(prompt)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

if __name__ == "__main__":
    main()
