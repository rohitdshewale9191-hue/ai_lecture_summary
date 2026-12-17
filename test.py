import streamlit as st
import time
from helpers import youtube_id
from gemini_client import extract_notes,get_client,make_flashcards


def flip_card():
    st.session_state.flipped = not st.session_state.flipped

def next_card():
    st.session_state.card_pos += 1
    st.session_state.flipped = False

def show_flashcards_tab(client, count, language):
    # Step 1: cards is None -> Generate button; on click make cards, store, rerun
    if st.session_state.cards is None:
        if st.button("Generate flashcards"):
            st.session_state.cards = make_flashcards(
                client, st.session_state.notes, count, language
            )
            st.rerun()
        return

    cards = st.session_state.cards

    # Step 2: loop back to the first card after the last
    card_pos = st.session_state.card_pos
    card = cards[card_pos % len(cards)]

    # Step 3: front or back depending on flipped
    if st.session_state.flipped:
        label, text = "ANSWER", card["back"]
    else:
        label, text = "QUESTION", card["front"]

    st.write(f"Card {card_pos % len(cards) + 1} of {len(cards)} · {label}")
    with st.container(border=True):
        st.write(text)

    # Step 4 + tip: two buttons in a row, each with on_click
    col1, col2 = st.columns(2)
    col1.button("Flip", on_click=flip_card)
    col2.button("Next", on_click=next_card)
show_flashcards_tab(client, count, language)