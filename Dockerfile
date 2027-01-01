
# Use Python as the base image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY templates/ templates/

# Expose application port
EXPOSE 5000

# Start Flask application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
