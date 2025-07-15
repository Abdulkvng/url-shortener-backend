# Use official Python image
FROM python:3.11

# Set working directory
WORKDIR /app

# Copy your project files into the container
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose the Flask port
EXPOSE 5001

# Run your app
CMD ["python", "app.py"]



