# ---------------------------------------------
# Dockerfile for the Python (Flask) backend
# ---------------------------------------------

# 1. Start from a small official Python image
FROM python:3.12-slim

# 2. Set the working folder inside the container
WORKDIR /app

# 3. Copy the requirements first and install them.
#    (Doing this before copying the code means Docker can reuse this
#     layer from cache when you only change app.py - faster rebuilds.)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the application code
COPY app.py .

# 5. Document that the app listens on port 5000
EXPOSE 5000

# 6. Command that runs when the container starts
CMD ["python", "app.py"]

