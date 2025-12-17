# reward_app_marks_cute_full.py
import streamlit as st
import pandas as pd
from pathlib import Path
import base64

st.set_page_config(page_title="For my sweet girl 🎀", layout="centered")

# ---------- Styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&family=Sacramento&display=swap');

body { background: linear-gradient(135deg,#ffe6f2,#ffd9ec); font-family:Poppins; }
.title { font-size:48px; text-align:center; font-family:Sacramento; color:#ff4fa3; }
.panel { background:white; border-radius:20px; padding:20px; box-shadow:0 8px 30px rgba(255,105,180,.2); }
.center { text-align:center; }
.confetti { position:absolute; font-size:26px; animation:up 3s infinite; }
@keyframes up { from{transform:translateY(0)} to{transform:translateY(-120px);opacity:0} }
</style>
""", unsafe_allow_html=True)

# ---------- Helpers ----------
def img(path, w=45):
    if Path(path).exists():
        b64 = base64.b64encode(Path(path).read_bytes()).decode()
        mime = "image/gif" if path.endswith(".gif") else "image/png"
        st.markdown(
            f"<div class='center'><img src='data:{mime};base64,{b64}' style='max-width:{w}%;'></div>",
            unsafe_allow_html=True
        )

def marks_to_grade(m):
    if m < 60: return "F 😎"
    if m < 65: return "D 🤩"
    if m < 70: return "C 😮"
    if m < 75: return "B 😲"
    if m < 80: return "A 😳"
    return "S 😵"

points = {"S 😵":120,"A 😳":95,"B 😲":75,"C 😮":55,"D 🤩":35,"F 😎":0}

courses = [
    "Corporate Accounting","Principles of Insurance","Corporate Law",
    "Environmental Science","Digital Marketing","Micro Economics",
    "Stock Market Operations","Stock Market Lab"
]
weights = [1,1,1,1,1,2,2,1]

# ---------- Session ----------
if "step" not in st.session_state:
    st.session_state.step = "marks"

# ---------- Header ----------
st.markdown("<div class='title'>Here’s your reward pookiee 🎀</div>", unsafe_allow_html=True)
img("ab.gif", 30)

# ---------- Marks ----------
if st.session_state.step == "marks":
    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    st.markdown("### Enter your marks my lady 💗")
    cols = st.columns(2)
    marks = []

    for i,c in enumerate(courses):
        m = cols[i%2].number_input(c,0,100,step=1,key=f"m{i}")
        marks.append(m)

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("💗 Calculate Rewards 💗"):
        rows, total = [], 0
        for c,m,w in zip(courses,marks,weights):
            g = marks_to_grade(m)
            raw = points[g]*w
            total += raw
            rows.append({"Course":c,"Marks":m,"Grade":g,"Points":raw})
        st.session_state.df = pd.DataFrame(rows)
        st.session_state.total = total
        st.session_state.step = "confirm"
        st.rerun()

# ---------- Confirm ----------
if st.session_state.step == "confirm":
    st.markdown("<div class='panel center'>", unsafe_allow_html=True)
    st.markdown("### Ohh so you really wanna get reward huh 😏")
    if st.button("YESSS MY SWEET BOII"):
        st.session_state.step = "me"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Me ----------
if st.session_state.step == "me":
    st.markdown("<div class='panel center'>", unsafe_allow_html=True)
    img("me.png")
    st.markdown("### Do you accept me as your gift?")
    if st.button("Of course babyyyy"):
        st.session_state.step = "gift"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Gift ----------
if st.session_state.step == "gift":
    st.markdown("<div class='panel center'>", unsafe_allow_html=True)
    img("gift.png")
    st.markdown("I’m already yours my sweetheart 💗")
    if st.button("I’m yours too 🙈"):
        st.session_state.step = "oil"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Oil ----------
if st.session_state.step == "oil":
    st.markdown("<div class='panel center'>", unsafe_allow_html=True)
    img("oil.png")
    st.markdown(f"You wanna know what you got my princess? 👀💗💗💗💗")
    if st.button("Yep"):
        st.session_state.step = "final"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Final ----------
if st.session_state.step == "final":
    st.markdown("<div class='panel center'>", unsafe_allow_html=True)
    st.markdown("""
    <div style='position:relative;height:120px'>
      <div class='confetti' style='left:20%'>🎉</div>
      <div class='confetti' style='left:40%'>🎊</div>
      <div class='confetti' style='left:60%'>✨</div>
      <div class='confetti' style='left:80%'>🎉</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"## Congrats pookiee!! 💗 You scored **{st.session_state.total}** points")
    st.success("Aww, love you my princess ✨")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### Breakdown")
    st.dataframe(st.session_state.df, width='stretch')
