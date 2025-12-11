FROM mcr.microsoft.com/playwright/python:v1.57.0-noble

# set working directory in container
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

RUN mkdir -p test-results/allure-results screenshots reports

ENV HEADLESS=True
ENV PYTHONUNBUFFERED=1

CMD ["pytest"]


