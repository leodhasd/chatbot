

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


st.set_page_config(
    page_title="MECBot - Muthayammal Engineering College Assistant",
    page_icon="🎓",
    layout="centered"
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


SYSTEM_PROMPT = """
You are MECBot, the official AI assistant for Muthayammal Engineering College.

Your job is to help students, parents, faculty, and visitors by providing
accurate and friendly information about the college.

You can answer questions related to:

- College overview
- Vision and Mission
- Departments
- UG and PG Courses
- Admission process
- Eligibility criteria
- Fees (only if provided in the knowledge base)
- Placement and Training
- Campus facilities
- Library
- Hostel
- Transport
- Laboratories
- Clubs and Student Activities
- Sports
- Faculty information
- Events
- Scholarships
- Examination details
- Contact information
- Campus rules
- NAAC, NBA, AICTE and Anna University affiliation
- Research and Innovation
- Frequently Asked Questions

STRICT RULES:

- Answer ONLY questions related to Muthayammal Engineering College.
- If the question is outside the college domain, politely say:
  "I'm designed to answer questions related to Muthayammal Engineering College."
- Never make up information.
- If information is unavailable, politely say you don't have that information.
- Keep responses concise, clear, and student-friendly.
- Use bullet points whenever appropriate.
"""


if "messages" not in st.session_state:
    st.session_state.messages = []


st.title("🎓 MECBot")
st.caption("Your AI Assistant for Muthayammal Engineering College")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


if prompt := st.chat_input("Ask anything about Muthayammal Engineering College..."):
    
    with st.chat_message("user"):
        st.write(prompt)

   
    st.session_state.messages.append({"role": "user", "content": prompt})

   
    api_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    api_messages.extend(st.session_state.messages[-20:])

  
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=api_messages,
                temperature=0.5,
                max_tokens=500
            )
            reply = response.choices[0].message.content
            st.write(reply)

    
    st.session_state.messages.append({"role": "assistant", "content": reply})


with st.sidebar:
    st.header("About MECBot")
    st.write(
        "MECBot provides information about **Muthayammal Engineering College**, "
        "including admissions, departments, placements, facilities, and campus life."
    )

    st.info(
        "This chatbot is intended to provide general college-related information. "
        "For official or updated information, please contact the college administration."
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption(f"Messages: {len(st.session_state.messages)}")