# AI Lead Reactivation Toolkit

Free, reusable workflows for small businesses and solo founders who want to
follow up old leads without buying an enterprise automation platform.

> **Prefer it inside your AI agent?** This toolkit is also available as a
> ready-to-run agent skill on Agensi:
> [Lead Reactivation: 3-Step Follow-Up Sequences](https://www.agensi.io/skills/lead-reactivation-3-step-follow-up-sequences)
> — install it in Claude Code, Codex, Cursor and other agents.

This is an early-stage open source project. It currently provides:

- A small Python library that turns a CSV of dormant leads into a
  personalised, multi-step follow-up sequence plan.
- Prompt templates for drafting reactivation messages with an AI assistant,
  with placeholders for the lead's name, last service, and a clear opt-out.
- Example input data and tests so you can see exactly what it produces.

## Quick start

```bash
python3 examples/build_sequence.py examples/leads.csv
```

That prints a JSON plan: one entry per lead, with three follow-up steps
(day 0, day 3, day 7), each with a subject line and a draft message you
review before sending. Nothing is sent automatically — a human always
checks the drafts first.

## Using the library

```python
from lead_reactivation import Lead, build_sequence

lead = Lead(name="Sarah", email="sarah@example.com",
            last_service="website redesign", months_dormant=8)
plan = build_sequence(lead, business_name="Soopabox")
for step in plan:
    print(step.day, step.subject)
```

## Prompt templates

See `prompts/` for copy-paste prompts for lead reactivation, content
generation, and customer follow-up. Each template states what to fill in
and reminds the model to keep messages short, specific, and easy to opt
out of.

## Roadmap

- [ ] Optional CSV export of the sequence plan
- [ ] More prompt templates (SMS, WhatsApp, review requests)
- [ ] A simple CLI with `--business` and `--tone` options

## Contributing

Issues and pull requests are welcome. Keep changes small, add a test for
new behaviour, and never commit real customer data — use the example
leads or make up your own.

## Licence

MIT
