@echo off

echo Setting AWS credentials...
set AWS_ACCESS_KEY_ID=test
set AWS_SECRET_ACCESS_KEY=test

echo Starting LocalStack...
docker compose up -d

echo Waiting for LocalStack...
timeout /t 10

echo Starting message generator...
start cmd /k go run generators\message_generator.go

echo Waiting for queue creation...
timeout /t 5

echo Running pipeline...
python src\main.py