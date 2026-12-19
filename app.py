import streamlit as st
from groq import Groq

st.set_page_config(page_title = "myapp_llm",layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launced by my self")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engineer","Network Engineer"])
difficulty = st.selectbox("Difficulty",["beginner","intermediate","Advancer"])
mymodel = st.selectbox("model",["qwen/qwen3.8-27b","openai/gpt-oss-20b","openai/gpt-oss-120b"])
np = st.slider("Number of question ",1,10,1)
key = st.secrets['GROQ_API_KEY']
prompt = "Give" + str(np) + "Frequently asked Interview Question with Answers for the job role" + role + "with" +difficulty+ "difficulty level"
with st.sidebar:

    st.title("⚙️ Settings")

    role = st.selectbox(
        "Job Role",
        ["Python Developer", "ML Developer", "Data Analyst",
         "Software Engineer", "DevOps Engineer", "Network Engineer"]
    )

    difficulty = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )

    model = st.selectbox(
        "Model",
        ["qwen/qwen3.8-27b", "openai/gpt-oss-20b",
         "openai/gpt-oss-120b"]
    )

    generate = st.button("Generate")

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
