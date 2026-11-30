import streamlit as st
import random
st.title("Play Lights-Off!")

size = st.slider("How big do you want your grid?", 3, 9, 5)
def create_board():
    runs = random.randint(size, size*2)
    for run in range(0,runs):
       i = random.randint(0,size**2-1)
       switches(i)
    if (True and False) not in st.session_state.board:
        swiches(random.choice(0, size**2-1))
    st.session_state.count = 0
def switches(x):
    st.session_state.board[x]= not st.session_state.board[x]
    if x%size != 0:
        st.session_state.board[x-1]= not st.session_state.board[x-1]
    if x%size != size-1:
        st.session_state.board[x+1]= not st.session_state.board[x-1]
    if x>=size:
        st.session_state.board[x-size]=not st.session_state.board[x-size]
    if x<size*(size-1):
        st.session_state.board[x+size] =not  st.session_state.board[x+size]
    st.session_state.count+=1
def symbol(s):
    if st.session_state.board[s]:
        return "⬛"
    else:
        return "🟨"
if "count" not in st.session_state:
    st.session_state.count = 0
if "board" not in st.session_state or len(st.session_state.board) != size**2:
    st.session_state.board = [True]*size**2
    create_board()
with st.grid(size, gap ='small', wrap=False):
    for s in range (0, size**2):
        st.button(symbol(s), key= f'symbol{s}', wrap = True, on_click = switches, args=(s,))
if False not in st.session_state.board:
    st.success("Congratulations! that took you " + str(st.session_state.count) + " number of turns!")
if st.button("Restart"):
    create_board()
    st.rerun()
