FROM python:latest

WORKDIR /code

COPY python.py .

COPY requirements.txt .

RUN apt update 

RUN apt install nano

RUN python3 -m pip install -r requirements.txt

CMD python python.py