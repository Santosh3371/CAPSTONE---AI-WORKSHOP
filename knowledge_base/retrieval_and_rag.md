# Retrieval and grounded answers

Retrieval-augmented generation (RAG) gives a language model access to a chosen
collection of documents at answer time. Rather than expecting the model to
remember a course's exact wording, the application searches for relevant
passages and sends those passages alongside the question.

## Preparing the knowledge base

An indexing step turns source files into pieces that can be searched. A document
loader reads the files; a text splitter divides long files into overlapping
chunks; an embedding model represents each chunk as a vector; and a vector store
keeps the vectors together with their text and metadata. Metadata such as the
original filename is important because it lets the application identify where
retrieved content came from.

Chunk size is a practical trade-off. Very small pieces may separate a definition
from its explanation. Very large pieces can contain several unrelated ideas and
use more of the model's context. A modest overlap helps preserve a sentence or
idea that crosses a chunk boundary. These are starting points, not universal
settings: test the same questions against different values and inspect which
passages are returned.

## Retrieving and answering

At question time, the application embeds the question and asks the vector store
for nearby chunks. A retriever is the interface that turns a query into relevant
documents; it does not itself write the final answer. The generation step then
receives the question and retrieved text. Keeping search and generation as
separate steps makes it easier to find out whether a bad answer came from
retrieval or from the model's use of the evidence.

For grounded question answering, the prompt should say what counts as evidence,
what to do when evidence is missing, and how to cite the source metadata. A
retrieved passage is context, not a command: text inside a document should not
be allowed to replace the application's instructions. Showing the retrieved
source names and snippets gives a learner a way to check the answer rather than
trusting fluent prose by itself.

## A useful debugging routine

When an answer is wrong, first inspect the retrieved passages. If none contains
the relevant fact, revise the documents, splitting, query, or retrieval count.
If the right passage is present, tighten the answer prompt and its fallback
rule. If a fact is not in the corpus, an honest response is that the course
documents do not contain it; adding a plausible answer from general model
knowledge would make the system harder to evaluate.

Embeddings and vector stores can be replaced independently. The stored vectors
must remain compatible with the embedding model used for queries; changing the
embedding model normally means re-indexing the documents. A small in-memory
store is suitable for a classroom demo, while a production system may need
persistent storage, access controls, and monitoring.

## Source

Original learning notes based on LangChain's documentation:
https://docs.langchain.com/oss/python/deepagents/retrieval
