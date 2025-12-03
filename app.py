# reward_app_final_rawpoints_centered.py
import streamlit as st
import pandas as pd
from pathlib import Path
import base64
import time
import math

st.set_page_config(page_title="For my sweet girl 🎀", layout="centered")

# ---------------- Styling (with confetti & full centering support) ----------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;900&family=Sacramento&display=swap');

    :root{
      --bg1: #ffe6f2;
      --bg2: #ffd9ec;
      --accent: #ff4fa3;
      --accent-light: #ff7fc1;
      --text-dark: #5b2a43;
      --card-bg: rgba(255,255,255,0.85);
    }

    body {
      background: linear-gradient(135deg, var(--bg1) 0%, var(--bg2) 100%);
      font-family: 'Poppins', sans-serif;
    }

    /* Floating hearts animation (header) */
    @keyframes floatHearts {
      0% { transform: translateY(0) scale(1); opacity: 1; }
      100% { transform: translateY(-120px) scale(1.4); opacity: 0; }
    }

    .floating-heart {
      position: absolute;
      font-size: 22px;
      animation: floatHearts 3s linear infinite;
      opacity: 0.7;
    }

    .heart1 { left: 20%; animation-delay: 0s; }
    .heart2 { left: 70%; animation-delay: 0.6s; }
    .heart3 { left: 45%; animation-delay: 1.2s; }
    .heart4 { left: 85%; animation-delay: 1.8s; }

    .title {
      font-size:48px;
      font-weight:900;
      color: var(--accent);
      text-align:center;
      font-family: 'Sacramento', cursive;
      margin-bottom: -10px;
      margin-top: -12px;
      text-shadow: 0px 0px 14px rgba(255, 105, 180, 0.4);
    }

    .subtitle {
      color: var(--text-dark);
      margin-top: 0px;
      margin-bottom: 16px;
      font-size:16px;
      text-align:center;
      opacity: 0.85;
    }

    .panel {
      background: var(--card-bg);
      border-radius:20px;
      padding:20px;
      box-shadow: 0 8px 30px rgba(255, 105, 180, 0.18);
      border: 1px solid rgba(255, 105, 180, 0.18);
      backdrop-filter: blur(8px);
    }

    /* Confetti animation */
    .confetti-wrap {
      position: relative;
      height: 120px;
      overflow: visible;
      margin-bottom: 12px;
    }
    .confetti {
      position: absolute;
      font-size: 28px;
      animation: confettiUp 3s linear infinite;
      opacity: 0.95;
    }
    .c1 { left: 10%; top: 80px; animation-delay: 0s; }
    .c2 { left: 30%; top: 90px; animation-delay: 0.2s; }
    .c3 { left: 50%; top: 80px; animation-delay: 0.4s; }
    .c4 { left: 70%; top: 90px; animation-delay: 0.6s; }
    .c5 { left: 90%; top: 85px; animation-delay: 0.8s; }

    @keyframes confettiUp {
      0% { transform: translateY(0) scale(1); opacity: 1; }
      70% { transform: translateY(-90px) scale(1.1); opacity: 0.9; }
      100% { transform: translateY(-160px) scale(0.9); opacity: 0; }
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# Hearts in header
st.markdown("""
<div class="floating-heart heart1">💖</div>
<div class="floating-heart heart2">💕</div>
<div class="floating-heart heart3">💗</div>
<div class="floating-heart heart4">💞</div>
""", unsafe_allow_html=True)

# ---------------- File embed function ----------------
def embed_local_image_b64(path: Path, max_width_pct: int = 60):
    if not path.exists():
        st.warning(f"{path.name} missing.")
        return False
    data = path.read_bytes()
    mime = "image/gif" if path.suffix.lower() == ".gif" else "image/png"
    b64 = base64.b64encode(data).decode()
    st.markdown(
        f"""
        <div style="text-align:center;">
            <img src="data:{mime};base64,{b64}" 
                 style="max-width:{max_width_pct}%; height:auto;"/>
        </div>
        """,
        unsafe_allow_html=True,
    )
    return True

# ---------------- Load media ----------------
TOP_GIF = Path("ab.gif")
RESULT_GIF = Path("abc.gif")
ME_IMG = Path("me.png")
GIFT_IMG = Path("gift.png")
OIL_IMG = Path("oil.png")

# ---------------- Session state ----------------
if "step" not in st.session_state:
    st.session_state.step = "start"

if "final_score_raw" not in st.session_state:
    st.session_state.final_score_raw = None

if "display_voucher" not in st.session_state:
    st.session_state.display_voucher = None

# ---------------- Header ----------------
st.markdown('<div class="title">Here\'s your reward pookiee 🎀</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Pick your grades for each subject my lady. Last two exams have double weight 👀💕</div>', unsafe_allow_html=True)

embed_local_image_b64(TOP_GIF, 30)

st.markdown('<div class="sparkle-line"></div>', unsafe_allow_html=True)

# ---------------- Grade system (RAW points) ----------------
courses = [
    "Corporate Accounting",
    "Principles of Insurance",
    "Corporate Law",
    "Environmental Science",
    "Digital Marketing",
    "Micro Economics",
    "Stock Market Operations",
    "Stock Market Lab"
]

grade_labels = [
    "Choose grade",
    "S 😵",
    "A 😳",
    "B 😲",
    "C 😮",
    "D 🤩",
    "E 😜",
    "F 😎"
]

label_to_points = {
    "S 😵": 120,
    "A 😳": 95,
    "B 😲": 75,
    "C 😮": 55,
    "D 🤩": 35,
    "E 😜": 15,
    "F 😎": 0
}

weights = [1,1,1,1,1,2,2,1]

# ---------------- Grade selection ----------------
st.markdown("<div class='panel'>", unsafe_allow_html=True)
st.markdown("### Pick your grades princess 👸✨", unsafe_allow_html=True)

cols = st.columns(2)
grade_choices = []
for i, c in enumerate(courses, 1):
    g = cols[(i-1)%2].selectbox(f"Exam {i}: {c}", grade_labels, index=0, key=f"g{i}")
    grade_choices.append(g)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Centered calculate button ----------------
c1, c2, c3 = st.columns([1,2,1])
with c2:
    if st.button("💗 Calculate Rewards 💗"):
        if any(x == "Choose grade" for x in grade_choices):
            st.error("Pick all grades my princess 💗")
        else:
            total = 0
            rows = []
            for (course, g, w) in zip(courses, grade_choices, weights):
                pts = label_to_points[g]
                raw = pts * w
                total += raw
                rows.append({
                    "Course": course,
                    "Grade": g,
                    "Base": pts,
                    "Weight": w,
                    "Raw": raw
                })
            st.session_state.final_score_raw = total
            st.session_state.display_voucher = total    # NO BOOSTING, NO SCALING
            st.session_state._df = pd.DataFrame(rows)
            st.session_state.step = "confirm1"
            st.rerun()

# ---------------- Step: Confirm intent ----------------
if st.session_state.step == "confirm1":
    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)
    st.markdown("### Ohh so you really wanna get reward huh 😏", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        cA, cB = st.columns(2)
        if cA.button("Yes"):
            st.session_state.step = "accept_me"
            st.rerun()
        if cB.button("YESSS MY SWEET BOII"):
            st.session_state.step = "accept_me"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Step: Accept me ----------------
if st.session_state.step == "accept_me":
    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)
    st.markdown("### Do you accept me as your gift?", unsafe_allow_html=True)
    embed_local_image_b64(ME_IMG, 45)

    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        cA, cB = st.columns(2)
        if cA.button("Yes"):
            st.session_state.step = "gift"
            st.rerun()
        if cB.button("Ofcourse babyyyyyyyy"):
            st.session_state.step = "gift"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Step: Gift image ----------------
