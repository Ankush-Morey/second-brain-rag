Second Brain RAG

A local-first Retrieval-Augmented Generation (RAG) application built with Python, Streamlit, and SentenceTransformers. Instead of relying on exact keyword matching, Second Brain RAG converts personal notes into dense vector embeddings to retrieve context by semantic meaning and generate grounded answers via OpenRouter.

Key Features

• Semantic Vector Retrieval: Uses all-MiniLM-L6-v2 and cosine similarity to match user questions with relevant context—even when synonyms or paraphrased terms are used.
• Hallucination Guardrails: Strictly grounds LLM responses in retrieved document chunks and transparently displays similarity scores (0.00–1.00) for every query.
• Modular LLM Routing: Connects to OpenRouter via the OpenAI Python SDK for flexible model switching and low-cost inference.
• Secure Local Setup: Keeps API keys isolated via .env and python-dotenv.

Tech Stack

• Frontend: Streamlit
• Embeddings & Retrieval: sentence-transformers (all-MiniLM-L6-v2), PyTorch cosine similarity
• LLM Integration: OpenAI Python SDK + OpenRouter API
• Environment Management: Python venv, python-dotenv

Quickstart

1. Clone the repository:bash
git clone https://github.com
cd second-brain-rag

2. Create a virtual environment and install dependencies:bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

3. Configure your API key:bash
cp .env.example .env

Open .env and add your OpenRouter API key (OPENROUTER_API_KEY=your_key_here).

4. Run the application:bash
streamlit run app.py
Use code with caution.

Engineering Roadmap

• [x] v1.0: Paragraph chunking and keyword-overlap retrieval baseline
• [x] v2.0: Semantic vector search using local SentenceTransformers embeddings and cosine similarity debugging
• [ ] v3.0: Multi-file browser uploads (.pdf, .md, .txt) with overlapping recursive text chunking
• [ ] v4.0: Persistent vector database integration (ChromaDB) and multi-turn conversational memory
• [ ] v5.0: Hybrid search (BM25 + dense vectors) with inline source citations and evaluation metrics
