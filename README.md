# Ruko — Real-Time Voice Scam Shield

> **Stop high-pressure phone and payment scams in the moment—before money is transferred or trust is exploited.**

**Ruko** is a real-time scam-call detection and trusted-contact alert web application built with **Flask**, **Gunicorn**, and the **Web Speech API**. It captures live spoken call phrases in the browser (or evaluates test scenarios on demand), sends transcripts and user context to `POST /api/assess`, and surfaces clear **`STOP`** or **`VERIFY`** guidance alongside an emergency contact confirmation workflow.

---

## Why Ruko?

High-pressure phone scams—such as urgent account-block threats, fake authority/arrest claims, and instant payment demands—rely on panic and time pressure so victims act before thinking. Ruko is designed to:

* **Interrupt Panic Early:** Shift from a calm standby state into a high-visibility crimson threat alert when high-risk phrases are detected.
* **Keep Decisions Simple:** Present clear **`STOP`** vs. **`VERIFY`** verdicts and actionable next steps instead of overwhelming technical jargon.
* **Support Family Protection:** Allow a trusted contact (name and phone number) to be configured and armed for alerts when a call looks dangerous.
* **Demo Effortlessly:** Combine live microphone speech recognition (`English`, `हिन्दी`, `தமிழ்`) with one-click test chips so reviewers can test both scam and safe phrases immediately.

---

## System Architecture & Data Flow

```text
[ Browser UI (static/index.html) ]
   ├── Web Speech API (en-IN / hi-IN / ta-IN) ──┐
   ├── Trusted Contact Setup + Alert Choice ──────┼──▶ POST /api/assess ──▶ [ Flask App (app.py) ]
   └── One-Click Demo Scam / Safe Triggers ───────┘         │                     ├── Risk Score & Level (STOP / VERIFY)
                                                          │                     └── JSON Response
                                                          ▼
                                                 Dynamic UI Verdict &
                                                 Threat Alert State