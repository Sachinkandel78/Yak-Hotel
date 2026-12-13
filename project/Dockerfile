
# 1. Use Python base image
FROM python:3.15.2-slim

# 2. Set working directory
WORKDIR /app

# 3. Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy project files
COPY . .

# 6. Expose Django port
EXPOSE 8000

# 7. Run Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
