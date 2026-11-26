import os

ENDPOINT = "abc-ats.iot.eu-central-1.amazonaws.com"
CLIENT_ID = "abc_client"
TOPIC = "abc_topic"

ACCESS_KEY = os.environ["AWS_ACCESS_KEY_ID"]
SECRET_KEY = os.environ["AWS_SECRET_ACCESS_KEY"]
SESSION_TOKEN = os.getenv("AWS_SESSION_TOKEN")

REGION = "eu-central-1"
