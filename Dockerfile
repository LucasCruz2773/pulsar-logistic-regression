FROM python:3.11

WORKDIR /code/app

COPY ./requirements-docker.txt /code/requirements-docker.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements-docker.txt

COPY ./app /code/app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
