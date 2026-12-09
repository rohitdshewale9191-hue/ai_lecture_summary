import streamlit as st
import time
from helpers import youtube_id
from gemini_client import extract_notes,get_client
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
    for i in init_state.item():
        if i not in st.session_state:
            st.session_state[i]=init_state()[i]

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
                st.rerun()      
     
            else:
                st.write("OOPS! It Doesn't Look Like Youtube Link")
           
          
show_input_screen(client, level, language)