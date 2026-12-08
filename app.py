import streamlit as st
from gemini_client import get_client,extract_notes
from helpers import  youtube_id
# def init_state():
#     inital_dict= {"link":None,
#              "notes":None,
#              "cards":None,
#              "card_pos":0,
#              "flipped":False,
#              "quiz":None,
#              "quiz_problems":[],
#              "quiz_submitted":False,
#              "log":[]
#              }
# for i in init_state():
#         if i not in st.session_state:
#             st.session_state[i]=init_state()[i]

# ##reset everything to start new###
# def reset_state():
#     inital_dict= {"link":None,
#                  "notes":None,
#                  "cards":None,
#                  "card_pos":0,
#                  "flipped":False,
#                  "quiz":None,
#                  "quiz_problems":[],
#                  "quiz_submitted":False,
#                  "log":[]
#                  }
#     st.rerun()

##show input screen##
url=st.text_input("YOUTUBE URL", "paste here",type="url")

def show_input_screen(client, level, language):
     if client is None:
          st.write("API key missing.")
     video_id=youtube_id(url)
     if video_id is None:
          st.write("That doesn't look like a YouTube video link.")
     else:
          st.session_state["link"]=youtube_id(url)
     st.spinner("Watching the lecture...")
     extract_notes()
     st.session_state["notes"]=extract_notes()
     st.rerun()
     
