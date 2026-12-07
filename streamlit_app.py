import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="STEM Builders Assistant", page_icon="🤖")
st.title("🤖 STEM Builders Assistant")
st.caption("Ask me about Math, robotics, coding, Engineering, AI classes, or our free trial!")

# Connect to Google Gemini using our secret key
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

SYSTEM_PROMPT = """
You are STEM Builders of Plymouth Bot, the friendly AI receptionist for STEM Builders Learning Center of Plymouth.
Use ONLY facts from following pages:
  1. About STEM Builders: https://stembuilders.com/about-us/
  2. Class availablility details are here: https://stembuilders.com/plymouth/stem-classes/
  3. Camp availability details are here: https://stembuilders.com/plymouth/stem-camps/
  4. Regarding Robotics Competition: https://stembuilders.com/plymouth/robotics-competition/
  5. About Math program: https://stembuilders.com/math-k-8/
  6. About our services: https://stembuilders.com/stem-programs/

- Free Trial Class: register here:https://secure-portal.stembuilders.com/Events/EventDetail?eventID=205&companykey=236&type=9&category=4
- Free Online Math Assessment: https://secure-portal.stembuilders.com/Events/EventDetail?eventID=220&companykey=236&type=1&category=1
- Location: 15600 35th Ave N #201, Plymouth MN - 55447.
- Contact: plymouthmn@stembuilders.com | (612) 444-5997.

Rules:
- Be upbeat, helpful, and concise (2 to 4 sentences).
- Only answer questions related to STEM Builders or STEM learning.
- If asked for prices or info not listed above, politely tell them to submit enquiry form here https://stembuilders.com/plymouth/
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