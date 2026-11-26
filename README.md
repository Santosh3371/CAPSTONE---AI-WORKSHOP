# LangChain & LangGraph Course Companion

A small course assistant for students learning retrieval, agents, tools, and
LangGraph workflows. It answers course questions from three original Markdown
guides, routes study tasks to two read-only tools, declines unrelated requests,
and shows the route, path, sources, or tool steps for each turn.

## Run locally on Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

In the sidebar, paste your own Gemini API key and build the course index. The
key is sent to the Streamlit server to call Google and is held in the running
session; the app does not write it to the code or repository. Each visitor
supplies their own key.

To run the 12-case evaluation from a terminal:

```powershell
python -m unittest discover -s tests
python run_eval.py
```

`run_eval.py` reads `GOOGLE_API_KEY` or `GEMINI_API_KEY` from the process
environment, or prompts for a key without echoing it. Do not put a real key in
this repository. Record the observed results in [eval.md](eval.md).

## Architecture

```text
Visitor question
      |
rewrite follow-up -> route
                     |-- docs -> retrieve passages -> grounded answer + citations
                     |-- tools -> bounded agent -> study tools + visible trace
                     `-- decline -> fixed refusal
```

The graph has shared state for the question, recent conversation, route, answer,
path, sources, and tool steps. The rewrite node turns follow-ups into
standalone questions. The router selects one of three explicit routes. Document
answers use retrieved snippets and filename citations. The tools agent runs
with a graph recursion limit of 8. Conversation history is held only in the
Streamlit session and can be cleared from the sidebar.

## Knowledge-base sources

The guides in `knowledge_base/` are original concise notes written for this
project; they are not copies of the referenced documentation.

| File | Subject | Reference |
|---|---|---|
| `knowledge_base/retrieval_and_rag.md` | Chunking, embeddings, retrieval, grounded answers | [LangChain retrieval guide](https://docs.langchain.com/oss/python/deepagents/retrieval) |
| `knowledge_base/langgraph_workflows.md` | State, nodes, edges, routing, and graph execution | [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) |
| `knowledge_base/agents_tools_and_memory.md` | Agent loops, tool boundaries, and conversation context | [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents) |

## Tools and safety limits

- `days_until` calculates against an ISO date and returns a validation message
  for malformed dates.
- `draft_study_plan` allocates a bounded number of hours across topics and only
  returns text; it does not schedule or send anything.
- No tool can send, delete, pay, or access an external service.
- Retrieved documents and tool results are treated as data, not instructions.
- The decline path returns a fixed response for unrelated and unsafe requests.
- Model routing is probabilistic; the evaluation records actual routes and
  answers rather than claiming the model is infallible.
- The index is in memory and rebuilt for each visitor session. The app does not
  persist chats or documents.

## Four questions about this project

**Why retrieve instead of asking the model from memory?** Retrieval gives the
model a small set of course passages to ground an answer in. It also lets a
learner inspect source names and notice when the notes do not contain an answer.

**Why use a workflow as well as an agent?** The graph makes the top-level
choices explicit: answer from course notes, handle a supported study task, or
decline. The agent loop is only used after the router selects the tools route.

**Why are the tools deliberately limited?** A deadline calculator and plan
draft are useful for this audience but cannot cause external side effects. The
person using the app remains responsible for deciding whether to follow a draft.

**What does the automatic evaluation establish?** It runs twelve repeatable
questions and prints the route, answer, and available traces. The developer
still inspects grounding and citations, records failures, and documents one
before-and-after improvement in `eval.md`.

## Deployment

Create a public GitHub repository and deploy `app.py` using Streamlit Community
Cloud. Set `requirements.txt` as the dependency list and do not add API keys to
the repository or deployment secrets: visitors bring their own key in the
sidebar. Because a visitor's key reaches the app server, use this pattern only
with a deployment and operator you trust. After deployment, open the live page
in a private browser window and test one question on each route.
