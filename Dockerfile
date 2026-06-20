FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install flask
ENV CTF_VALID_USERNAME="server_mgr"
ENV CTF_VALID_PASSWORD="Cloud#admin"
ENV CTF_SERVER_FLAG="_2026_secure}"
ENV FLASK_APP_SECRET="your_secret_key"
EXPOSE 5000
CMD ["python", "app.py"]
