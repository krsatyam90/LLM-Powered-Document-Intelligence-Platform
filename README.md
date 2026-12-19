# Document Intelligence

**Retrieval systems** · [Portfolio](https://github.com/krsatyam90/product-portfolio)

When should a document assistant decline to answer?

```mermaid
flowchart LR
  A["Question"] --> B["Retrieved passages"] --> C["Grounded answer"]
  style A fill:#fff2cb,stroke:#87532c,color:#241d18
  style B fill:#ffcfba,stroke:#a23f20,color:#241d18
  style C fill:#28221e,stroke:#28221e,color:#ffffff
```

## Run without an API key

Use Python 3.11 or 3.12 in a fresh virtual environment.

```sh
python -m pip install -r requirements-local.txt
python local_app.py
```

Open http://127.0.0.1:5056 and try the refund question. Paste another policy or upload a text PDF. Review the matched pages and ask a question outside the policy. Run `python -m pip install pytest` and `python -m pytest test_local.py` to check retrieval and error handling.

The default retrieves sentences with TF-IDF and cosine similarity. A high score shows shared terms. Contradictions and stale revisions still require human review. Scans need OCR first. Use trusted, non-sensitive files and keep the server local.

## Optional local generation

With Ollama running on this computer and `qwen2.5:0.5b` downloaded, select the draft option. The question and matching passages go to the model on localhost. A model error leaves the source passages available. No hosted credentials are required.

## Earlier implementation

These files describe a separate research implementation. The local app above runs independently.



```bash
git clone https://github.com/krsatyam90/LLM-Powered-Document-Intelligence-Platform.git documents
cd documents
```

The design combines FastAPI, FAISS and a quantised LLaMA-3 model. Follow a question through [query handling](query.py), [retrieval](vector_store.py) and [answer generation](rag_pipeline.py). The [feedback handler](feedback.py) and [training loop](rlhf_loop.py) describe how reviews can inform later versions.

## Reproduction status

The [legacy application](legacy_main.py) imports modules under `src.api.routes` and `src.core`. The uploaded files use a flat layout. Restoring those packages and resolving the health route are prerequisites for running the service. [Dependencies](requirements.txt) and [configuration](env.example) are available for inspection.

## When to decline an answer

Give the system two policy revisions. One allows 30 days for a refund and its replacement allows 14. Ask about a purchase made after the change. Then remove the effective date and repeat the question.

| Evidence | Expected behaviour |
| --- | --- |
| Both revisions have dates | Cite the applicable revision and show the 14-day window |
| The change date is unknown | Ask for the effective date before choosing a rule |
| Only unrelated text is returned | Explain that the evidence is insufficient |

Measure the share of supported answers, incorrect refusals and unsupported answers separately. Replay the same questions at FP16, INT8 and INT4 on the same hardware. Record peak memory, latency and cost per supported answer. Earlier benchmark figures need a reproducible evaluation set and hardware logs before I would rely on them.

[Try the Claim Check simulation](https://github.com/krsatyam90/product-portfolio/tree/main/projects/claim-check)

## License

MIT
