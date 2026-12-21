# AI Customer Support Chatbot

A beginner-friendly learning project using a local LLM to answer questions about a fictional store. AI-assisted starter implementation; review and run before presenting as your own experience.

## Architecture
Streamlit chat → bounded conversation history + sample policy → Ollama chat API → answer.

## Run locally
Install Python 3.11 and [Ollama](https://ollama.com). Start Ollama, then:
```bash
ollama pull llama3.2:3b
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open http://localhost:8501. Try "What is the return window?" and "Where is my order?"

## Tests
`python -m pytest -q` checks prompt construction without a live model. Manual evaluation: compare answers to policy.txt, including unknown questions and attempts to override policy.

## Docker
`docker build -t support-bot .`
`docker run --rm -p 8501:8501 -e OLLAMA_URL=http://host.docker.internal:11434 support-bot`
On Linux add `--add-host=host.docker.internal:host-gateway`. Ollama must be reachable from the container.

## Learn and explain
- System prompts define behavior; conversation history preserves context.
- Temperature zero reduces randomness but does not guarantee accuracy.
- Why use a local model? No hosted API key, but local compute is required.
- What is hallucination? Unsupported output; compare with the policy.
- Next step: retrieval, human escalation and systematic evaluation.

This is a demo, not a production support service. No real customer data or order integration. Model behavior and end-to-end execution require local verification.
