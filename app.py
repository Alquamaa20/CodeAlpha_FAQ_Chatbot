import streamlit as st
st.sidebar.title("About")
st.sidebar.info(
    "FAQ Chatbot developed by Alquama Arsalan Khan for the CodeAlpha Artificial Intelligence Internship."
)

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")

st.title("🤖 FAQ Chatbot")
st.subheader("Ask a question and get an instant answer!")
faq = {
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is python": "Python is a popular programming language.",
    "what is machine learning": "Machine Learning enables computers to learn from data.",
    "what is data science": "Data Science is the study of data to extract insights.",
    "what is chatbot": "A chatbot is a program that can interact with users through text.",
    "what is deep learning": "Deep Learning is a subset of Machine Learning based on neural networks.",
    "what is streamlit": "Streamlit is a Python framework used to create web applications.",
    "what is github": "GitHub is a platform used for hosting and managing code repositories.",
    "what is coding": "Coding is the process of writing instructions for computers.",
    "what is artificial intelligence": "Artificial Intelligence enables machines to simulate human intelligence."
}
st.write(f"📚 Total FAQs Available: {len(faq)}")

question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    question = question.lower().strip()

    if question in faq:
        st.success(faq[question])
    else:
        st.error("Sorry, I don't know the answer to that question.")