import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm",layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launced by my self")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("Difficulty",["beginner","intermediate","Advancer"])
mymodel = st.selectbox("model",["qwen/qwen3.8-27b","openai/gpt-oss-20b","openai/gpt-oss-120b"])
key = st.secrets['GROQ_API_KEY']
prompt = "Give 5 Frequently asked Interview Question with Answers for the job role" + role + "with" +difficulty+ "difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
model = mymodel,
messages = [
{
"role" : "system",
"content" : "you are an experience Technical Interviewer"
},
{
"role" : "user",
"content" : prompt
}],
temperature = 0.3
)
  st.write(response.choices[0].message.content)
st.caption("Powered by GitHub and Streamlit")
age = st.slider("How old are you?", min_value=0, max_value=130, value=25, step=1)
st.write("You are", age, "years old.")
