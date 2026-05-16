import streamlit as st


class ChatView:
    def __init__(self, ollama_driver):
        self.ollama_driver = ollama_driver

    def render(self):
        st.title("😵 Tongue twister")

        if "messages" not in st.session_state:
            st.session_state.messages = []

        self._render_messages()
        self._render_input_area()

    def _render_messages(self):
        chat_container = st.container()

        with chat_container:
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.write(message["content"])

    def _render_input_area(self):
        with st.form(key="chat_form", clear_on_submit=True):
            user_input = st.text_input(
                "Enter your message:",
                placeholder="Type your prompt here...",
                key="user_input"
            )

            submit_button = st.form_submit_button("Send")

            if submit_button and user_input.strip():
                self._handle_submit(user_input)

    def _handle_submit(self, user_input):
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.spinner("Waiting for response..."):
            response = self.ollama_driver.send_prompt(user_input)

        st.session_state.messages.append({"role": "assistant", "content": response})

        st.rerun()
