FROM python:3.12-alpine

COPY requirements.txt /
RUN pip install -r requirements.txt

COPY main.py /
COPY characters /characters

ENV CHARACTER=hudson

CMD [ "python", "-u", "./main.py" ]
