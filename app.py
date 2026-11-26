import streamlit as st

from graph_core import build_graph, create_llm, run_turn
from rag_core import build_vector_store


st.set_page_config(page_title="LangChain Course Companion", page_icon="📚")
st.title("LangChain & LangGraph Course Companion")
st.caption("Ask about the course notes, calculate a study deadline, or draft a study plan.")

if "graph" not in st.session_state:
    st.session_state.graph = None
    st.session_state.history = []
    st.session_state.chat = []

with st.sidebar:
    st.subheader("Start your private session")
    st.caption(
        "Use your own Gemini API key. It is sent to this app's server for Google "
        "requests and is not written to the repository."
    )
    api_key = st.text_input("Gemini API key", type="password", key="api_key_input")
    if st.button("Build course index", type="primary"):
        if not api_key.strip():
            st.error("Enter your Gemini API key to index the course documents.")
        else:
            try:
                with st.spinner("Indexing the course notes..."):
                    llm = create_llm(api_key)
                    vectorstore = build_vector_store(api_key)
                    graph = build_graph(llm, vectorstore)
            except Exception as exc:
                st.error(f"Could not start the course companion ({type(exc).__name__}): {exc}")
            else:
                st.session_state.graph = graph
                st.session_state.history = []
                st.session_state.chat = []
                st.success("Ready. Your documents are indexed for this session.")
    if st.button("Clear conversation"):
        st.session_state.history = []
        st.session_state.chat = []
        st.rerun()

st.markdown(
    "**Try:** What is the difference between state and nodes? · "
    "How many days until 2026-12-15? · Draft a 4-hour plan for RAG, tools, and graphs."
)

for item in st.session_state.chat:
    with st.chat_message(item["role"]):
        st.markdown(item["text"])
        info = item.get("info")
        if info:
            st.caption(f"Route: {info['route']} | Path: {' -> '.join(info['path'])}")
            if info["sources"]:
                with st.expander("Sources"):
                    for source in info["sources"]:
                        st.markdown(f"**{source['source']}**")
                        st.caption(source["text"][:350])
            if info["steps"]:
                with st.expander(f"Agent steps ({len(info['steps'])})"):
                    for number, step in enumerate(info["steps"], 1):
                        st.markdown(f"**{number}. {step['tool']}** with `{step['args']}`")
                        st.caption(f"Result: {step['result']}")
            if info["stopped"]:
                st.warning("The step limit stopped this run.")

question = st.chat_input("Ask a course question or give a study task")
if question:
    if st.session_state.graph is None:
        st.warning("Enter your key and build the course index in the sidebar first.")
    else:
        st.session_state.chat.append({"role": "user", "text": question})
        try:
            answer, info, st.session_state.history = run_turn(
                st.session_state.graph,
                st.session_state.history,
                question,
            )
        except Exception as exc:
            st.session_state.chat.append(
                {
                    "role": "assistant",
                    "text": f"Request failed ({type(exc).__name__}): {exc}",
                    "info": None,
                }
            )
        else:
            st.session_state.chat.append(
                {"role": "assistant", "text": answer, "info": info}
            )
        st.rerun()
