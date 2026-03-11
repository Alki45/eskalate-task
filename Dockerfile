FROM python:3.11-slim

WORKDIR /app

# Copy requirements file first to leverage Docker cache
COPY requirements.txt .

# Create a virtual environment
RUN python -m venv /opt/venv
# Ensure the virtual environment is used
ENV PATH="/opt/venv/bin:$PATH"

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Set environment variable to ensure python can find the app module
ENV PYTHONPATH=/app

# Run tests by default
CMD ["pytest", "-v"]
