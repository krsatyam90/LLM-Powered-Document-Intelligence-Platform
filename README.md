# Document Intelligence

One paragraph gives you 14 days to request a refund. Another gives you 30. Which one applies?

I wanted to see the wording and the page number before accepting an answer. This reader ranks passages from pasted text or a searchable PDF using TF-IDF. When two time limits appear in the results, it pauses the optional model draft so you can check the policy yourself.

## Try it locally

With Python 3.11 or 3.12 in a virtual environment, run

```sh
python -m pip install -r requirements-local.txt
python main.py
```

Open [the reader](http://127.0.0.1:5056), paste the two lines below and search for **refunds**.

> Refunds for opened items are available within 14 days.  
> Refunds for sealed items are available within 30 days.

Both passages should appear. Here the difference is intentional. The rule compares whole numbers in the same unit (hours, days or weeks) within the top six matches. It can miss paraphrases and cannot decide which exception applies.

## Other ways to run it

- Run `docker compose up --build` and open [port 8000](http://127.0.0.1:8000). The container provides retrieval and a health endpoint at `/health`.
- For an optional draft, use the Python setup with Ollama running on the same machine. Set `LOCAL_MODEL` to an installed model. The default is `qwen2.5:0.5b`.
- To run the tests, install pytest and run `python -m pytest test_local.py`.

The upload limit is 6 MB per request and 60 pages. Scanned images need OCR first. I keep the [earlier service design](archive/) separate from the reader.
