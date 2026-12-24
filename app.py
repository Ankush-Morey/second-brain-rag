import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
#from sentence_transformers import SentenceTransformer, util

# Load variables from .env into the environment
load_dotenv()

# 1. Initialize the client pointing to OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# 2. Load and chunk your notes by paragraph
def load_chunks(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    # Split by double newlines and remove empty chunks
    return [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

# 3. Simple keyword-matching retriever
def retrieve_relevant_chunks(query, chunks, top_k=2):
    query_words = set(query.lower().split())
    scored_chunks = []
    
    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        # Count how many words overlap between the question and the paragraph
        overlap = len(query_words.intersection(chunk_words))
        scored_chunks.append((overlap, chunk))
    
    # Sort by highest overlap and return the top results
    scored_chunks.sort(reverse=True, key=lambda x: x[0])
    return [chunk for score, chunk in scored_chunks[:top_k] if score > 0]

# --- Streamlit UI ---
st.title("Chat with Your Notes")

chunks = load_chunks("notes.txt")
user_question = st.text_input("Ask a question about your notes:")

if user_question:
    # Step A: Retrieve relevant context
    relevant_chunks = retrieve_relevant_chunks(user_question, chunks)
    context = "\n\n---\n\n".join(relevant_chunks)
    
    # Step B: Show what the retriever found (great for debugging!)
    with st.expander("View Retrieved Context"):
        st.write(context if context else "No matching notes found.")

    # Step C: Inject context into the prompt and call the LLM
    system_prompt = (
        "You are a helpful assistant. Answer the user's question using ONLY "
        "the provided notes below. If the answer isn't in the notes, say so.\n\n"
        f"NOTES:\n{context}"
    )

    response = client.chat.completions.create(
        model="openrouter/free",  # Swap with any free OpenRouter model ID
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_question},
        ],
    )

    st.write("### Answer")
    st.write(response.choices[0].message.content)