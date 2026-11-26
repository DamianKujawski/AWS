
# AWS IoT MQTT Client

Connects to AWS IoT Core over MQTT using
AWS-signed WebSockets, subscribes to one configured topic,
and prints incoming message payloads to the terminal.

## Installation

Install the AWS IoT Python SDK:

```bash
pip install awsiotsdk
```

## Configuration

Edit `main/config.py` to configure:

- `ENDPOINT`: AWS IoT Core endpoint host
- `CLIENT_ID`: MQTT client identifier
- `TOPIC`: MQTT subscription topic
- `REGION`: AWS region for WebSocket signing

Set AWS credentials in environment variables before starting the app:

- `AWS_ACCESS_KEY_ID` (required)
- `AWS_SECRET_ACCESS_KEY` (required)
- `AWS_SESSION_TOKEN` (optional, for temporary credentials)
