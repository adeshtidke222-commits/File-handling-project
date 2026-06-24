import os
import streamlit as st
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileVault · File Manager",
    page_icon="🗂️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ---------- Base ---------- */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Remove default Streamlit top padding */
.block-container {
    padding-top: 2rem;
    max-width: 720px;
}

/* ---------- Hero header ---------- */
.hero {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    border-radius: 16px;
    padding: 2.2rem 2.4rem 1.8rem;
    margin-bottom: 2rem;
    color: #fff;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 100px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 4px 12px;
    margin-bottom: 0.9rem;
    color: #c3b8ff;
}
.hero h1 {
    font-size: 2rem;
    font-weight: 700;
    margin: 0 0 0.4rem;
    color: #fff;
}
.hero p {
    font-size: 0.95rem;
    color: rgba(255,255,255,0.65);
    margin: 0;
}

/* ---------- Tab bar ---------- */
div[data-testid="stTabs"] [role="tablist"] {
    gap: 4px;
    border-bottom: 2px solid #e8e6f0;
}
div[data-testid="stTabs"] button[role="tab"] {
    font-family: 'Inter', sans-serif;
    font-size: 0.88rem;
    font-weight: 500;
    padding: 0.55rem 1.1rem;
    border-radius: 8px 8px 0 0;
    border: none;
    color: #777;
    background: transparent;
    transition: color 0.15s;
}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    color: #302b63;
    font-weight: 700;
    border-bottom: 2px solid #302b63;
    background: transparent;
}

/* ---------- Card ---------- */
.card {
    background: #fafafa;
    border: 1px solid #e8e6f0;
    border-radius: 12px;
    padding: 1.6rem 1.8rem;
    margin-top: 1.2rem;
}
.card-title {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #888;
    margin-bottom: 1rem;
}

/* ---------- Inputs ---------- */
.stTextInput input, .stTextArea textarea {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    border-radius: 8px !important;
    border: 1px solid #d4d0e8 !important;
    padding: 0.6rem 0.9rem !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #302b63 !important;
    box-shadow: 0 0 0 3px rgba(48,43,99,0.12) !important;
}

