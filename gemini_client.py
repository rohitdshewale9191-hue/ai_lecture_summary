from google import genai
from dotenv import load_dotenv
import os
import time
from config import notes_schema,notes_prompt
import json
def get_client():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        return None
    
    return genai.Client()

### To get Input ready FOR gemini###
# youtube_link=str(input("Enter YOUtube Link:"))
def video_part(youtube_link):
   return {"type":"video","uri":youtube_link}
    

### Calling gemini agent###
def call_gemini(client, contents, log, step, schema=None):
    st_time=time.time()
    if schema is not None:
       interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=contents,
        response_format={
    "type": "text",
    "mime_type": "application/json",
    "schema": schema
}
                      
)

    else:
        interaction = client.interactions.create(
                model="gemini-3.5-flash-lite",
                input=contents,

        )
      
    end_time=time.time()
    final_time = round(end_time - st_time, 2) 
    log.append({"step":step, 
                "seconds":final_time, 
                "input_tokens": interaction.usage.total_input_tokens, 
                "output_tokens": interaction.usage.total_output_tokens})
    if schema is not None:
        return json.loads(interaction.output_text)
    else:
        return interaction.output_text

    
##we get notes here
def extract_notes(client, youtube_link,levels, languages, log):
    formatted_prompt = notes_prompt.format(levels, languages)
    input_list=[ video_part(youtube_link),{"type": "text", "text":formatted_prompt}]
    return  call_gemini(client, input_list, log, "notes",notes_schema)



def make_flashcards(client, notes, count, language, log):
    json.dumps(notes)
    flashcard_prompt=f"""
Create exactly {count} flashcards in {language} using the following lecture notes:

{notes}

Requirements:
1. The front of each flashcard must contain a short, clear question.
2. The back must contain a concise answer of 1-2 lines.
3. Focus on important concepts, definitions, facts, and key takeaways.
4. Keep questions and answers easy to understand and useful for revision.
5. Avoid duplicate or repetitive questions.
6. Ensure every answer is accurate and based only on the provided notes.
7. Return exactly {count} flashcards."""


    flashcard_schema= {
    "type": "object",
    "properties": {
        "flashcards": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "front": {
                        "type": "string",
                        "description": "A short question displayed on the front of the flashcard."
                    },
                    "back": {
                        "type": "string",
                        "description": "A concise answer of 1-2 lines displayed on the back."
                    }
                },
                "required": ["front", "back"]
            }
        }
    },
    "required": ["flashcards"]
}






    cards=call_gemini(client, flashcard_prompt, log, "flashcards", flashcard_schema)
    return cards["flashcards"]











if __name__ == "__main__":
    log=[]
    step="notes"
    levels="intermidate"
    languages="English"
    client=get_client()
    youtube_link=str(input("Enter YOUtube Link:"))
    contents=video_part(youtube_link)
    answer = extract_notes(
     client, youtube_link, levels, languages, log
    )
    print(answer)
