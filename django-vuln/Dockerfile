FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

# Execute script before starting
RUN chmod +x /app/start.sh
ENTRYPOINT ["/app/start.sh"]

CMD ["python","manage.py","runserver","0.0.0.0:8000"]
