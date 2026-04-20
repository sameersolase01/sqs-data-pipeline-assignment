import boto3
import json
import time
import logging
from transformer import transform
from db import insert

# Logging setup
logging.basicConfig(level=logging.INFO)

QUEUE_URL = "http://sqs.ap-south-1.localhost.localstack.cloud:4566/000000000000/test-queue"

sqs = boto3.client(
    "sqs",
    endpoint_url="http://localhost:4566",
    region_name="ap-south-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

while True:
    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=5,
        WaitTimeSeconds=5
    )

    messages = response.get("Messages", [])

    if not messages:
        print("No messages in queue...")
        time.sleep(5)
        continue

    for msg in messages:
        body = msg["Body"]

        try:
            data = json.loads(body)
        except:
            logging.warning(f"Skipping malformed: {body}")

            # delete malformed message
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=msg["ReceiptHandle"]
            )
            continue

        transformed = transform(data)

        if transformed:
            insert(transformed)
            logging.info(f"Saved: {transformed}")

            # delete processed message
            sqs.delete_message(
                QueueUrl=QUEUE_URL,
                ReceiptHandle=msg["ReceiptHandle"]
            )
        else:
            logging.warning(f"Skipped: {data}")