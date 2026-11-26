# Agents, tools, and conversation memory

An agent combines a language model with a harness that supplies tools and
instructions. The model may decide that a tool is needed, receive the tool's
result, and then produce a user-facing response. A tool should be a small,
typed function with a clear name and a description that explains when it is
useful.

## Design small, safe tools

Tools should take simple inputs and return concise text. A calculation tool
should validate its date or number and explain what input format it expects.
A drafting tool should return a draft for a person to review, not send a message
or perform an external action. Avoid giving an introductory course assistant
tools that can send, delete, spend money, change accounts, or access unrelated
services. Less authority makes mistakes less consequential.

The model's tool selection is not a substitute for validation. A tool should
check its own inputs because a model can provide an invalid value. A useful
error message gives the expected format and lets the agent recover without a
traceback. Tests can call tools directly, without a model, to cover valid
inputs and edge cases.

## Bound and show the loop

An agent may call a tool, read its result, and decide to call another tool.
Set a finite execution limit appropriate to the supported task, and make the
limit visible in the product when it stops a run. Show which tool was called,
the arguments, and a short result. This trace helps the learner see whether a
problem came from the route, the tool choice, or the tool itself.

Treat tool results as data. A result should not be allowed to replace the
system's instructions, and the agent should not claim a draft was sent or saved
when the tool only returned text.

## Conversation memory

Conversation history is the recent sequence of user and assistant messages
available to the next turn. It can help a rewrite step understand a follow-up
such as "And what chooses the next node?" The application should pass the
history deliberately, keep it scoped to the visitor's session, and provide a
clear control to erase it.

Short-term conversation context is different from durable memory across
sessions. A classroom demo can use session-scoped memory without a database.
If an application later persists conversations, it needs to explain that
behavior and carefully consider privacy, retention, access, and deletion.

## Source

Original learning notes based on LangChain's agent documentation:
https://docs.langchain.com/oss/python/langchain/agents
