FROM tiangolo/uvicorn-gunicorn-fastapi:python3.7
COPY ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
WORKDIR /app
COPY . /app
EXPOSE 5000
CMD ["uvicorn", "server:app", "--host", "0.0.0.0"]