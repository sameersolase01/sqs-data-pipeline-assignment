# Documentation

## Build Requirements
- Python 3.x
- Docker
- Docker Compose
- Go (for message generator)

## Environment Setup
1. Start LocalStack:
   docker compose up

2. Run message generator:
   go run message-generator.go

## How to Run the Tool
python main.py

## How the Tool Works
- Reads messages from SQS queue
- Handles malformed messages safely
- Transforms different input schemas into a unified structure
- Stores processed data into SQLite database
- Deletes messages after processing

## Parameters / Options
Currently no CLI parameters are required.

## Challenges Faced
- Handling multiple message formats
- Parsing malformed data
- Setting up LocalStack without license issues
- Managing SQS message deletion to avoid reprocessing

## Language Choice
Python was chosen for:
- fast development
- strong AWS SDK support (boto3)
- simplicity for data processing