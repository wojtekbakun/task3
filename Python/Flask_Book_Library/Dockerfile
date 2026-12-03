# Use the official Python image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the project files into the container
COPY . .
ENV FLASK_ENV=development
ENV PASSWORD=1qaz@WSX
# Install dependencies (application + tests)
RUN pip install --no-cache-dir -r requirements.txt -r requirements-test.txt

# Unit tests – the build fails if any test fails
RUN python -m pytest -q

# Tell Flask how to run the application
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0

# Expose the port the app runs on
EXPOSE 5000

# Run the application
CMD ["flask", "run"]
