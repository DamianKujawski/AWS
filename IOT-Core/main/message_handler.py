import json
from datetime import datetime


def on_message(topic, payload, dup, qos, retain, **kwargs):
    message = payload.decode("utf-8")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(timestamp)

    try:
        data = json.loads(message)
        if isinstance(data, dict) and "input" in data and isinstance(data["input"], str):
            try:
                data["input"] = json.loads(data["input"])
            except json.JSONDecodeError:
                pass
        print(json.dumps(data, indent=4, ensure_ascii=False))
    except json.JSONDecodeError:
        print(message)
