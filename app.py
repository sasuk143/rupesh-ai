import streamlit as st
from groq import Groq
import os

st.set_page_config(page_title="Rupesh AI", page_icon="🤖")
st.title("🤖 Rupesh Coding AI")
st.write("Your personal coding assistant 💻")

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

language = st.selectbox("Select Language", [
    "Python", "C", "C++", "C#", "Java", "JavaScript", "TypeScript",
    "HTML", "CSS", "PHP", "Ruby", "Swift", "Kotlin", "Go", "Rust",
    "R", "MATLAB", "Scala", "Perl", "Shell/Bash", "SQL", "SQL Plus", "Assembly"
])

user_input = st.text_area("Ask coding question:")

if st.button("Generate Code"):
    if user_input:
        with st.spinner("Thinking..."):
            try:
                if language in ["SQL", "SQL Plus"]:
                    prompt = f"Write a {language} query to: {user_input}. Give only the query with brief comments."
                else:
                    prompt = f"Write a {language} program to: {user_input}. Give only the code with brief comments."

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                result = response.choices[0].message.content
                st.subheader("💡 Output:")
                st.code(result, language="sql" if "SQL" in language else language.lower())
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Enter something!")