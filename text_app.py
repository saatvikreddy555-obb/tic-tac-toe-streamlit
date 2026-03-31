import streamlit as st

st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮")

st.title("🎮 Tic Tac Toe (2 Players)")

# Initialize state
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
    st.session_state.current = "❌"
    st.session_state.winner = None

# Check winner
def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for a,b,c in wins:
        if board[a] != "" and board[a] == board[b] == board[c]:
            return board[a]
    if "" not in board:
        return "Draw"
    return None

# Make move (single tap works)
def make_move(i):
    if st.session_state.board[i] == "" and st.session_state.winner is None:
        st.session_state.board[i] = st.session_state.current
        st.session_state.winner = check_winner(st.session_state.board)

        if not st.session_state.winner:
            st.session_state.current = "⭕" if st.session_state.current == "❌" else "❌"

# 🎨 Style (big buttons)
st.markdown("""
<style>
div.stButton > button {
    height: 80px;
    width: 80px;
    font-size: 30px;
    font-weight: bold;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Board UI
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        i = row * 3 + col
        with cols[col]:
            label = st.session_state.board[i] if st.session_state.board[i] else " "
            st.button(label, key=i, on_click=make_move, args=(i,))

# Status
if st.session_state.winner:
    if st.session_state.winner == "Draw":
        st.info("😐 It's a Draw!")
    else:
        st.success(f"🎉 {st.session_state.winner} Wins!")
else:
    st.write(f"👉 Turn: {st.session_state.current}")

# Restart button
if st.button("🔄 Restart"):
    st.session_state.board = [""] * 9
    st.session_state.current = "❌"
    st.session_state.winner = None
    st.rerun()

# 👨‍💻 Credit
st.markdown("---")
st.caption("👨‍💻 Created by Saatvik Reddy Suravaram")