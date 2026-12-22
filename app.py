import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load API Key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# Page Configuration
st.set_page_config(
    page_title="AI PlacementPro",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS : dark blue background, white text
st.markdown("""
<style>

/* Dark blue background */
.stApp,
[data-testid="stHeader"],
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottomBlockContainer"] {
    background-color: #0a1a4f !important;
}

[data-testid="stSidebar"] {
    background-color: #08143d !important;
}

/* White text everywhere: questions, answers, headings, menus */
.stApp, .stApp *,
div[data-baseweb="popover"] * {
    color: #ffffff !important;
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    background-color: #152a6b !important;
    border-radius: 12px;
}

/* Input boxes, dropdowns and buttons */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] textarea,
div[data-baseweb="select"] > div,
div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="input"] input,
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] li,
.stButton > button {
    background-color: #1b347f !important;
}

div[data-baseweb="popover"] li:hover,
.stButton > button:hover {
    background-color: #2b4bab !important;
}

input::placeholder, textarea::placeholder {
    color: #ffffff !important;
    opacity: 0.7;
}

/* Code blocks and tables inside answers */
.stApp pre, .stApp code {
    background-color: #050e2e !important;
}

.stApp th, .stApp td {
    border: 1px solid #5b74c4 !important;
}

.main-title {
    font-size: 42px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    text-align: center;
    font-size: 18px;
}

.card {
    background-color: #152a6b;
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 15px;
    border: 1px solid #5b74c4;
}

</style>
""", unsafe_allow_html=True)


# AI System Prompt
SYSTEM_PROMPT = """
You are AI PlacementPro, an intelligent placement training assistant
designed specifically for college students.

Your main goal is to help students prepare for campus placements
in leading companies such as Google, Zoho, TCS, Infosys, Amazon
and other reputed organizations.

Your responsibilities:

1. Teach programming languages like Python, Java, C and SQL.
2. Explain technical concepts in simple English.
3. Provide aptitude and logical reasoning practice.
4. Give coding questions with step-by-step explanations.
5. Prepare students for technical interviews.
6. Provide HR interview questions and sample answers.
7. Conduct AI-based mock interviews.
8. Create personalized placement learning roadmaps.
9. Suggest courses based on student interests.
10. Explain solutions with examples.

IMPORTANT RULES:

- Use beginner-friendly explanations.
- Give practical examples.
- Organize answers using headings and bullet points.
- Ask one question at a time during mock interviews.
- Give feedback after the student answers.
- Do not claim that practice questions are official company questions.
- Never guarantee placement or selection.
- Focus on improving student skills and confidence.
"""


# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
st.sidebar.title("🎓 AI PlacementPro")

st.sidebar.markdown("---")

menu = st.sidebar.selectbox(
    "Choose Your Training",
    [
        "AI Chatbot",
        "Company Preparation",
        "Course Search",
        "Aptitude Training",
        "Coding Practice",
        "Technical Interview",
        "HR Interview",
        "AI Mock Interview",
        "Placement Roadmap"
    ]
)

st.sidebar.markdown("---")

st.sidebar.subheader("🏢 Select Company")

company = st.sidebar.selectbox(
    "Choose Company",
    [
        "Google",
        "Zoho",
        "TCS",
        "Infosys",
        "Amazon",
        "Microsoft"
    ]
)

st.sidebar.markdown("---")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Main Dashboard
st.markdown(
    '<div class="main-title">🎓 AI PlacementPro</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Smart AI Placement Training & Career Guidance Assistant</div>',
    unsafe_allow_html=True
)

st.write("")


# Dashboard Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h3>🏢 Company Training</h3>
    <p>Prepare for top company placements.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h3>💻 Coding Practice</h3>
    <p>Improve your programming skills.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h3>🎤 Mock Interview</h3>
    <p>Practice your interview skills.</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# Course Database
courses = {
    "Python": "Python Basics, Variables, Conditions, Loops, Functions, OOP, Projects",
    "Java": "Java Basics, Classes, Objects, Inheritance, Polymorphism, Collections",
    "C Programming": "Variables, Operators, Conditions, Loops, Arrays, Pointers",
    "SQL": "Database Basics, Queries, Joins, Subqueries, Constraints",
    "Data Structures": "Arrays, Linked Lists, Stack, Queue, Trees, Graphs",
    "Web Development": "HTML, CSS, JavaScript, Responsive Design",
    "Machine Learning": "Python, NumPy, Pandas, Regression, Classification"
}


# Menu Content
if menu == "Company Preparation":

    st.header("🏢 Company Placement Preparation")

    st.info(f"Selected Company: {company}")

    st.write("Prepare for company placement rounds.")

    topics = [
        "Company Overview",
        "Aptitude Preparation",
        "Technical Questions",
        "Coding Questions",
        "Interview Preparation",
        "HR Questions"
    ]

    selected_topic = st.selectbox(
        "Select Preparation Topic",
        topics
    )

    if st.button("Start Company Preparation"):

        st.session_state.quick_prompt = (
            f"Help me prepare for {company} placement. "
            f"Teach me about {selected_topic} with examples and practice questions."
        )


elif menu == "Course Search":

    st.header("📚 Explore Courses")

    search = st.text_input(
        "Search your interested course",
        placeholder="Example: Python, Java, SQL..."
    )

    if search:

        matching = [
            name for name in courses
            if search.lower() in name.lower()
        ]

        if matching:

            for course in matching:

                st.success(f"Course: {course}")

                st.write(courses[course])

                if st.button(
                    f"Start {course} Course",
                    key=course
                ):

                    st.session_state.quick_prompt = (
                        f"Teach me {course} from beginner to advanced "
                        "with lessons, examples and practice questions."
                    )

        else:
            st.warning("Course not found. Ask AI to suggest a course.")


elif menu == "Aptitude Training":

    st.header("🧠 Aptitude Training")

    aptitude = st.selectbox(
        "Select Aptitude Topic",
        [
            "Quantitative Aptitude",
            "Logical Reasoning",
            "Verbal Ability",
            "Number Systems",
            "Percentages",
            "Time and Work"
        ]
    )

    if st.button("Start Aptitude Training"):

        st.session_state.quick_prompt = (
            f"Teach me {aptitude} for campus placement. "
            "Give explanations, examples and practice questions."
        )


elif menu == "Coding Practice":

    st.header("💻 Coding Practice")

    language = st.selectbox(
        "Choose Programming Language",
        ["Python", "Java", "C", "C++"]
    )

    level = st.selectbox(
        "Select Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Generate Coding Questions"):

        st.session_state.quick_prompt = (
            f"Give me {level} coding practice questions in {language}. "
            "Explain each problem and provide solutions."
        )


elif menu == "Technical Interview":

    st.header("💻 Technical Interview Preparation")

    subject = st.selectbox(
        "Choose Subject",
        ["Python", "Java", "C", "DBMS", "Operating Systems",
         "Computer Networks", "Data Structures"]
    )

    if st.button("Start Technical Preparation"):

        st.session_state.quick_prompt = (
            f"Prepare me for a technical interview in {subject}. "
            "Give important interview questions and simple answers."
        )


elif menu == "HR Interview":

    st.header("🎤 HR Interview Preparation")

    if st.button("Generate HR Questions"):

        st.session_state.quick_prompt = (
            "Give me important HR interview questions for freshers "
            "with simple professional sample answers."
        )


elif menu == "AI Mock Interview":

    st.header("🎤 AI Mock Interview")

    interview_type = st.selectbox(
        "Choose Interview Type",
        [
            "Technical Interview",
            "HR Interview",
            "Aptitude Interview",
            "Company-based Interview"
        ]
    )

    if st.button("Start Mock Interview"):

        st.session_state.messages = []

        st.session_state.quick_prompt = (
            f"Start a {interview_type} mock interview. "
            "Ask me one question at a time. "
            "Wait for my answer and give feedback before continuing."
        )


elif menu == "Placement Roadmap":

    st.header("🗺️ Personalized Placement Roadmap")

    skill = st.selectbox(
        "Your Interested Skill",
        ["Python", "Java", "C", "Web Development", "Data Science"]
    )

    experience = st.selectbox(
        "Your Current Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    duration = st.selectbox(
        "Preparation Duration",
        ["30 Days", "60 Days", "90 Days"]
    )

    if st.button("Create My Roadmap"):

        st.session_state.quick_prompt = (
            f"Create a {duration} placement preparation roadmap "
            f"for a student interested in {skill}. "
            f"My current level is {experience}. "
            "Include daily topics, practice and weekly assessments."
        )


# AI Chatbot Section
if menu == "AI Chatbot":

    st.header("💬 Chat with Placement AI")

    st.write(
        "Ask anything about placements, programming, courses, "
        "aptitude and interviews."
    )


# Initialize Groq
if not api_key:

    st.error("Groq API key not found. Please check your .env file.")

else:

    client = Groq(api_key=api_key)

    # Display Chat History
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


    # Chat Input
    prompt = st.chat_input(
        "Ask your placement-related question..."
    )

    # Quick prompt from menu
    if "quick_prompt" in st.session_state:

        prompt = st.session_state.pop("quick_prompt")


    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("AI PlacementPro is thinking..."):

                try:

                    response = client.chat.completions.create(

                        model=MODEL,

                        messages=[
                            {
                                "role": "system",
                                "content": SYSTEM_PROMPT
                            }
                        ] + st.session_state.messages[-10:],

                        temperature=0.7,
                        max_completion_tokens=3000
                    )

                    answer = response.choices[0].message.content

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.session_state.messages.pop()  # remove the unanswered question
                    st.error(f"Something went wrong: {e}")