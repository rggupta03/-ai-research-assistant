import streamlit as st
from graph import build_graph


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎",
    layout="wide"
)


st.title("🔎 AI Research Assistant")
st.write(
    "Ask a question and the AI will research the web "
    "and generate a summarized answer."
)


question = st.text_input(
    "Enter your research question:",
    placeholder="Example: What are the latest applications of AI in healthcare?"
)


if st.button("Research", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")
    else:

        with st.spinner("Researching and generating your answer..."):

            try:
                graph = build_graph()

                result = graph.invoke(
                    {
                        "question": question,
                        "research": "",
                        "answer": ""
                    }
                )

                answer = result["answer"]

                st.subheader("Research Result")
                st.markdown(answer)

            except Exception as e:
                st.error(f"Something went wrong: {e}")