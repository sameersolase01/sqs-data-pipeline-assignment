# SQS Data Pipeline

## Overview

This project implements an end-to-end ETL pipeline that:

- Consumes messages from AWS SQS (via LocalStack)
- Handles multiple message formats
- Transforms data into a unified structure
- Stores results in a SQLite database

---

## Requirements

- Python 3.8+
- Docker & Docker Compose
- Go (for message generator)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup

Set dummy AWS credentials (required for LocalStack):

### Windows (CMD)

```bash
set AWS_ACCESS_KEY_ID=test
set AWS_SECRET_ACCESS_KEY=test
set AWS_DEFAULT_REGION=ap-south-1
```

---

## How to Run

### Step 1: Start LocalStack

```bash
docker compose up -d
```

### Step 2: Run message generator

```bash
go run message-generators/message-generator.go
```

### Step 3: Run pipeline

```bash
python src/main.py
```

---

## How It Works

### Extract
Reads messages from SQS using boto3 in batches.

### Transform
Handles multiple input formats:

- **Route format**
  - Extracts departure, destination, start and end times from route steps

- **Locations format**
  - Converts timestamps and extracts first and last locations

- **Malformed messages**
  - Safely skipped without breaking pipeline

---

### Load
Stores transformed data into SQLite database (`data.db`).

Table schema:

```sql
CREATE TABLE trips (
    id INTEGER,
    mail TEXT,
    name TEXT,
    departure TEXT,
    destination TEXT,
    start_date TEXT,
    end_date TEXT
);
```

---

### Delete
Messages are deleted from SQS only after successful processing to avoid duplication.

---

## Architecture

```
SQS (LocalStack) → Python Consumer → Transformation Layer → SQLite DB
```

---

## Language Choice

Python was chosen because:

- Simple and fast for development
- Strong AWS SDK support (boto3)
- Good for data processing tasks

---

## Challenges

- Handling multiple message schemas
- Parsing malformed messages safely
- Fixing LocalStack setup issues
- Ensuring message deletion to avoid reprocessing

---

## Known Limitations

- No deduplication logic (duplicate IDs may exist)
- No Dead Letter Queue (DLQ)
- Basic logging (can be improved)
- SQLite used instead of production-grade DB

---

## Notes

- The pipeline is designed to be extensible for handling additional message formats
- Tested on Windows with Docker and LocalStack