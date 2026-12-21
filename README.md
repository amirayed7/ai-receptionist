# AI Receptionist for Local Businesses

A working AI chat receptionist demo for a **fictional** dental practice
("Brightpath Dental — Demo"). It answers FAQs from a business knowledge base,
runs a booking flow, captures after-hours leads, and hands off to a human.
Built by [Amir Ayed](https://amirayed.com) — website fixes from $300, full
websites $500–$1,500, AI chatbots & automation for local businesses.
Book a call: https://calendly.com/amirmayed/30min

**Live demo:** https://muse.ai/s/ai-receptionist-demo-iu6xoxvxz8qxw5a/cM_4N45TPKOEwymIPN8lj3uCu8Lo1-3I8mhTc1YchQc

> Demo disclosure: Brightpath Dental is fictional. No real patient data is
> collected, no medical advice is given, and bookings/leads in the demo are
> stored in memory only and reset on restart.

## Features
- FAQ answers grounded in one config file (`backend/business.json`): hours,
  services, insurance, location, new patients, pricing guidance
- Booking flow in chat: name → service → time slot → phone, with validation
- After-hours lead capture (name + phone callback request)
- Human handoff message; pain/emergency messages get a safe, non-medical reply
- Embeddable widget: one `<script>` tag (`widget/widget.js`)
- No LLM API key required — deterministic rule-based engine, so the demo
  always runs. (An LLM layer can be added behind the same `/chat` contract.)

## Quickstart
```bash
pip install -r requirements.txt
uvicorn backend.app:app --reload --port 8000   # from repo root, PYTHONPATH=.
# then open widget/demo.html, or embed:
# <script src="widget/widget.js" data-api="http://localhost:8000"></script>
pytest tests/
```

## API
| Endpoint | What |
|---|---|
| `GET /health` | status + fictional flag |
| `GET /business` | knowledge base |
| `POST /chat` | `{message, state}` → `{reply, state, quick_replies?}` |
| `POST /book` | direct booking |
| `GET /bookings` | demo bookings + leads (in-memory) |

## Configure a new business
Edit `backend/business.json` (name, hours, services, insurance, slots) —
no code changes needed for a new dental/HVAC/salon preset.

## Structure
```
backend/   FastAPI app + business.json knowledge base
widget/    embeddable chat widget (vanilla JS)
tests/     pytest: FAQ, booking flow, lead capture, safety reply
docs/      notes
```

## Roadmap
- LLM answering layer with KB grounding + fallback
- Real calendar + SMS/email confirmations
- Multi-business presets (HVAC, salon, med spa), admin dashboard

## License
MIT
