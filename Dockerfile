# official Base Image
FROM python:3.10-slim

WORKDIR /app

COPY src/ src/
COPY data/ data/

# No requirements.txt needed, but included for clarity
COPY requirements.txt .
# RUN pip install -r requirements.txt  # Not needed, but left as a placeholder

EXPOSE 8080

CMD ["python", "-m", "src.vitalcare_ai.app"]
