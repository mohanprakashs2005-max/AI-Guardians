import streamlit as st
from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from transformers import pipeline

# IBM Watson setup
authenticator = IAMAuthenticator("iam-identity.apikey.create")
assistant = AssistantV2(version='2021-06-14', authenticator=authenticator)
assistant.set_service_url("your-service-url")
assistant_id = "your-assistant-id"
session_id = assistant.create_session(assistant_id=assistant_id).get_result()['session_id']

# Granite or HuggingFace fallback
granite_chat = pipeline("text-generation", model="ibm-granite/granite-3.3-8b-instruct")

st.title("💼 Personal Finance Chatbot")
user_type = st.selectbox("Who are you?", ["Student", "Professional"])
user_input = st.text_input("💬 Ask your financial question:")

def get_watson_response(text, tone):
    prompt = f"Respond as a {tone} to: {text}"
    response = assistant.message(
        assistant_id=assistant_id,
        session_id=session_id,
        input={'message_type': 'text', 'text': prompt}
    ).get_result()
    try:
        return response['output']['generic'][0]['text']
    except:
        return granite_chat(prompt, max_length=200)[0]['generated_text']

if user_input:
    reply = get_watson_response(user_input, user_type)
    st.markdown("### 🤖 Chatbot Response")
    st.write(reply)