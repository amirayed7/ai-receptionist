# AI Receptionist

A chatbot demo I built for local businesses. It pretends to be the front desk
for "Brightpath Dental," a dental office I made up. It answers common
questions, books appointments in the chat, and takes a name and number if
someone messages after hours.

Live demo: https://amir-ai-receptionist.netlify.app

The demo page is in `demo-site/` and runs on Netlify. The chat logic also
exists as a small FastAPI backend in `backend/`.

Brightpath Dental is not real. Nothing you type in the demo gets saved.

## What it does

- Answers questions about hours, services, insurance, location, new
  patients, and pricing
- Booking flow: name, service, time, phone number
- Callback requests for after hours
- If someone asks for a person, it says the team will call back
- If someone says they're in pain, it doesn't give medical advice, it tells
  them to call

The answers come from one file, `backend/business.json`. For a real business
I'd swap in their info.

## Run it locally

Demo page: open `demo-site/index.html` in a browser. That's it.

Backend:

```bash
pip install -r requirements.txt
uvicorn backend.app:app --reload --port 8000
pytest tests/
```

## About me

I'm Amir Ayed, CS student at UMass Boston. I do website fixes from $300,
full websites $500-$1,500, and chatbots like this one for local businesses.

- Site: https://amirayed.com
- Book a call: https://calendly.com/amirmayed/30min

MIT license.
