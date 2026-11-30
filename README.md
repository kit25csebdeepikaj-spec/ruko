# Ruko - voice-first scam stopper for senior citizens
Speak -> 3 yes/no questions -> STOP or VERIFY -> call/alert family. Never says a call is safe.
Run: `docker build -t ruko . && docker run -p 8000:8000 ruko` then open http://localhost:8000 in **Chrome** (allow microphone).
Tests: `pip install flask pytest && pytest -s`. Demo buttons are on the main screen.
Privacy: the server receives text only and stores nothing. Speech recognition runs in the browser and may be processed by the browser vendor.
Limits: rule-based keywords, accuracy depends on browser speech recognition; Hindi/Tamil/Telugu lines need native-speaker review.
