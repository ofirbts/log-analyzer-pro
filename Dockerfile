FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt python-multipart
EXPOSE 8001
CMD ["uvicorn", "interfaces.api:app", "--host", "0.0.0.0", "--port", "8001"]
