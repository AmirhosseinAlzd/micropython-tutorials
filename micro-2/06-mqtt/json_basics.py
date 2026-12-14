import json

reading = {"temperature": 24.5, "humidity": 41, "room": "lab"}
text = json.dumps(reading)
print("dict -> JSON:", text)

back = json.loads(text)
print("JSON -> dict:", back["temperature"], back["room"])
