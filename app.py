from flask import Flask, request, jsonify, send_from_directory
app = Flask(__name__, static_folder="static")
KW = {
 "authority": ["police","cbi","customs","bank","officer","पुलिस","सीबीआई","कस्टम","बैंक","போலீஸ்","காவல்","சிபிஐ","கஸ்டம்ஸ்","வங்கி","பேங்க்","పోలీస్","సీబీఐ","కస్టమ్స్","బ్యాంక్"],
 "threat": ["arrest","warrant","case","frozen","blocked","गिरफ्तार","वारंट","केस","ब्लॉक","கைது","வாரண்ட்","வழக்கு","అరెస్ట్","వారెంట్","కేసు"],
 "parcel": ["parcel","courier","package","drugs","पार्सल","कूरियर","ड्रग","பார்சல்","கூரியர்","போதை","పార్సెల్","కొరియర్","డ్రగ్స్"],
 "money": ["pay ","transfer","fine","deposit","money","पैसे","ट्रांसफर","जुर्माना","जमा","பணம்","அபராதம்","செலுத்த","డబ్బు","జరిమానా","చెల్లించ"],
 "secrecy": ["tell anyone","hang up","stay on the line","किसी को मत बताना","फोन मत काट","யாரிடமும் சொல்ல","போனை வைக்க","ఎవరికీ చెప్పక","ఫోన్ పెట్టక"],
 "otp_kyc": ["otp","kyc","aadhaar","aadhar","ओटीपी","केवाईसी","आधार","ஓடிபி","கேஒய்சி","ஆதார்","ఓటీపీ","కేవైసీ","ఆధార్"],
}
def assess(text, answers):
    t = (" " + (text or "").lower() + " ")
    groups = [g for g, ws in KW.items() if any(w in t for w in ws)]
    score = len(groups) + sum(1 for v in answers.values() if v is True)
    stop = score >= 2 or ("money" in groups and "authority" in groups)
    return {"level": "STOP" if stop else "VERIFY", "score": score, "reasons": groups}
@app.post("/api/assess")
def api_assess():
    d = request.get_json(silent=True)
    if not isinstance(d, dict) or not isinstance(d.get("transcript", ""), str):
        return jsonify(error="bad input"), 400
    a = d.get("answers") or {}
    return jsonify(assess(d.get("transcript", ""), a if isinstance(a, dict) else {}))
@app.get("/health")
def health(): return jsonify(status="ok")
@app.get("/")
def index(): return send_from_directory("static", "index.html")
if __name__ == "__main__": app.run(port=8000)
