# Excel AI Assistant

An AI-powered assistant that can read, query, insert, modify, and delete 
data from Excel files using natural language.


## Setup

1. Clone the repo
2. Create a virtual environment: `uv venv`
3. Install dependencies: `uv add -r requirements.txt`
4. Create a `.env` file with a gemini API key (name it GEMINI_API_KEY=your_api_key)

## Usage

Place your Excel files in the project directory, then run:

```bash
python main.py
```

The assistant will detect your Excel files automatically and guide you.

## Example

```
User: open marketing file
Assistant: Marketing Campaigns.xlsx loaded. 1000 rows, 11 columns.

User: change the budget allocated of row 0 to 12345
Assistant: Row 0 budget updated to 12345.

User: add a new campaign: Name "Summer Sale", Channel "Email", Budget 5000
Assistant: New campaign added. File now has 1001 rows.

User: show me campaigns with budget less than 3000
Assistant: Found 84 matching campaigns. Showing first 10...
```


## Project Structure

- `main.py` — agent loop and LLM integration
- `tools.py` — Excel manipulation tools
- `tool_definitions.py` — tool schemas for the LLM

