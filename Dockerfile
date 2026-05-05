# Use official lightweight Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy dependency file and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY app.py .

# Expose port
EXPOSE 10000

# Start the server
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "10000"]
