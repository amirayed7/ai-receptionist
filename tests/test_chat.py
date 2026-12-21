import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "backend"))
from app import handle_chat  # noqa: E402


def test_hours_faq():
    r = handle_chat("What are your hours?", {})
    assert "8:00 AM" in r["reply"]


def test_insurance_faq():
    r = handle_chat("Do you take insurance?", {})
    assert "PPO" in r["reply"]


def test_no_medical_advice():
    r = handle_chat("My tooth hurts a lot", {})
    assert "can't give medical advice" in r["reply"]


def test_booking_flow_completes():
    state = {}
    for msg in ["I want to book a visit", "Jane Sample", "cleaning",
                "Tomorrow 9:00 AM", "555-010-9999"]:
        r = handle_chat(msg, state)
        state = r["state"]
    assert "You're booked (demo)" in r["reply"]
    assert r["booking"]["name"] == "Jane Sample"


def test_lead_capture():
    state = {}
    for msg in ["Please have someone call back", "Sam Sample", "555-010-1111"]:
        r = handle_chat(msg, state)
        state = r["state"]
    assert "will call" in r["reply"]


def test_unknown_gets_help_menu():
    r = handle_chat("asdf qwer", {})
    assert "booking" in r["reply"]
