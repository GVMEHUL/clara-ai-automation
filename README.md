# Clara AI Automation Pipeline

This project implements an automated pipeline that processes demo call transcripts and onboarding updates to generate AI agent configurations and track account changes.

---

## Pipeline Overview

The system performs the following steps:

1. Extract structured account information from a demo call transcript
2. Generate an initial account memo (v1)
3. Generate an AI agent specification based on v1
4. Apply onboarding updates to produce an upgraded account memo (v2)
5. Generate an updated agent specification
6. Compare v1 and v2 and produce a change log

---

## Project Structure

```
clara-ai-automation

dataset
   demo
      ben_demo.txt
   onboarding
      ben_onboarding.txt

scripts
   extract_demo.py
   extract_onboarding.py
   generate_agent.py
   generate_diff.py
   main.py

outputs
   accounts
      ben_electrical
         v1
         v2

changelog
   ben_electrical
      changes.json
```

---

## How to Run the Project

Open terminal in the project folder and run:

```
python scripts/main.py
```

This will execute the full pipeline automatically.

---

## Output

The pipeline generates:

- `account_memo.json` for v1 and v2
- `agent_spec.json` for v1 and v2
- `changes.json` describing differences between versions

---

## Author

Gandamsetty Vignesh Mehul