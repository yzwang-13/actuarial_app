FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py actuarial_base_rate_table.csv ./

EXPOSE 8080

CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]