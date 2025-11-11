FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies (just in case)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app code (including model + scaler)
COPY . .

# Environment variable for Cloud Run
ENV PORT=8080

# Expose port (not strictly required but good practice)
EXPOSE 8080

# Start FastAPI app with Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
