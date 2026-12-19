FROM python:3.14-slim-bookworm
RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]