if st.session_state.step == "gift":
    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)
    embed_local_image_b64(GIFT_IMG, 50)
    st.markdown("**I'm already your's my sweetheart 👀💗**", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        if st.button("I'm your's too 🙈"):
            st.session_state.step = "oil"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Step: Oil image ----------------
if st.session_state.step == "oil":
    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)
    embed_local_image_b64(OIL_IMG, 55)
    st.markdown(f"**Alright so you got {st.session_state.final_score_raw} right?**")

    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        if st.button("Yep"):
            st.session_state.step = "pre_reveal"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Step: Pre reveal ----------------
if st.session_state.step == "pre_reveal":
    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)
    st.markdown("I said you'll get something useful yet simple, right? My sweetiee 💗")

    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        if st.button("Click to reveal"):
            st.session_state.step = "loading"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Step: Loading ----------------
if st.session_state.step == "loading":
    p = st.empty()
    msgs = [
        "Checking your efforts...",
        "Checking time spent studying...",
        "Checking your focus & dedication...",
        "Preparing your gift..."
    ]
    for m in msgs:
        p.info(m)
        time.sleep(1.1)
    p.empty()
    st.session_state.step = "reveal"
    st.rerun()

# ---------------- Step: Final reveal (fixed) ----------------
if st.session_state.step == "reveal":
    voucher = st.session_state.display_voucher

    st.markdown("<div class='panel' style='text-align:center;'>", unsafe_allow_html=True)

    # Floating confetti
    st.markdown("""
      <div class="confetti-wrap">
        <div class="confetti c1">🎉</div>
        <div class="confetti c2">🎊</div>
        <div class="confetti c3">✨</div>
        <div class="confetti c4">🎉</div>
        <div class="confetti c5">🎊</div>
      </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f"## Congrats pookiee!! You got an Amazon Pay voucher of ₹{voucher} 🎉🎉",
        unsafe_allow_html=True
    )

    # centered finish button
    c1, c2, c3 = st.columns([1,2,1])
    with c2:
        pressed_finish = st.button("Awww myy honeyyyyyyyy 🙈")

    if pressed_finish:
        st.success("Aww, love you my princess ✨.")
        # optional: reset or keep final state
        # st.session_state.step = "start"
        # st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    # breakdown and download
    st.markdown('<div class="sparkle-line"></div>', unsafe_allow_html=True)
    if "_df" in st.session_state:
        st.markdown("### Here's the breakdown so you can see how it added up")
        st.dataframe(st.session_state._df, use_container_width=True)
        st.markdown(f"**Raw computed score:** {int(round(st.session_state.final_score_raw or 0))}", unsafe_allow_html=True)
        csv = st.session_state._df.to_csv(index=False).encode()
        st.download_button("💌 Download Breakdown", csv, "reward_breakdown.csv", "text/csv")
    else:
        st.info("No breakdown available.")

