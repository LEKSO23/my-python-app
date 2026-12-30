import random
import time
import streamlit as st

SYMBOLS = ["🍍", "🍑", "🍒", "🍓", "🍇", "🥥", "🏆"]
WEIGHTS = [5, 5, 10, 10, 10, 10, 50]
COST_PER_SPIN = 10


def spin_reels():
    reels = random.choices(SYMBOLS, weights=WEIGHTS, k=3)
    return reels[0], reels[1], reels[2]


st.set_page_config(page_title="Slot Machine", page_icon="🎰")
st.title("🎰 Python Slot Machine (Streamlit)")

if "balance" not in st.session_state:
    st.session_state.balance = 100
if "reels" not in st.session_state:
    st.session_state.reels = ("🍍", "🍑", "🍒")
if "message" not in st.session_state:
    st.session_state.message = "დააჭირე Spin-ს დასაწყებად!"

col1, col2 = st.columns(2)
col1.metric("ბალანსი", f"${st.session_state.balance}")
col2.metric("ფსონი", f"${COST_PER_SPIN}")

reel_placeholder = st.empty()
r1, r2, r3 = st.session_state.reels
reel_placeholder.markdown(f"## | {r1} | {r2} | {r3} |")

spin_disabled = st.session_state.balance < COST_PER_SPIN

if st.button("დატრიალება", disabled=spin_disabled, type="primary"):
    st.session_state.balance -= COST_PER_SPIN

    for _ in range(5):
        temp = spin_reels()
        reel_placeholder.markdown(f"## | {temp[0]} | {temp[1]} | {temp[2]} |")
        time.sleep(0.12)

    r1, r2, r3 = spin_reels()
    st.session_state.reels = (r1, r2, r3)
    reel_placeholder.markdown(f"## | {r1} | {r2} | {r3} |")

    if r1 == r2 == r3:
        winnings = 500 if r1 == "🏆" else 50
        st.session_state.balance += winnings
        st.session_state.message = (
            f"🎉 JACKPOT!!! მოიგე ${winnings}"
            if r1 == "🏆"
            else f"✨ მოიგე ${winnings}"
        )
    else:
        st.session_state.message = "❌ წააგე"

    st.rerun()

st.write(st.session_state.message)

if st.session_state.balance < COST_PER_SPIN:
    st.warning("ბალანსი არასაკმარისია შემდეგი სპინისთვის.")

if st.button("თამაშის თავიდან დაწყება"):
    st.session_state.balance = 100
    st.session_state.reels = ("🍍", "🍑", "🍒")
    st.session_state.message = "ბალანსი განულდა და დაბრუნდა $100-ზე."
    st.rerun()