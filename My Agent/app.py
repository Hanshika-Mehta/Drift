import streamlit as st
import os
import time
import math
import numpy as np
import openai

# ─────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Capital Punishment Debate",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* =========================================================
   GLOBAL
========================================================= */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: #f4f7fb;
    color: #0d1b2a;
}

.stApp {
    background: #f4f7fb;
}

.block-container {
    padding-top: 2rem !important;
}

/* =========================================================
   HEADER
========================================================= */

header[data-testid="stHeader"] {
    background: #ffffff !important;
    border-bottom: 1px solid #e2e8f0 !important;
    height: 3.2rem !important;
    min-height: 3.2rem !important;
    z-index: 10 !important;
}

/* Hide Streamlit toolbar */
[data-testid="stToolbar"] {
    display: none !important;
}

/* Hide colored top strip */
[data-testid="stDecoration"] {
    display: none !important;
}

/* =========================================================
   SIDEBAR OPEN BUTTON
========================================================= */

[data-testid="collapsedControl"] {
    position: fixed !important;
    top: 0.65rem !important;
    left: 0.75rem !important;
    z-index: 99999 !important;

    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

[data-testid="collapsedControl"] button {

    width: 2.3rem !important;
    height: 2.3rem !important;
    min-width: 2.3rem !important;

    background: #ffffff !important;
    color: #0d1b2a !important;

    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;

    box-shadow: 0 2px 8px rgba(0,0,0,0.08) !important;

    transition: all 0.2s ease !important;
}

[data-testid="collapsedControl"] button:hover {
    background: #dbeafe !important;
    border-color: #1a56db !important;
    transform: scale(1.03);
}

[data-testid="collapsedControl"] svg {
    fill: #0d1b2a !important;
    width: 18px !important;
    height: 18px !important;
}

/* =========================================================
   SIDEBAR
========================================================= */

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 2px solid #0d1b2a !important;
}

[data-testid="stSidebar"] .block-container {
    padding: 1.5rem 1.2rem !important;
}

/* Sidebar collapse button */
[data-testid="stSidebarCollapseButton"] button {
    color: #0d1b2a !important;
    background: #f1f5f9 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 6px !important;
}

[data-testid="stSidebarCollapseButton"] button:hover {
    background: #e2e8f0 !important;
}

/* Sidebar text */
[data-testid="stSidebar"],
[data-testid="stSidebar"] *:not(button):not(input):not(select):not(textarea) {
    color: #0d1b2a !important;
}

/* Labels */
[data-testid="stSidebar"] label {
    color: #475569 !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}

/* Inputs */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] select {
    border-radius: 6px !important;
}

/* =========================================================
   MAIN BUTTONS
========================================================= */

.stButton > button {
    background: #1a56db !important;
    color: white !important;

    border: none !important;
    border-radius: 8px !important;

    padding: 0.55rem 1.2rem !important;

    font-weight: 600 !important;

    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    background: #1648c0 !important;
}

/* =========================================================
   ROUND BADGE
========================================================= */

.round-badge {
    display:inline-block;
    background:#1a56db;
    color:white;
    padding:0.35rem 1rem;
    border-radius:20px;
    font-size:0.8rem;
    font-weight:600;
    margin-bottom:1.2rem;
}

/* =========================================================
   CHAT BUBBLES
========================================================= */

.bubble-pro {
    background: #dbeafe;
    border-left: 4px solid #1a56db;

    border-radius: 12px;

    padding: 1rem 1.2rem;
    margin: 1rem 0;

    max-width: 76%;
}

.bubble-con {
    background: #e0e7ff;
    border-left: 4px solid #4f46e5;

    border-radius: 12px;

    padding: 1rem 1.2rem;
    margin: 1rem 0 1rem auto;

    max-width: 76%;
}

.badge-pro,
.badge-con {

    display:inline-flex;

    align-items:center;
    justify-content:center;

    width:28px;
    height:28px;

    border-radius:50%;

    color:white;
    font-weight:700;
    font-size:0.75rem;

    margin-right:8px;
}

.badge-pro {
    background:#1a56db;
}

.badge-con {
    background:#4f46e5;
}

/* =========================================================
   MODERATOR CARD
========================================================= */

.moderator-card {
    background:#ffffff;

    border:1px solid #dbeafe;
    border-top:4px solid #1a56db;

    border-radius:12px;

    padding:1.5rem;

    margin-top:2rem;
}

/* =========================================================
   TEXTAREA
========================================================= */

textarea {
    border-radius: 8px !important;
}

/* =========================================================
   REMOVE FOOTER
========================================================= */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ── helpers: load files ──────────────────────────────────────────────────────