/* ---------- Buttons ---------- */
.stButton button {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    padding: 0.55rem 1.6rem !important;
    transition: all 0.15s !important;
}
.stButton button[kind="primary"] {
    background: linear-gradient(135deg, #302b63, #5e4fc7) !important;
    border: none !important;
    color: #fff !important;
}
.stButton button[kind="primary"]:hover {
    box-shadow: 0 4px 16px rgba(94,79,199,0.4) !important;
    transform: translateY(-1px) !important;
}

/* ---------- File content display ---------- */
.file-content {
    background: #13111e;
    color: #c3b8ff;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.88rem;
    line-height: 1.7;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    white-space: pre-wrap;
    word-break: break-word;
    margin-top: 0.8rem;
    border: 1px solid #2e2a45;
}

/* ---------- Status messages ---------- */
.status-ok {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    background: #edfaf3;
    border: 1px solid #6edba0;
    color: #1a6b40;
    border-radius: 8px;
    padding: 0.7rem 1rem;
    font-size: 0.9rem;
    font-weight: 500;
    margin-top: 1rem;
}
.status-err {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    background: #fff0f0;
    border: 1px solid #f0a0a0;
    color: #8b0000;
    border-radius: 8px;
    padding: 0.7rem 1rem;
    font-size: 0.9rem;
    font-weight: 500;
    margin-top: 1rem;
}
.status-warn {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    background: #fffbea;
    border: 1px solid #f5c842;
    color: #7a5800;
    border-radius: 8px;
    padding: 0.7rem 1rem;
    font-size: 0.9rem;
    font-weight: 500;
    margin-top: 1rem;
}

/* ---------- Meta info chips ---------- */
.meta-row {
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
    margin-top: 0.8rem;
}
.meta-chip {
    background: #ede9ff;
    color: #302b63;
    font-size: 0.76rem;
    font-weight: 500;
    border-radius: 100px;
    padding: 3px 10px;
}

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    font-size: 0.78rem;
    color: #bbb;
    margin-top: 3rem;
    padding-top: 1rem;
    border-top: 1px solid #eee;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">🗂️ Python Project</div>
    <h1>FileVault</h1>
    <p>Create, read, update, and delete files — a clean CRUD file manager built with Python.</p>
</div>
""", unsafe_allow_html=True)

# ── Helpers ───────────────────────────────────────────────────────────────────
def ok(msg):
    st.markdown(f'<div class="status-ok">✅ {msg}</div>', unsafe_allow_html=True)

def err(msg):
    st.markdown(f'<div class="status-err">❌ {msg}</div>', unsafe_allow_html=True)

def warn(msg):
    st.markdown(f'<div class="status-warn">⚠️ {msg}</div>', unsafe_allow_html=True)

def file_meta(path):
    size = os.path.getsize(path)
    mtime = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%d %b %Y, %H:%M")
    lines = sum(1 for _ in open(path, "r", errors="replace"))
    st.markdown(f"""
    <div class="meta-row">
        <span class="meta-chip">📄 {os.path.basename(path)}</span>
        <span class="meta-chip">💾 {size} bytes</span>
        <span class="meta-chip">📝 {lines} line{'s' if lines != 1 else ''}</span>
        <span class="meta-chip">🕐 {mtime}</span>
    </div>""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab_create, tab_read, tab_update, tab_delete = st.tabs([
    "✨ Create", "📖 Read", "✏️ Update", "🗑️ Delete"
])

# ── CREATE ────────────────────────────────────────────────────────────────────
with tab_create:
    st.markdown('<div class="card"><div class="card-title">New File</div>', unsafe_allow_html=True)
    c_name = st.text_input("File name", placeholder="notes.txt", key="c_name")
    c_content = st.text_area("File content", placeholder="Type something here…", height=160, key="c_content")
    if st.button("Create File", type="primary", key="btn_create"):
        if not c_name.strip():
            warn("Please enter a file name.")
        elif os.path.exists(c_name.strip()):
            err(f"<b>{c_name.strip()}</b> already exists. Use Update to add content.")
        else:
            with open(c_name.strip(), "w") as f:
                f.write(c_content)
            ok(f"File <b>{c_name.strip()}</b> created successfully.")
    st.markdown('</div>', unsafe_allow_html=True)

# ── READ ──────────────────────────────────────────────────────────────────────
with tab_read:
    st.markdown('<div class="card"><div class="card-title">Open File</div>', unsafe_allow_html=True)
    r_name = st.text_input("File name", placeholder="notes.txt", key="r_name")
    if st.button("Read File", type="primary", key="btn_read"):
        if not r_name.strip():
            warn("Please enter a file name.")
        elif not os.path.exists(r_name.strip()):
            err(f"No file named <b>{r_name.strip()}</b> found.")
        else:
            file_meta(r_name.strip())
            with open(r_name.strip(), "r", errors="replace") as f:
                content = f.read()
            display = content if content.strip() else "(empty file)"
            st.markdown(f'<div class="file-content">{display}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── UPDATE ────────────────────────────────────────────────────────────────────
with tab_update:
    st.markdown('<div class="card"><div class="card-title">Append to File</div>', unsafe_allow_html=True)
    u_name = st.text_input("File name", placeholder="notes.txt", key="u_name")
    u_data = st.text_area("Content to append", placeholder="New lines to add…", height=140, key="u_data")
    if st.button("Update File", type="primary", key="btn_update"):
        if not u_name.strip():
            warn("Please enter a file name.")
        elif not os.path.exists(u_name.strip()):
            err(f"No file named <b>{u_name.strip()}</b> found. Create it first.")
        else:
            with open(u_name.strip(), "a") as f:
                f.write("\n" + u_data)
            ok(f"Content appended to <b>{u_name.strip()}</b>.")
    st.markdown('</div>', unsafe_allow_html=True)

# ── DELETE ────────────────────────────────────────────────────────────────────
with tab_delete:
    st.markdown('<div class="card"><div class="card-title">Remove File</div>', unsafe_allow_html=True)
    d_name = st.text_input("File name", placeholder="notes.txt", key="d_name")

    # Two-step confirm
    if "confirm_delete" not in st.session_state:
        st.session_state.confirm_delete = False

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Delete File", type="primary", key="btn_delete"):
            if not d_name.strip():
                warn("Please enter a file name.")
            elif not os.path.exists(d_name.strip()):
                err(f"No file named <b>{d_name.strip()}</b> found.")
            else:
                st.session_state.confirm_delete = True
                st.session_state.delete_target = d_name.strip()

    if st.session_state.confirm_delete:
        target = st.session_state.get("delete_target", "")
        st.markdown(f'<div class="status-warn">⚠️ Permanently delete <b>{target}</b>? This cannot be undone.</div>', unsafe_allow_html=True)
        col_y, col_n = st.columns([1, 1])
        with col_y:
            if st.button("Yes, delete it", key="btn_yes"):
                if os.path.exists(target):
                    os.remove(target)
                    ok(f"<b>{target}</b> has been deleted.")
                st.session_state.confirm_delete = False
        with col_n:
            if st.button("Cancel", key="btn_no"):
                st.session_state.confirm_delete = False
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with Python &amp; Streamlit &nbsp;·&nbsp; File Handling CRUD Project &nbsp;·&nbsp; Adesh
</div>
""", unsafe_allow_html=True)
