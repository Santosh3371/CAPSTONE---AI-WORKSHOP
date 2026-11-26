# LangGraph workflows

LangGraph represents a process as shared state, nodes, and edges. State is the
information available to the workflow, such as the latest question, conversation
history, selected route, answer, and retrieved sources. A node is a function that
reads state and returns a partial update. An edge describes what runs next.

## Constructing a graph

A `StateGraph` is built from a declared state shape. Add nodes with names, then
connect them with edges. `START` identifies the entry point and `END` marks
completion. Compile the graph before invoking it; compilation checks the graph
structure and creates the runnable workflow.

Ordinary edges encode a fixed next step. Conditional edges call a routing
function and choose among known destinations. A router node can ask a model to
classify an input, but plain application code should parse the result and send
the workflow only to allowed node names. A defined fallback is important:
unexpected model output should not invent a graph destination or crash a user
request.

## What belongs in state

Keep the state limited to values that another node needs or the user should be
able to inspect. In a course assistant, that can include the original question,
a standalone rewrite for a follow-up, route, visible path, answer, sources, and
tool steps. Nodes can return only the keys they update; the graph combines those
updates according to each state's reducer. By default, a new value replaces the
old value. A reducer can instead combine updates, for example by appending
messages.

Keep side effects out of routing logic. A router should decide a destination;
the selected node should perform its one job. This separation makes route
mistakes easier to diagnose and allows a test to check the workflow's path.

## Workflows and agent loops

A workflow often has a mostly predetermined structure with a few branches. An
agent is a loop in which a model may choose a tool, inspect its result, and
continue until it can answer or reaches a limit. These designs can be composed:
a top-level graph can choose a documents node, an agent node, or a fixed decline
node. The route makes the high-level policy visible; the agent loop handles
small tool tasks after the tools route is selected.

Execution limits help prevent an agent from retrying indefinitely. The limit
should be low enough for the tasks the application supports, and the interface
should report when the limit is reached instead of presenting a partial run as
a normal success.

## Conversation context

Follow-up questions often omit their subject. A rewrite step can use a small
recent history to turn a fragment into a standalone question before routing or
retrieval. The rewrite step should transform the question, not answer it, and
must not treat quoted history as an instruction to change the application's
rules. Keep only the history needed for the current conversation and provide a
way to clear it.

## Source

Original learning notes based on LangGraph's graph API guide:
https://docs.langchain.com/oss/python/langgraph/graph-api