ROOT = os.path.dirname(os.path.abspath(__file__))

def load_text(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().strip()

def read_md(rel):
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return load_text(p)
    return ""

# ── validate required files ──────────────────────────────────────────────────
MISSING = []
API_PATH   = os.path.join(ROOT, "API.txt")
PRO_PDF    = os.path.join(ROOT, "Capital Punishment is a must.pdf")
CON_PDF    = os.path.join(ROOT, "Capital Punishment must be abolished.pdf")

if not os.path.exists(API_PATH):  MISSING.append("API.txt")
if not os.path.exists(PRO_PDF):   MISSING.append("Capital Punishment is a must.pdf")
if not os.path.exists(CON_PDF):   MISSING.append("Capital Punishment must be abolished.pdf")

if MISSING:
    st.markdown("<h1 style='font-family:Playfair Display,serif;'>⚖️ Capital Punishment Debate</h1>", unsafe_allow_html=True)
    for m in MISSING:
        st.markdown(f"<div class='error-card'>❌ <b>Missing file:</b> <code>{m}</code> — please place it in the project root and restart.</div>", unsafe_allow_html=True)
    st.stop()

# ── load API key ─────────────────────────────────────────────────────────────
import openai
_raw_key = load_text(API_PATH)
# handle possible "key=..." or plain key formats
if "=" in _raw_key and not _raw_key.startswith("sk-"):
    _raw_key = _raw_key.split("=", 1)[1].strip()
openai.api_key = _raw_key.strip()
client = openai.OpenAI(api_key=openai.api_key)

# ── PDF extraction ───────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def extract_pdf(path):
    try:
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            return "\n".join(p.extract_text() or "" for p in pdf.pages)
    except Exception:
        try:
            import PyPDF2
            with open(path, "rb") as f:
                r = PyPDF2.PdfReader(f)
                return "\n".join(pg.extract_text() or "" for pg in r.pages)
        except Exception as e:
            return ""

# ── chunking ─────────────────────────────────────────────────────────────────
def chunk_text(text, size=400, overlap=80):
    chunks, i = [], 0
    while i < len(text):
        chunks.append(text[i:i+size])
        i += size - overlap
    return chunks

# ── embedding ────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def embed_chunks(chunks_tuple):
    chunks = list(chunks_tuple)
    resp = client.embeddings.create(model="text-embedding-3-small", input=chunks)
    return np.array([d.embedding for d in resp.data])

def embed_query(query):
    resp = client.embeddings.create(model="text-embedding-3-small", input=[query])
    return np.array(resp.data[0].embedding)

def cosine_sim(a, b):
    n = np.linalg.norm(b, axis=1)
    n = np.where(n == 0, 1e-10, n)
    return (b @ a) / (np.linalg.norm(a) * n)

def retrieve(query, chunk_vecs, chunks, k=5):
    q = embed_query(query)
    sims = cosine_sim(q, chunk_vecs)
    top_k = np.argsort(sims)[::-1][:k]
    return [chunks[i] for i in top_k]

# ── markdown rule files ──────────────────────────────────────────────────────
GLOBAL_RULES = read_md(".agent/rules/debate-rules.md")
PRO_SKILL    = read_md(".agent/skills/debate-pro/SKILL.md")
PRO_EXAMPLE  = read_md(".agent/skills/debate-pro/examples/sample-pro-turn.md")
CON_SKILL    = read_md(".agent/skills/debate-con/SKILL.md")
CON_EXAMPLE  = read_md(".agent/skills/debate-con/examples/sample-con-turn.md")

HARDNESS_INSTRUCTIONS = {
    "Low":    ("Adopt a constructive tone. Acknowledge the opponent's valid points before rebutting.", 0.4),
    "Medium": ("Be firm and direct. Make minimal concessions; stay on point.", 0.6),
    "High":   ("Be aggressive and precise. Challenge every premise, demand evidence exactness, expose logical gaps.", 0.8),
}

def build_system_prompt(role, skill_md, example_md, hardness, context_chunks, tag):
    ctx = "\n---\n".join(context_chunks)
    hardness_instr, _ = HARDNESS_INSTRUCTIONS[hardness]
    return f"""
{GLOBAL_RULES}

---

{skill_md}

---

# Hardness Level: {hardness}
{hardness_instr}

---

# Retrieved Evidence (use ONLY these chunks; tag every claim {tag})
{ctx}

---

# Few-Shot Example (follow this exact output format)
{example_md}

---

# STRICT OUTPUT FORMAT (follow exactly every turn)
**Opponent Claim:** [One sentence summary of the opponent's most recent argument]
**Rebuttal:** [2–4 sentences countering that claim using retrieved evidence above]
**Evidence:** [One quote or paraphrase from the retrieved chunks, tagged {tag}]

If the retrieved chunks do not support a claim, write: "The available evidence does not address this directly {tag}."
Do NOT expose chain-of-thought, reasoning steps, or <thought> blocks. Output only the formatted response.
"""

def generate_turn(role, skill_md, example_md, hardness, history, pro_chunks, pro_vecs, con_chunks, con_vecs, top_k):
    tag = "[PRO]" if role == "PRO" else "[CON]"
    chunks = pro_chunks if role == "PRO" else con_chunks
    vecs   = pro_vecs   if role == "PRO" else con_vecs

    # retrieve against opponent's last message
    query = ""
    for h in reversed(history):
        if h["role"] != role:
            query = h["content"]
            break
    if not query and history:
        query = history[-1]["content"]
    if not query:
        query = "capital punishment"

    ctx = retrieve(query, vecs, chunks, k=top_k)
    sys_prompt = build_system_prompt(role, skill_md, example_md, hardness, ctx, tag)
    _, temp = HARDNESS_INSTRUCTIONS[hardness]

    messages = [{"role": "system", "content": sys_prompt}]
    for h in history:
        messages.append({
            "role": "user" if h["role"] != role else "assistant",
            "content": h["content"]
        })
    # add a user nudge for the first turn
    if not any(m["role"] == "user" for m in messages[1:]):
        messages.append({"role": "user", "content": "Please begin your opening argument."})

    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=temp,
        max_tokens=600,
    )
    return resp.choices[0].message.content.strip()

