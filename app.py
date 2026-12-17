import streamlit as st
import time
from helpers import youtube_id
from gemini_client import extract_notes,get_client,make_flashcards

def init_state():
    inital_dict= {"link":None,
             "notes":None,
             "cards":None,
             "card_pos":0,
             "flipped":False,
             "quiz":None,
             "quiz_problems":[],
             "quiz_submitted":False,
             "log":[]
             }
    for i,r in inital_dict.items():
        if i not in st.session_state:
            st.session_state[i]=r

##reset everything to start new###
def reset_state():
    inital_dict= {"link":None,
                 "notes":None,
                 "cards":None,
                 "card_pos":0,
                 "flipped":False,
                 "quiz":None,
                 "quiz_problems":[],
                 "quiz_submitted":False,
                 "log":[]
                 }
    st.rerun()

##show input screen##
# url=st.text_input("YOUTUBE URL", "paste here",type="url")

level="medium"
language="english"
log=[]
client=get_client()
def show_input_screen(client, level, language):
    if client is None:
        st.write("API Key Is Missing")
    else:
        url=st.text_input("YOUTUBE URL",type="url")
        if st.button("BUILD STUDY KIT"):
            id=youtube_id(url)
            if id is not None:
                st.session_state.link=url
                with st.spinner("Watching the lecture...",show_time=True):
                    time.sleep(3)
                    st.session_state.notes=extract_notes(get_client(),url,level,language,log)
                
                
     
            else:
                st.write("OOPS! It Doesn't Look Like Youtube Link")
           
def flip_card():
    st.session_state.flipped= not st.session_state.flipped
def next_card():
    st.session_state.card_pos += 1
    st.session_state.flipped = False

#cards=make_flashcards(client, notes, count, language, log) 
def show_flashcards_tab(client, count, language):
    if st.session_state.cards is None:
        if st.button("Generate Flashcard"):
            cards=make_flashcards(client, st.session_state.notes, count, language, log)
            st.session_state.cards=cards
            st.rerun()
        return
    cards=st.session_state.cards            
    card_pos=st.session_state.card_pos
    pick_card=card_pos % len(cards)
    card = cards[pick_card]
    if st.session_state.flipped:
        label="ANSWER"
        text=card["back"]
    else:
        label="QUESTION"
        text=card["front"]
                 
    st.write(f" Card {pick_card+1} of {len(cards)}· {label}")
            
    with st.container(border=True):
            st.write(text)        
    col1, col2 = st.columns(2)
    col1.button("Flip",on_click=flip_card) 
    col2.button("Next", on_click=next_card)
                    


            
init_state()  
show_input_screen(client, level, language)
count=3
show_flashcards_tab(client, count, language)         

        





