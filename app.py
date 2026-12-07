import streamlit as st

st.set_page_config(
    page_title="Neet Dost 2.0",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #101827;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stChatMessage {
    background: #1d293b;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎓 Neet Dost 2.0")
st.caption("Your personal NEET study companion")

subject = st.selectbox(
    "Choose your subject",
    ["Biology", "Physics", "Chemistry"]
)

mode = st.selectbox(
    "Choose your study mode",
    ["Ask Doubt", "Quick Revision", "NEET MCQ"]
)

st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = []

if mode == "NEET MCQ":
    questions = {
        "Biology": (
            "Which organelle is known as the powerhouse of the cell?",
            ["Ribosome", "Mitochondria", "Golgi body", "Nucleus"],
            1,
            "Mitochondria produce most cellular ATP."
        ),
        "Physics": (
            "What is the SI unit of force?",
            ["Joule", "Watt", "Newton", "Pascal"],
            2,
            "The SI unit of force is Newton."
        ),
        "Chemistry": (
            "What is the atomic number of oxygen?",
            ["6", "7", "8", "16"],
            2,
            "Oxygen has atomic number 8."
        )
    }

    q, options, answer, explanation = questions[subject]

    st.subheader("📝 Practice Question")
    st.write(q)

    choice = st.radio("Select your answer", options)

    if st.button("Submit Answer"):
        if options.index(choice) == answer:
            st.success("Correct! +4 marks 🎉")
        else:
            st.error("Incorrect! -1 mark")
        st.info(explanation)

else:
    st.subheader("💬 Ask Neet Dost")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask your NEET question...")

    if prompt:
        st.session_state.messages.append(
            {"role": "user", "content": prompt}
        )

        with st.chat_message("user"):
            st.write(prompt)

        response = (
            f"Welcome to Neet Dost 2.0!\n\n"
            f"Subject: {subject}\n\n"
            f"Your question: {prompt}\n\n"
            "This is the starter demo. The real AI model "
            "will be connected in our next development stage."
        )

        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )

        with st.chat_message("assistant"):
            st.write(response)

st.divider()
st.caption("Made for NEET aspirants | Neet Dost 2.0")
