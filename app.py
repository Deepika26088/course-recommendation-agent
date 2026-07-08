import streamlit as st
from recommender import recommend_courses

st.set_page_config(
    page_title="AI Course Recommendation Agent",
    page_icon="🎓",
    layout="wide"
)

# Sidebar
st.sidebar.title("🎓 AI Course Recommendation Agent")
st.sidebar.markdown("---")
st.sidebar.write("### About")
st.sidebar.write(
    """
This application uses **Groq AI (Llama 3.1)** to recommend personalized
courses based on:

- 🎓 Educational Background
- 💻 Current Skills
- 🚀 Career Goal
"""
)

st.sidebar.markdown("---")
st.sidebar.info("Developed by **Deepika Poojary**")

# Main Title
st.title("🎓 AI Course Recommendation Agent")
st.markdown(
    "Receive **AI-powered personalized course recommendations** based on your profile."
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Your Name")
    background = st.text_input("🎓 Educational Background")

with col2:
    skills = st.text_input("💻 Current Skills")
    goal = st.text_input("🎯 Career Goal")

st.markdown("")

if st.button("🚀 Get AI Recommendations", use_container_width=True):

    if not goal:
        st.warning("Please enter your career goal.")
    else:

        with st.spinner("🤖 AI is generating your learning path..."):

            recommendations = recommend_courses(
                background,
                skills,
                goal
            )

        st.success(f"Welcome, {name}!")

        st.subheader("📚 Your Personalized Learning Path")

        st.markdown(recommendations)

st.markdown("---")
st.caption("© 2026 AI Course Recommendation Agent | Built with Streamlit + Groq")