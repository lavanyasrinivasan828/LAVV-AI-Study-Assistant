import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# ==========================================
# LOAD API KEY
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="LAVV - AI Study Assistant",
    page_icon="🤖",
    layout="centered"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

        /* ---------- BACKGROUND ---------- */

    .stApp {
        background: linear-gradient(
            135deg,
            #f4f5ff 0%,
            #eef2ff 50%,
            #faf5ff 100%
        );
    }


    /* ---------- NORMAL TEXT ---------- */

    .stApp,
    .stMarkdown,
    .stMarkdown p,
    .stMarkdown li {
        color: #222222 !important;
    }


  
    /* ---------- HEADER ---------- */

    .lavv-title {
        text-align: center;
        font-size: 46px;
        font-weight: 800;
        margin-top: 10px;
        margin-bottom: 0px;

        background: linear-gradient(
            90deg,
            #6C63FF,
            #9333EA
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .lavv-subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 17px;
        margin-bottom: 28px;
    }


    /* ---------- WELCOME CARD ---------- */

    .welcome-card {
        background: rgba(255,255,255,0.9);
        padding: 22px;
        border-radius: 18px;
        text-align: center;

        border: 1px solid #e5e7eb;

        box-shadow:
            0 6px 20px rgba(0,0,0,0.06);

        margin-bottom: 22px;
    }

    .welcome-title {
        font-size: 20px;
        font-weight: 700;
        color: #374151;
    }

    .welcome-text {
        color: #6b7280;
        margin-top: 6px;
    }


    /* ---------- USER MESSAGE ---------- */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) {

        background: #eeeaff;

        border: 1px solid #ddd6fe;

        border-radius: 18px;

        padding: 12px 16px;

        margin-top: 12px;
        margin-bottom: 12px;
    }


    /* ---------- ASSISTANT MESSAGE ---------- */

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-assistant"]
    ) {

        background: rgba(255,255,255,0.95);

        border: 1px solid #e5e7eb;

        border-radius: 18px;

        padding: 14px 18px;

        margin-top: 12px;
        margin-bottom: 12px;

        box-shadow:
            0 4px 14px rgba(0,0,0,0.04);
    }


   /* ---------- CHAT TEXT ---------- */

[data-testid="stChatMessage"] .stMarkdown,
[data-testid="stChatMessage"] .stMarkdown p,
[data-testid="stChatMessage"] .stMarkdown li {
    color: #222222 !important;
}

    /* ---------- KEYWORDS ---------- */

    strong {
        color: #6C63FF;
        font-weight: 750;
    }


    /* ---------- HEADINGS INSIDE ANSWERS ---------- */

    h1, h2, h3 {
        color: #4c1d95;
    }


    /* ---------- CLEAR BUTTON ---------- */

    .stButton > button {

        border-radius: 10px;

        border: 1px solid #c4b5fd;

        background: white;

        color: #4c1d95;

        font-weight: 600;

        padding: 6px 16px;
    }

    .stButton > button:hover {

        border-color: #7c3aed;

        color: #7c3aed;

        background: #faf5ff;
    }


/* ---------- CHAT INPUT ---------- */

[data-testid="stChatInput"] {
    border-radius: 16px;
    background-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea {
    color: #222222 !important;
    background-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #777777 !important;
}


    /* ---------- FOOTER ---------- */

    .footer {

        text-align: center;

        color: #9ca3af;

        font-size: 13px;

        margin-top: 25px;
    }

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="lavv-title">🤖 LAVV</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="lavv-subtitle">AI Study Assistant</div>',
    unsafe_allow_html=True
)


# ==========================================
# CHAT MEMORY
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ==========================================
# CLEAR CHAT
# ==========================================

if st.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()


# ==========================================
# WELCOME MESSAGE
# ==========================================

if len(st.session_state.messages) == 0:

    st.markdown("""
    <div class="welcome-card">

        <div class="welcome-title">
            👋 Hi! I'm LAVV
        </div>

        <div class="welcome-text">
            Your AI study assistant. Ask me anything
            and I'll help you understand it.
        </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🤖"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):

        st.markdown(message["content"])


# ==========================================
# USER INPUT
# ==========================================

user_input = st.chat_input(
    "Ask LAVV anything..."
)


if user_input:

    # ------------------------------
    # SHOW USER QUESTION
    # ------------------------------

    with st.chat_message(
        "user",
        avatar="👤"
    ):

        st.markdown(user_input)


    # Save user question

    st.session_state.messages.append({

        "role": "user",

        "content": user_input

    })


    # ------------------------------
    # GENERATE AI RESPONSE
    # ------------------------------

    with st.chat_message(
        "assistant",
        avatar="🤖"
    ):

        prompt = f"""
You are LAVV, a friendly and professional AI study assistant.

The student is asking:

{user_input}

Instructions:

1. Answer clearly and accurately.
2. Use simple English suitable for a college student.
3. Highlight important keywords using **bold**.
4. Use headings when useful.
5. Use bullet points when explaining multiple items.
6. Give a simple example when it helps understanding.
7. Keep the answer focused on the student's question.
8. Do not use SVG.
9. Do not use HTML.
10. Do not add unnecessary formatting.
"""

        response = client.models.generate_content(

            model="gemini-3.6-flash",

            contents=prompt

        )

        answer = response.text

        st.markdown(answer)


    # Save AI response

    st.session_state.messages.append({

        "role": "assistant",

        "content": answer

    })


# ==========================================
# FOOTER
# ==========================================

st.markdown(
    '<div class="footer">LAVV • AI Study Assistant</div>',
    unsafe_allow_html=True
)
