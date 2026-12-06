import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="STEM Builders Assistant", page_icon="🤖")
st.title("🤖 STEM Builders Assistant")
st.caption("Ask me about robotics, coding, AI classes, or our free Saturday trial!")

# Connect to Google Gemini using our secret key
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

SYSTEM_PROMPT = """
You are BuilderBot, the friendly AI receptionist for STEM Builders Learning Center.
Use ONLY these facts:
- Courses:
  1. Junior Robotics (Grades 3-5): Mondays & Wednesdays, 4:00 PM - 5:30 PM.
  2. Python Game Coding (Grades 5-8): Tuesdays & Thursdays, 4:30 PM - 6:00 PM.
  3. AI Web Chatbots with Streamlit (Grades 5-8): Saturdays, 10:00 AM - 11:30 AM.
- Free Trial Class: Every Saturday at 1:00 PM (registration required).
- Location: 120 Innovation Way, Suite 200.
- Contact: hello@stembuilders.example | (555) 014-7836.

Rules:
- Be upbeat, helpful, and concise (2 to 4 sentences).
- Only answer questions related to STEM Builders or STEM learning.
- If asked for prices or info not listed above, politely tell them to email hello@stembuilders.example.
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I am STEM Builders of plymouth Bot 👋 How can I help you?"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Ask a question about STEM Builders...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])]
        )
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.4,
                ),
            )
            reply = response.text
            st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})