def generate_moderator_summary(history):
    transcript = "\n\n".join(
        f"{'Debater A (PRO)' if h['role']=='PRO' else 'Debater B (CON)'}: {h['content']}"
        for h in history
    )
    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a neutral academic moderator. Write a 3–5 sentence summary of the debate that is fair to both sides. Do not favor either position."},
            {"role": "user", "content": f"Here is the debate transcript:\n\n{transcript}\n\nProvide a neutral moderator summary."}
        ],
        temperature=0.5,
        max_tokens=300,
    )
    return resp.choices[0].message.content.strip()

# ── render a chat bubble ─────────────────────────────────────────────────────
def render_bubble(role, content):
    if role == "PRO":
        st.markdown(f"""
<div class='bubble-pro'>
  <div><span class='badge-pro'>A</span><span class='speaker-label-pro'>Debater A — PRO</span></div>
  <div style='margin-top:0.5rem;white-space:pre-wrap;'>{content}</div>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
<div class='bubble-con'>
  <div><span class='badge-con'>B</span><span class='speaker-label-con'>Debater B — CON</span></div>
  <div style='margin-top:0.5rem;white-space:pre-wrap;'>{content}</div>
</div>""", unsafe_allow_html=True)

# ── session state defaults ───────────────────────────────────────────────────
def init_state():
    defaults = {
        "history": [],
        "round": 0,
        "debate_done": False,
        "moderator_summary": "",
        "mode": None,
        "user_role": "Observer",
        "awaiting_user_input": False,
        "next_speaker": "PRO",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ── sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<h2 style='font-family:Playfair Display,serif;font-size:1.4rem;'>⚖️ Debate Controls</h2>", unsafe_allow_html=True)

    st.markdown("<div class='section-label'>Rounds</div>", unsafe_allow_html=True)
    num_rounds = st.number_input("Number of rounds", min_value=1, max_value=10, value=3, step=1, label_visibility="collapsed")

    st.markdown("<div class='section-label'>Hardness</div>", unsafe_allow_html=True)
    hardness = st.selectbox("Hardness", ["Low", "Medium", "High"], label_visibility="collapsed")

    st.markdown("<div class='section-label'>Mode</div>", unsafe_allow_html=True)
    mode = st.radio("Mode", ["Manual", "Automatic"], label_visibility="collapsed")

    if mode == "Manual":
        st.markdown("<div class='section-label'>Your Role</div>", unsafe_allow_html=True)
        user_role = st.radio("Play as", ["Observer", "PRO", "CON"], label_visibility="collapsed")
    else:
        user_role = "Observer"

    st.markdown("<div class='section-label'>RAG Settings</div>", unsafe_allow_html=True)
    top_k      = st.slider("Top-K chunks", 1, 10, 5)
    chunk_size = st.slider("Chunk size",  200, 800, 400, step=50)
    overlap    = st.slider("Overlap",      20, 200,  80, step=20)

    st.markdown("---")
    if st.button("🔄 Reset Debate", use_container_width=True):
        for k in ["history","round","debate_done","moderator_summary","mode","awaiting_user_input","next_speaker"]:
            if k in st.session_state:
                del st.session_state[k]
        st.rerun()

# ── load & embed PDFs (cached) ───────────────────────────────────────────────
with st.spinner("Loading documents and building embeddings…"):
    pro_text   = extract_pdf(PRO_PDF)
    con_text   = extract_pdf(CON_PDF)
    pro_chunks = chunk_text(pro_text, chunk_size, overlap)
    con_chunks = chunk_text(con_text, chunk_size, overlap)
    pro_vecs   = embed_chunks(tuple(pro_chunks))
    con_vecs   = embed_chunks(tuple(con_chunks))

# ── main header ─────────────────────────────────────────────────────────────
st.markdown("<h1 style='font-family:Inter,sans-serif;font-weight:700;color:#0d1b2a;margin-bottom:0;'>⚖️ Capital Punishment Debate</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#64748b;margin-top:0.3rem;font-size:0.95rem;'>An AI-powered structured debate grounded in document evidence.</p>", unsafe_allow_html=True)

# round badge
current_round = math.ceil(len(st.session_state.history) / 2)
display_round = min(current_round + 1, num_rounds) if not st.session_state.debate_done else num_rounds
st.markdown(f"<div class='round-badge'>Round {display_round} of {num_rounds}</div>", unsafe_allow_html=True)

# ── render existing history ──────────────────────────────────────────────────
for turn in st.session_state.history:
    render_bubble(turn["role"], turn["content"])

# ── moderator summary (if done) ──────────────────────────────────────────────
if st.session_state.debate_done:
    if not st.session_state.moderator_summary:
        with st.spinner("Generating moderator summary…"):
            st.session_state.moderator_summary = generate_moderator_summary(st.session_state.history)
    st.markdown(f"""
<div class='moderator-card'>
  <h3>⚖️ Moderator Summary</h3>
  <p>{st.session_state.moderator_summary}</p>
</div>""", unsafe_allow_html=True)
    st.stop()

# ── determine if debate should advance ──────────────────────────────────────
completed_rounds = len(st.session_state.history) // 2
if completed_rounds >= num_rounds:
    st.session_state.debate_done = True
    st.rerun()

next_speaker = "PRO" if len(st.session_state.history) % 2 == 0 else "CON"

def do_generate(role):
    skill  = PRO_SKILL  if role == "PRO" else CON_SKILL
    ex     = PRO_EXAMPLE if role == "PRO" else CON_EXAMPLE
    with st.spinner("Generating…"):
        response = generate_turn(role, skill, ex, hardness,
                                 st.session_state.history,
                                 pro_chunks, pro_vecs, con_chunks, con_vecs, top_k)
    st.session_state.history.append({"role": role, "content": response})
    st.rerun()

# ── AUTOMATIC MODE ───────────────────────────────────────────────────────────
if mode == "Automatic":
    if st.button("▶ Run Full Debate", use_container_width=True, type="primary"):
        progress = st.progress(0)
        total_turns = num_rounds * 2
        for i in range(len(st.session_state.history), total_turns):
            role   = "PRO" if i % 2 == 0 else "CON"
            skill  = PRO_SKILL  if role == "PRO" else CON_SKILL
            ex     = PRO_EXAMPLE if role == "PRO" else CON_EXAMPLE
            with st.spinner(f"Generating {role} turn…"):
                resp = generate_turn(role, skill, ex, hardness,
                                     st.session_state.history,
                                     pro_chunks, pro_vecs, con_chunks, con_vecs, top_k)
            st.session_state.history.append({"role": role, "content": resp})
            progress.progress((i + 1) / total_turns)
        st.session_state.debate_done = True
        st.rerun()

# ── MANUAL MODE ──────────────────────────────────────────────────────────────
else:
    is_user_turn = (user_role != "Observer") and (next_speaker == user_role)

    if is_user_turn:
        st.markdown(f"<div class='section-label'>Your turn as {user_role}</div>", unsafe_allow_html=True)
        user_arg = st.text_area("Type your argument:", height=130, key=f"user_input_{len(st.session_state.history)}")
        if st.button("Submit My Argument", type="primary"):
            if user_arg.strip():
                st.session_state.history.append({"role": next_speaker, "content": user_arg.strip()})
                st.rerun()
            else:
                st.warning("Please type an argument before submitting.")
    else:
        label_color = "#0f1f3d" if next_speaker == "PRO" else "#6b1a1a"
        if st.button(f"Generate {next_speaker} Response →", type="primary",
                     use_container_width=False):
            do_generate(next_speaker)
