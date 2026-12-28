# AI lead scoring

A college team project at MIT Academy of Engineering, Pune. We designed an n8n workflow that scores new leads with AI, replies on WhatsApp and books meetings. This repository has a demo of the workflow and a simulation that asks one question: **if the AI score is slightly wrong, how many leads end up in the wrong place?**

## The workflow

```mermaid
flowchart LR
    A[New lead] --> B[Check fields and duplicates]
    B --> C[Gemini scores five clues]
    C --> D{Total score}
    D -->|60 or more| E[HOT: book a meeting]
    D -->|40 to 60| F[WARM: send a reply]
    D -->|below 40| G[COLD: send a thank-you]
    E --> H[Update the sheet]
    F --> H
    G --> H
```

**Tools:** n8n, Gemini, Google Sheets, Twilio WhatsApp and Google Calendar.

The score is a weighted sum: budget 0.30, urgency 0.25, fit 0.20, engagement 0.15 and intent 0.10.

## What the simulation shows

Results for 10,000 simulated leads with an AI error of 6 points (seed 13):

| True class | Sent to HOT | Sent to WARM | Sent to COLD |
| --- | --- | --- | --- |
| HOT | 83.0% | 17.0% | 0.0% |
| WARM | 12.0% | 76.3% | 11.7% |
| COLD | 0.0% | 18.4% | 81.6% |

- 79.2% of leads reach the right class.
- Cutting the error from 6 to 4 points raises this to 86.1%.
- About one HOT lead in six is treated as WARM, so it gets a message but no meeting. That is the costliest mistake.

## Try the workflow

1. In n8n, create a workflow and choose **Import from file**.
2. Select `workflow.json`.
3. Press **Execute workflow**. No account or API key is needed.

The demo starts with five leads. One repeat and one with no phone number are dropped. The other three score 74.5 (HOT), 48.5 (WARM) and 23 (COLD).

## Code

| File | What it does |
| --- | --- |
| [workflow.json](workflow.json) | The n8n workflow, ready to import |
| [lead_scoring.py](lead_scoring.py) | The workflow's scoring steps in Python |
| [lead_simulation.py](lead_simulation.py) | The simulation of scoring mistakes |
| [test_lead_scoring.py](test_lead_scoring.py) | Tests for the scoring |
| [test_lead_simulation.py](test_lead_simulation.py) | Tests for the simulation |

## Run the simulation

```bash
python lead_simulation.py
python lead_simulation.py --error 4 --leads 50000
python -m unittest
```

The simulation needs Python 3.9 or later and no other packages.

## Limits

- These are simulated leads, not real customers. The error size, the spread of clue scores and the 8 seconds per lead are assumptions.
- The workflow has not been measured with real traffic.
- In the demo workflow, the clue scores are sample values and not live Gemini output.
- The demo files were written with help from Claude and tested in n8n 1.123 in December 2026.
