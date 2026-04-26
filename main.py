# Imports
from tools import AI_Assistant_tools
from tool_definitions import tool_definition
from openai import OpenAI
from dotenv import load_dotenv
import json
import os


########################################################################################
#                                Client Initialization                                 #
########################################################################################

# Load variables from .env file
load_dotenv()


# Load the API key from .env file
# for security, we dont place the API key in the code

client = OpenAI(
        api_key=os.environ.get("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
                )

    
    

########################################################################################
#                             Dispatcher  / tools mapping                              #
########################################################################################

excel_tools = AI_Assistant_tools()

tool_map = {
    "read"   :  excel_tools.read,
    "query"  :  excel_tools.query,
    "insert" :  excel_tools.insert,
    "modify" :  excel_tools.modify,
    "delete" :  excel_tools.delete,
    "save_as":  excel_tools.save_as,
}   


############################## System Prompt ##################################
messages = [ 
    {
        "role" : "system",
        "content" : f""" you are a helpful professional data analyst, 
                        you have extensive knowledge about excel sheets and pandas dataframes,
                        follow the users directions in every step, never take an action until the user confirms it
                        when calling tools, call them one by one, never simultaneously.
                        never switch datasets without explicitly telling the user
                        
                        Available Excel files in the current directory: {excel_tools.available_files}
                        Inform the user that all the changes are auto saved, and tell him the save location
                         
                         You MUST call the read tool first before calling any other tool. 
                         If the user asks to do anything without loading a file first, ask them which file to load before proceeding.
                    """
    }
]

#############################################################################################################
#                                               Agent Loop                                                  #
#############################################################################################################

while True:
    user_input = input("User: ")
    messages.append({
        "role": "user",
        "content": user_input
    })
   
        
        
    try:
        response = client.chat.completions.create(
                model="gemini-3.1-flash-lite-preview",
                messages=messages,
                tools=tool_definition,
                temperature=0
                )
    except Exception as e:
        print(f"Assistant: {e}.")
        messages.pop()
        continue
    
    # now handle the response
    finish_reason = response.choices[0].finish_reason
    # check finish_reason
    if finish_reason == "stop":
        
        answer = response.choices[0].message.content
        print(f"Assistant: {answer}")
        messages.append(
           { "role" : "assistant",
            "content" : f"{answer}"
            }
        )
    # if tool_calls → execute → send back
    elif finish_reason == "tool_calls":
        max_calls = 10 # this is to prevent infinite tool calling
        calls = 0
        while finish_reason == "tool_calls" and calls < max_calls:
        
            assistant_msg = response.choices[0].message
            messages.append(assistant_msg)
        
            for tool_call in assistant_msg.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments or "{}")
                result = tool_map[tool_name](**tool_args)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_name,
                    "content": str(result),
                })
            
            
            
            
             
           
        
            # send the updated conversation to LLM and receive new response
            try:
                response = client.chat.completions.create(
                model="gemini-3.1-flash-lite-preview",
                messages=messages,
                tools=tool_definition,
                temperature=0
                )
            except Exception as e:
                print(f"Assistant: {e}")
                messages.pop()
                break # to exit the the tool loop
            
            finish_reason=response.choices[0].finish_reason
            calls+=1
            
            
        answer = response.choices[0].message.content
        
        if answer: # if we break from the inner loop due to response breaking, answer will be None, this is a guard for that
            print(f"Assistant: {answer}")
            messages.append({
                "role": "assistant",
                "content":f"{answer}"
            })
        
       
        
           
        
   