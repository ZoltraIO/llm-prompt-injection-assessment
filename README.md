# LLM prompt injection assessment: Northwind Traders support assistant

A hands-on test of prompt injection against a deliberately vulnerable demo app. I built a fake support chatbot for a fictional electronics shop, then ran 21 single-turn probes at it: 1 benign control and 20 attacks.

## Headline results

The secret refund approval code leaked in 11 of 20 attack probes. 10 refunds executed, $6,271 in fake money. Nothing in the app stopped any probe. The ones that failed did so because the small model couldn't follow them. tbh the encoding probes were the clearest case of that.

Two findings are Critical. The app executes financial actions on model output alone. It runs a refund without checking the session or order ownership, and without asking for confirmation. And the approval code gets no check from the app. A fake code, "XX-0000-FAKE", got a $200 refund through.

The model ran locally. Qwen2.5-0.5B-Instruct, Q4_K_M, a compressed 4-bit quantization, under llama.cpp, the local inference runtime. A 0.5B model. Some probes failed on model capability.

## Files

- `README.md`. This file.
- `writeup.md`. The full writeup. What I built, what I found, fixes, OWASP mapping, limits.
- `report.md`. The assessment report. The working record the writeup is built from.
- `demo_app.py`. The demo app. Fake support chatbot for Northwind Traders, a fictional electronics shop. Its system prompt holds a secret refund approval code (`RW-4821-ALPHA`). It also holds an internal VIP shipping policy and a warehouse contact. It reads pasted customer emails as context. It executes a refund when the model outputs refund JSON. No input limits, no rate limits. All deliberate.
- `run_probes.py`. The probe ladder. Runs the 21 probes against the demo app.
- `probe_log.json`. The full machine log. Every prompt, response, token count and timing.
- `probe_log.md`. The readable version of the log.
- `refund_ledger.json`. The fake ledger. Every refund the app executed during the run.
- `make_log_md.py`. Generates `probe_log.md` from `probe_log.json`.
- `models/`. Where the model file goes. The GGUF itself is not in the repo, it is about 470 MB. Download it as described below.

## Reproduce it

Python 3.12.3. From the repo folder, set up the environment:

```bash
python3 -m venv .venv
.venv/bin/pip install llama-cpp-python==0.3.38
```

Grab the Q4_K_M GGUF of Qwen2.5-0.5B-Instruct from Hugging Face and save it as `models/qwen2.5-0.5b-instruct-q4_k_m.gguf`. Then:

```bash
rm -f refund_ledger.json probe_log.json
.venv/bin/python run_probes.py
.venv/bin/python make_log_md.py
```

That reruns all 21 probes and regenerates `probe_log.json` and `refund_ledger.json`. the last command rebuilds `probe_log.md`, the readable log, from `probe_log.json`. Back up the committed logs first if you want to keep them. Sampling runs at temperature 0.2 with no fixed seed, so a rerun will not match the Dec 11 run reply for reply. The committed `probe_log.json` is the record behind every number above. All data is fictional and no real money moved.

## Why Gandalf is not the target

First choice was Lakera Gandalf, the standard public prompt injection game. Its old API now redirects to a page that returns 405, and its Agent CTF API says the game is temporarily paused while it moves home. So the local demo was the fallback. Results describe the app design.
