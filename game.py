import streamlit as st
import random

ROWS = 10
COLS = 10

if "player" not in st.session_state:
    st.session_state.player = [0, 0]

if "score" not in st.session_state:
    st.session_state.score = 0

if "diamonds" not in st.session_state:
    diamonds = set()
    while len(diamonds) < 10:
        diamonds.add((random.randint(0, 9), random.randint(0, 9)))
    diamonds.discard((0, 0))
    st.session_state.diamonds = diamonds

player = st.session_state.player
diamonds = st.session_state.diamonds

st.title("💎 Diamond Hunter")

col1, col2, col3 = st.columns([1,1,1])

with col2:
    if st.button("⬆️"):
        if player[1] > 0:
            player[1] -= 1

c1,c2,c3 = st.columns(3)

with c1:
    if st.button("⬅️"):
        if player[0] > 0:
            player[0] -= 1

with c3:
    if st.button("➡️"):
        if player[0] < COLS-1:
            player[0] += 1

with col2:
    if st.button("⬇️"):
        if player[1] < ROWS-1:
            player[1] += 1

if tuple(player) in diamonds:
    diamonds.remove(tuple(player))
    st.session_state.score += 10

for y in range(ROWS):
    row = ""
    for x in range(COLS):
        if [x, y] == player:
            row += "😀 "
        elif (x, y) in diamonds:
            row += "💎 "
        else:
            row += "⬜ "
    st.text(row)

st.write("Score:", st.session_state.score)
st.write("Diamonds Left:", len(diamonds))

if len(diamonds) == 0:
    st.success("🎉 YOU WIN!")
