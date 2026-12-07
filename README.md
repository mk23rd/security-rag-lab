# Security runbook retrieval assistant
AI-assisted portfolio lab. Retrieves synthetic runbook passages using lexical overlap, then optionally sends evidence to an OpenAI model. This is a minimal retrieval-augmented generation prototype, not a vector database implementation.

```sh
python retrieve.py patch compliance
python -m unittest -v
python -m pip install -r requirements.txt
# Set OPENAI_API_KEY and OPENAI_MODEL in your environment first
python rag.py patch compliance
```
Retrieval tests run without credentials. Live model generation, citation correctness, prompt injection resistance and vector retrieval have not been validated. Never supply confidential company runbooks to an external provider without authorization.
