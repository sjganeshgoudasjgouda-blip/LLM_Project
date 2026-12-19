import streamlit as st
import groq as Groq
from groq import Groq
st.set_page_config(page_title = "myapp_llm",layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by my self")
st.caption("This application generates Questions and answers for interviews") 
role = st.selectbox("job role",["python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engineer","Network Engineer"])
difficulty= st.selectbox("Difficulty",["Beginner","intermediate","Advanced"])
mymodel = st.selectbox("model",["qwen/qwen3,8-27b","openai/gpt-oss-20b","openai/gpt-oss-120b"])
key = st.secrets['GROQ_API_KEY']
prompt = "Give 5 Frequently asked Interview Question with Answer for the job role" + role + "with" + difficulty + " Difficulty level"
Client = Groq(api_key = key)
if st.button("Generate"):
  response = Client.chat.completions.create(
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
st.caption("Powered by Github and streamlit")
