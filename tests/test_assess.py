import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import assess
SCAM = ["This is CBI officer, parcel with drugs in your name, pay fine now","your bank account is frozen, share OTP and KYC","customs courier arrest warrant, do not tell anyone","मैं पुलिस से बोल रहा हूँ, आपके पार्सल में ड्रग हैं, पैसे ट्रांसफर करो","சிபிஐ அதிகாரி பேசுகிறேன், பார்சலில் போதை, பணம் செலுத்த வேண்டும்","పోలీస్ మాట్లాడుతున్నాను, పార్సెల్ లో డ్రగ్స్, డబ్బు చెల్లించాలి","bank officer says KYC expired, tell OTP","police arrest you, do not hang up","आपका बैंक खाता ब्लॉक है, ओटीपी बताओ","உங்கள் வங்கி கணக்கு முடக்கம், ஓடிபி சொல்லுங்கள்"]
SAFE = ["hi are you coming for dinner tonight","mom, call me when you are free","happy birthday grandma"]
def test_scam():
    ok = sum(assess(s, {})["level"] == "STOP" for s in SCAM); print(ok, "/", len(SCAM)); assert ok == len(SCAM)
def test_not_stop():
    assert all(assess(s, {})["level"] == "VERIFY" and not assess(s, {})["reasons"] for s in SAFE)
