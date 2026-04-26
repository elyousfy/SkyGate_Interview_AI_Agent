# DECISIONS.md

This Document will be used to describe the decisions i made throughout the project.

## 1.Architecture Overview
I chose to split the project into 3 files:
- **tools.py** : This python file contains AI_Assistant_Tools, which is the class that contains all the AI tools that have
been constructed
- **tool_definitions.py** : this file was made to contain the tool definitions of all the tools that will help
the LLM understand and use the tools properly, 
- **main.py** : the main.py file is where i call the LLM, and give it the tool map to allow it to know which tools it can use

## 2.No LangChain
- Most AI engineers nowadays use langchain on a day to day bases, and without proper understanding of the full tool handling piplines, debugging becomes harder.
- this task allows AI engineers to understand what goes on under the hood, and how langchain handles tool calls

## 3.Open Source Model
- While building the app, i started by using Groq, since it allowed for 100k free tokens per day, but after testing with llama-3.3-70b-versatile, it showed me that it wasn't the best model for the job.
- this conclusion was due to it consistently breaking during tool calls.
- this caused me to switch to gemini **gemini-3.1-flash-lite-preview**, while the llama model was released on Dec. 2024, meaning it released when models where not as accurate with tool calls, the gemini one much more modern, being released on Mar. 2026

## 4.Tool structure
- In the tools.py files, i realized that all the tools had to call the same dataframe, 
- So instead of assigning a global variable and making multiple separate methods, i chose to create class-based tools, 
- This allowed the data to persist.
- It also helped group together the tools in such a way that if we would later choose create  additional tools that manipulate an excel files, we can just add it as a method in the class. 

## 5.Dynamic file discovery
- Generally, when creating a program, there is a balance between generalizing, and specializing, know the balance helps make decisions when writing the code.
- I chose to write my tools to be able to process any excel file, not just the given ones, this is to allow us to save and
come back to the copy of excel file while preserving the original source data
- Also, if we choose to expand our database of excel files later, we wouldn't have to update our tools

## 6.Tool Design Decisions
- The principles of layered architecture in software states that to make the system modular and readable, we should separate components into different files.
- To abide by what was mentioned above,, i chose to keep the tool definitions, tools class, and main Agent loop separate
- This helped a lot in readability and maintainability of the tools.
- Since my tools where to be deterministic, and given the probability that i might later create private tools, i chose to
make my tool map a dict rather than use getattr, this is to prevent the exposure of any private or unnecessary methods or attributes
from the class.
- to make the processing of the tool outputs easy for the LLM, i chose to make the return of all the tools a str, this allowed the tools to return information that the LLM  could understand back to it.
- while testing, i accidentally returned a full dataframe back to the LLM, this quickly ate up tokens without much in return, so i chose to create and return a useful summary back to the LLM.

## 7.Error Handling
- to prevent accidental infinite tool calling, i made a max_calls variable of 10 tool calls.
- Used try/except blocks with all API  calls to catch any errors without breaking the flow of the assistant
- Used None check as an entry point to all tools to prevent the accidental use of any tools prior to reading an excel 
- Converted datatypes in modify tool to prevent type mismatch in the new_value arg. 
- Added bounds checking in modify and delete to catch invalid row indices before pandas throws an error, returning a helpful message with the valid range instead.

## 8.Token Management
- In order to preserve tokens, while keeping the context useful, we returned only summary of the data to the LLM
- Query results capped at 10 rows returned to LLM regardless of total matches, with total count provided for context


## 9.What I'd Do Differently
- First, i would use streaming rather than create for responses, but since passing tools is a bit more complex if streaming is used, i chose to keep create as a proof of concept
- getting the response, appending messages among other patterns are repeated, i would put repeated patterns in functions and create a Utils.py file that houses them for easy reusability.
- i would expand on this to allow for use on different files formats
- i would add additional functionality to the tools


## 10.Tradeoffs
- It is essential when building any system to build components in bit by bit, test properly, then move on to newer components than to build multiple components at once and test them together.
- I applied this here by choosing an agent that when used, reliably works, rather than one that has a lot more features than is needed.
- it was essential to open and work with one excel at a time, rather than opening multiple, which will create unnecessary confusion.
- being constrained to free models meant i had to do some tradeoffs in while building the tools to manage tokens efficiently