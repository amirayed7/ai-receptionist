"""AI Receptionist demo backend.

Rule-based, knowledge-base-grounded chat for a fictional dental practice.
No LLM key required. No real patient data is stored; bookings/leads are
kept in memory for the demo and reset on restart.
"""
import json
import re
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BUSINESS = json.loads((Path(__file__).parent / "business.json").read_text())

app = FastAPI(title="AI Receptionist Demo")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

bookings: list[dict] = []
leads: list[dict] = []


class ChatIn(BaseModel):
    message: str
    state: dict = {}


class BookIn(BaseModel):
    name: str
    service: str
    slot: str
    phone: str


def answer_faq(text: str) -> str | None:
    t = text.lower()
    if any(w in t for w in ["hour", "open", "close", "when are you"]):
        h = BUSINESS["hours"]
        return ("Our hours (demo): Mon-Wed " + h["monday"] + ", Thu " + h["thursday"]
                + ", Fri " + h["friday"] + ". Closed weekends.")
    if any(w in t for w in ["insurance", "ppo", "coverage", "accept"]):
        return BUSINESS["insurance"]
    if any(w in t for w in ["service", "cleaning", "whitening", "crown", "filling", "invisalign", "offer"]):
        return "Services in this demo: " + ", ".join(BUSINESS["services"]) + "."
    if any(w in t for w in ["where", "location", "address", "directions"]):
        return f"We're at {BUSINESS['address']}. {BUSINESS['parking']}"
    if any(w in t for w in ["new patient", "first visit", "first time"]):
        return BUSINESS["new_patients"]
    if any(w in t for w in ["price", "cost", "how much"]):
        return ("Pricing depends on treatment and insurance, so the front desk confirms "
                "exact costs after an exam. I can book you a visit if you'd like.")
    if any(w in t for w in ["pain", "hurt", "emergency", "swollen", "bleeding"]):
        return ("I'm sorry you're dealing with that. I can't give medical advice, but I can "
                "flag this for the team and help you request the earliest visit. "
                "If it's severe, call " + BUSINESS["phone"] + " or urgent care.")
    if any(w in t for w in ["human", "person", "real person", "call me", "talk to"]):
        return ("Of course - I can pass this to a human. Leave your name and phone number "
                "and the team will call you back during business hours.")
    return None


BOOKING_STEPS = ["name", "service", "slot", "phone"]
PROMPTS = {
    "name": "Happy to help you book. What's your full name?",
    "service": "What do you need? (cleaning, exam, whitening, filling, crown, Invisalign consult, emergency)",
    "slot": "Pick a time: " + " | ".join(BUSINESS["slots"]),
    "phone": "Best phone number for a confirmation text?",
}


def handle_chat(message: str, state: dict) -> dict:
    text = message.strip()
    flow = state.get("flow")

    if flow == "booking":
        step = state.get("step", "name")
        data = dict(state.get("data", {}))
        if step == "slot" and text not in BUSINESS["slots"]:
            match = [s for s in BUSINESS["slots"] if text.lower() in s.lower()]
            if not match:
                return {"reply": "Please pick one of: " + " | ".join(BUSINESS["slots"]),
                        "state": state, "quick_replies": BUSINESS["slots"]}
            text = match[0]
        if step == "phone" and len(re.sub(r"\D", "", text)) < 7:
            return {"reply": "That phone number looks short - mind re-entering it?",
                    "state": state}
        data[step] = text
        idx = BOOKING_STEPS.index(step)
        if idx + 1 < len(BOOKING_STEPS):
            nxt = BOOKING_STEPS[idx + 1]
            return {"reply": PROMPTS[nxt],
                    "state": {"flow": "booking", "step": nxt, "data": data},
                    "quick_replies": BUSINESS["slots"] if nxt == "slot" else []}
        bookings.append(data)
        return {"reply": (f"You're booked (demo), {data['name']}: {data['service']} at "
                          f"{data['slot']}. A confirmation would be texted to {data['phone']}. "
                          "Anything else?"),
                "state": {}, "booking": data}

    if flow == "lead":
        step = state.get("step", "name")
        data = dict(state.get("data", {}))
        data[step] = text
        if step == "name":
            return {"reply": "And the best phone number to reach you?",
                    "state": {"flow": "lead", "step": "phone", "data": data}}
        leads.append(data)
        return {"reply": f"Thanks {data['name']} - the team will call {data['phone']} "
                          "during business hours. (Demo: nothing was actually sent.)",
                "state": {}, "lead": data}

    t = text.lower()
    if any(w in t for w in ["book", "appointment", "schedule", "visit"]):
        return {"reply": PROMPTS["name"],
                "state": {"flow": "booking", "step": "name", "data": {}}}
    if any(w in t for w in ["callback", "call back", "after hours", "leave a message"]):
        return {"reply": "I can take a message for the team. What's your name?",
                "state": {"flow": "lead", "step": "name", "data": {}}}

    faq = answer_faq(text)
    if faq:
        return {"reply": faq, "state": {}}
    return {"reply": ("I can help with hours, services, insurance, directions, or booking "
                      "a visit. What would you like to know?"),
            "state": {},
            "quick_replies": ["Book a visit", "Hours", "Insurance", "Services"]}


@app.get("/health")
def health():
    return {"ok": True, "business": BUSINESS["name"], "fictional": True}


@app.get("/business")
def business():
    return BUSINESS


@app.post("/chat")
def chat(body: ChatIn):
    return handle_chat(body.message, body.state)


@app.post("/book")
def book(body: BookIn):
    entry = body.model_dump()
    bookings.append(entry)
    return {"ok": True, "booking": entry}


@app.get("/bookings")
def list_bookings():
    return {"bookings": bookings, "leads": leads}
