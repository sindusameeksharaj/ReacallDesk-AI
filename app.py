import os
import streamlit as st
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

st.set_page_config(page_title="RecallDesk AI", page_icon="🧠")

st.title("🧠 RecallDesk AI")
st.subheader("Your Smart Memory Assistant")

api_key = os.getenv("HINDSIGHT_API_KEY")
base_url = os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.ai")

if not api_key:
    st.error("Please add your Hindsight API key in .env")
    st.stop()

client = Hindsight(
    base_url=base_url,
    api_key=api_key
)

BANK_ID = "recalldesk-demo"

st.success("Connected to Hindsight Cloud!")

st.header("💾 Save a Memory")

memory = st.text_area("Enter information to remember:")

if st.button("Save Memory"):
    if memory.strip():
        try:
            client.retain(
                bank_id=BANK_ID,
                content=memory
            )
            st.success("Memory saved successfully!")
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter some information.")

st.divider()

st.header("🔍 Recall a Memory")

question = st.text_input("What do you want to remember?")

if st.button("Search Memory"):
    if question.strip():
        try:
            result = client.recall(
                bank_id=BANK_ID,
                query=question
            )

            if result.results:
                for item in result.results:
                    st.write("🧠", item.text)
            else:
                st.info("No matching memories found.")

        except Exception as e:
            st.error(f"Error: {e}")

st.divider()

st.header("✨ AI Memory Assistant")

prompt = st.text_input("Ask AI about your saved information:")

if st.button("Generate Answer"):
    if prompt.strip():
        try:
            answer = client.reflect(
                bank_id=BANK_ID,
                query=prompt
            )
            st.write(answer.text)

        except Exception as e:
            st.error(f"Error: {e}")