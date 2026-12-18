"""A2 (Layer 6): a small agent that answers questions about the waiting list.

You ask a plain-English question; the model decides which SQL to run using
two tools you give it; it answers and shows the SQL it used.

    python agents/data_question_agent.py "Which specialty has the most people waiting 18+ months?"

How an agent works (the loop you'll write in ask()):

    1. Send the question + the tool descriptions to the model.
    2. If the model replies with a tool call (stop_reason == "tool_use"):
         run that tool yourself, send the result back, go to 2.
    3. Otherwise the reply is the final answer: return it.

Setup (A2, not before T1 is done):
- pip install anthropic
- Get an API key from the Anthropic Console and set a monthly spend limit there.
- Put the key in an environment variable, never in this file or the repo:
      PowerShell:  $env:ANTHROPIC_API_KEY = "..."
- Use the cheapest current model for practice (check the docs for its name).

Docs: Anthropic "tool use" guide on docs.claude.com.

Step: A2. Colin writes this.
"""
import sys

# Guardrail: the agent can only read. Open SQLite in read-only mode, e.g.
#   sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
# and refuse anything that isn't a single SELECT.

TOOLS = [
    {
        "name": "list_tables",
        "description": "List the tables in the waiting-list database and their columns.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "run_readonly_sql",
        "description": "Run one read-only SELECT query on the waiting-list database "
                       "and return the rows. Anything other than SELECT is refused.",
        "input_schema": {
            "type": "object",
            "properties": {"sql": {"type": "string", "description": "One SELECT statement"}},
            "required": ["sql"],
        },
    },
]


def list_tables():
    """A2: return table names and columns (hint: sqlite_master, PRAGMA table_info)."""
    raise NotImplementedError("A2")


def run_readonly_sql(sql):
    """A2: check it's a single SELECT, run it read-only, return the rows (keep it short)."""
    raise NotImplementedError("A2")


def ask(question):
    """A2: the agent loop described at the top. Return (answer_text, sql_used)."""
    raise NotImplementedError("A2")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('usage: python agents/data_question_agent.py "your question"')
    answer, sql_used = ask(sys.argv[1])
    print(answer)
    print("\nSQL used:\n" + "\n".join(sql_used))
