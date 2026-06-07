import streamlit as st
from agent import run_agent_stream

# ══════════════════════════════════════════════════════════
# Page config
# ══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AI Recipe Agent",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════
# CSS
# ══════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
.stApp {
    background:
        radial-gradient(ellipse at 15% 15%, rgba(124,58,237,0.3) 0%, transparent 45%),
        radial-gradient(ellipse at 85% 85%, rgba(6,182,212,0.2) 0%, transparent 45%),
        radial-gradient(ellipse at 85% 15%, rgba(236,72,153,0.15) 0%, transparent 40%),
        #080812;
}

#MainMenu, footer, header, .stDeployButton { display: none !important; }
.block-container {
    padding: 2rem 2rem 1rem 2rem !important;
    max-width: 100% !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.03) !important;
    backdrop-filter: blur(20px) !important;
    border-right: 1px solid rgba(255,255,255,0.07) !important;
}
[data-testid="stSidebar"] > div:first-child { padding-top: 1.5rem; }

/* ── Sidebar buttons ── */
[data-testid="stSidebar"] .stButton > button {
    width: 100% !important;
    text-align: left !important;
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
    color: rgba(255,255,255,0.7) !important;
    padding: 10px 14px !important;
    margin-bottom: 4px !important;
    font-size: 13px !important;
    transition: all 0.2s ease !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(124,58,237,0.2) !important;
    border-color: rgba(124,58,237,0.5) !important;
    color: #fff !important;
    transform: translateX(4px) !important;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 16px !important;
    padding: 16px !important;
    margin-bottom: 8px !important;
    backdrop-filter: blur(10px) !important;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: rgba(124,58,237,0.15) !important;
    border-color: rgba(124,58,237,0.3) !important;
}

