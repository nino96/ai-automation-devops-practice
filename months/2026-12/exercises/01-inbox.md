# Resumable reading inbox (120 min)
From this month's directory run:
```sh
python3 -m unittest discover -s artifacts -v
python3 artifacts/inbox.py /tmp/dec-inbox.db artifacts/fixtures.json
python3 artifacts/inbox.py /tmp/dec-inbox.db artifacts/fixtures.json
```
Use Python 3.11+ standard library only; record exact python --version and git SHA. The starter indexes synthetic text by SHA256; duplicate content is intentionally collapsed. No network, no private inputs in Git. Inspect pending rows with Python sqlite3. Spend 20 min manually labeling five fixtures, recording active minutes. Spend 60 min implementing a proposal adapter: send one pending text at a time to your existing authenticated GX10 OpenAI-compatible gateway (base URL/model via environment, key via local secret store, timeout 30s). Or use ChatGPT/Claude manually on synthetic text and import JSON proposals, no paid API required. Require exactly topic, action, quote; quote must be a nonempty literal substring of input, and topic/action nonempty strings. Reject malformed output; do not mark done on timeout. Use a transaction to persist proposal keyed by content hash. Never execute suggested actions. Keep raw input local and restrict DB permissions. Record model ID/revision, prompt hash, latency and human correction minutes. Spend remaining 40 min reviewing five results and comparing with manual baseline; add malformed and timeout cases. If local endpoint unavailable, keep manual route and record blocker. No new service needed.
