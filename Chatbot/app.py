
# Import Streamlit to create the chatbot web application
import streamlit as st

# Import the chatbot functions
from chatbot_logic import load_business_data, chat_with_business_assistant

# Configure the Streamlit webpage
st.set_page_config(
    page_title="AI Business Assistant",
    page_icon="🤖",
    layout="centered"
)

# Display the application title
st.title("AI Business Assistant")

# Display a short description
st.write("Ask questions about sales, profit, customers, products and business performance.")

# Load the existing business analysis datasets
@st.cache_data
def get_business_data():

    # Load all 10 business analysis CSV files
    return load_business_data()

# Store the loaded business data
business_data = get_business_data()

# Create conversation history if it does not exist
if "messages" not in st.session_state:

    # Start with an empty conversation
    st.session_state.messages = []

# Display previous conversation messages
for message in st.session_state.messages:

    # Display each message with its corresponding chat role
    with st.chat_message(message["role"]):

        # Show the message content
        st.markdown(message["content"])

# Create a chat input box for user questions
user_question = st.chat_input("Ask your business question...")

# Check whether the user submitted a question
if user_question:

    # Display the user's question
    with st.chat_message("user"):

        # Show the submitted question
        st.markdown(user_question)

    # Save the user's question in conversation history
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )

    # Display the assistant response area
    with st.chat_message("assistant"):

        # Show a loading indicator while Gemini generates an answer
        with st.spinner("Analyzing your business data..."):

            try:

                # Generate the AI-powered business answer
                answer = chat_with_business_assistant(
                    user_question,
                    business_data
                )

                # Display the generated answer
                st.markdown(answer)

            except Exception as error:

                # Display a helpful error message
                answer = "Something went wrong. Please check your API connection and try again."

                # Show the error message
                st.error(answer)

                # Print the technical error in the terminal
                print("Chatbot error:", error)

    # Save the assistant response in conversation history
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