/* ── Chat input ── */
[data-testid="stChatInput"] {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 16px !important;
    backdrop-filter: blur(20px) !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: rgba(124,58,237,0.6) !important;
    box-shadow: 0 0 0 3px rgba(124,58,237,0.15) !important;
}
[data-testid="stChatInput"] textarea { color: #fff !important; font-size: 15px !important; }
[data-testid="stChatInput"] textarea::placeholder { color: rgba(255,255,255,0.3) !important; }

/* ── Text ── */
p, li, span, label { color: rgba(255,255,255,0.8) !important; }
h1, h2, h3         { color: #ffffff !important; }
hr                 { border-color: rgba(255,255,255,0.08) !important; }

/* ── Error box ── */
.error-box {
    background: rgba(239,68,68,0.12);
    border: 1px solid rgba(239,68,68,0.35);
    border-radius: 12px;
    padding: 14px 18px;
    color: #fca5a5;
    font-size: 14px;
    margin: 8px 0;
}

/* ── Saved recipes ── */
.recipe-item {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 8px 12px;
    margin-bottom: 6px;
    font-size: 13px;
    color: rgba(255,255,255,0.6);
}

/* ── Badges ── */
.badge-row {
    display: flex; gap: 8px; flex-wrap: wrap;
    justify-content: center; margin-top: 12px;
}
.badge {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px; padding: 4px 14px;
    font-size: 12px; color: rgba(255,255,255,0.55); font-weight: 500;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: #7c3aed !important; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# Session state
# ══════════════════════════════════════════════════════════
if "messages"       not in st.session_state: st.session_state.messages       = []
if "saved"          not in st.session_state: st.session_state.saved          = []
if "prompt_inject"  not in st.session_state: st.session_state.prompt_inject  = None

# ══════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("### ⚡ Quick Prompts")
    st.markdown("---")

    quick_prompts = {
        "🍝  Italian dinner":        "Suggest an Italian dinner recipe with pasta",
        "🥗  Healthy vegan recipe":  "Give me a healthy vegan recipe for dinner",
        "⚡  Quick meal (20 min)":   "What can I cook in under 20 minutes?",
        "🛒  Shopping list":         "Generate a shopping list for making lasagna",
        "🔥  Calories in carbonara": "How many calories are in pasta carbonara?",
        "🔄  Substitute for butter": "I don't have butter, what can I substitute?",
        "👨‍🍳  Caramelize onions":     "How do I properly caramelize onions?",
        "🍰  Easy dessert":          "Suggest a simple dessert I can make at home",
    }

    for label, prompt in quick_prompts.items():
        if st.button(label, key=f"qp_{label}"):
            st.session_state.prompt_inject = prompt

    st.markdown("---")

    # ── Saved Recipes ──────────────────────────────────────
    st.markdown("### 📌 Saved Recipes")
    if st.session_state.saved:
        for recipe in st.session_state.saved[-5:]:
            st.markdown(f'<div class="recipe-item">📌 {recipe}</div>', unsafe_allow_html=True)
    else:
        st.caption("No saved recipes yet")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 Save last", key="save_btn"):
            for msg in reversed(st.session_state.messages):
                if msg["role"] == "assistant":
                    title = msg["content"].strip().split("\n")[0][:40].strip("#").strip()
                    st.session_state.saved.append(title)
                    st.success("Saved!")
                    break
            else:
                st.warning("Nothing to save.")
    with col2:
        if st.button("🗑️ Clear", key="clear_btn"):
            st.session_state.messages = []
            st.rerun()

    st.markdown("---")

    # ── About ─────────────────────────────────────────────
    st.markdown("### ℹ️ About")
    st.caption(
        "This agent uses **tool calling** to decide which action to take: "
        "recipe search, calorie check, ingredient substitution, "
        "shopping lists, and cooking tips."
    )
    st.markdown("""
    <div class="badge-row">
        <span class="badge">🦜 LangChain</span>
        <span class="badge">🤖 Ollama</span>
        <span class="badge">🐍 Python</span>
        <span class="badge">✅ Tools</span>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════
st.markdown("""
<div style="
    text-align:center; padding:36px 24px 28px;
    background:rgba(255,255,255,0.03);
    backdrop-filter:blur(20px);
    border:1px solid rgba(255,255,255,0.07);
    border-radius:24px; margin-bottom:24px;
    position:relative; overflow:hidden;
">
  <div style="position:absolute;top:0;left:0;right:0;height:2px;
    background:linear-gradient(90deg,#7c3aed,#db2777,#f59e0b,#10b981,#3b82f6);"></div>
  <div style="font-size:3em;margin-bottom:8px;">🍳</div>
  <h1 style="font-size:2.2em;font-weight:700;color:#fff;margin:0 0 8px;letter-spacing:-0.5px;">
    AI Recipe Agent
  </h1>
  <p style="color:rgba(255,255,255,0.4);margin:0;font-size:0.95em;">
    Your intelligent kitchen companion — ask anything about food & cooking
  </p>
  <div class="badge-row" style="margin-top:16px;">
    <span class="badge">🦜 LangChain 1.x</span>
    <span class="badge">🤖 Ollama · Qwen3</span>
    <span class="badge">🎨 Streamlit</span>
    <span class="badge">🐍 Python</span>
    <span class="badge">✅ Tool Calling</span>
    <span class="badge">🌊 Streaming</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
# CHAT HISTORY
# ══════════════════════════════════════════════════════════
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align:center;padding:48px 20px;color:rgba(255,255,255,0.3);font-size:14px;">
        <div style="font-size:3.5em;margin-bottom:12px;">👨‍🍳</div>
        <div style="font-size:1.1em;color:rgba(255,255,255,0.5);margin-bottom:6px;font-weight:500;">
            Welcome! I'm your AI Recipe Agent.
        </div>
        Ask me about recipes, calories, ingredient substitutes,<br>
        or any cooking technique — I'm here to help!
    </div>
    """, unsafe_allow_html=True)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🍲"):
        st.markdown(msg["content"])

# ══════════════════════════════════════════════════════════
# PROCESS MESSAGE — спільна функція зі стрімінгом
# ══════════════════════════════════════════════════════════
def process_message(prompt: str):
    """Display user message and stream assistant response."""

    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    # Stream assistant response
    with st.chat_message("assistant", avatar="🍲"):
        response_placeholder = st.empty()
        full_response = ""

        try:
            history_for_agent = st.session_state.messages[:-1]

            for chunk in run_agent_stream(prompt, history_for_agent):
                full_response += chunk
                # Show text as it streams in
                response_placeholder.markdown(full_response + "▌")

            # Final render without cursor
            response_placeholder.markdown(full_response)

        except ConnectionError:
            error_msg = (
                "❌ **Cannot connect to Ollama.**\n\n"
                "Make sure Ollama is running:\n```\nollama serve\n```"
            )
            response_placeholder.markdown(
                f'<div class="error-box">{error_msg}</div>',
                unsafe_allow_html=True,
            )
            full_response = error_msg

        except Exception as e:
            error_msg = f"⚠️ **Something went wrong:** {str(e)}\n\nPlease try again."
            response_placeholder.markdown(
                f'<div class="error-box">{error_msg}</div>',
                unsafe_allow_html=True,
            )
            full_response = error_msg

    st.session_state.messages.append({"role": "assistant", "content": full_response})

# ══════════════════════════════════════════════════════════
# QUICK PROMPT INJECTION
# ══════════════════════════════════════════════════════════
if st.session_state.prompt_inject:
    prompt = st.session_state.prompt_inject
    st.session_state.prompt_inject = None
    process_message(prompt)
    st.rerun()

# ══════════════════════════════════════════════════════════
# CHAT INPUT
# ══════════════════════════════════════════════════════════
if user_input := st.chat_input("Type ingredients you have, or ask anything about cooking..."):
    process_message(user_input)

# ══════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════
st.markdown("""
<div style="text-align:center;margin-top:32px;
    color:rgba(255,255,255,0.18);font-size:12px;letter-spacing:0.3px;">
    Built with ❤️ using Python · LangChain · Ollama · Streamlit &nbsp;|&nbsp; AI Recipe Agent v1.0
</div>
""", unsafe_allow_html=True)
