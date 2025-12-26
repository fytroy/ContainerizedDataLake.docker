# 1. Use modern Linux
FROM python:3.9-slim-bookworm

# 2. Install system tools
RUN apt-get update && apt-get install -y \
    curl \
    gnupg2 \
    unixodbc-dev \
    g++ \
    apt-transport-https \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 3. Add the Microsoft Key
RUN curl -fsSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg

# 4. Add the Microsoft Repository (The "Bulletproof" Manual Way)
# Instead of downloading and editing a file, we write the exact correct line ourselves.
RUN echo "deb [arch=amd64,arm64,armhf signed-by=/usr/share/keyrings/microsoft-prod.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" > /etc/apt/sources.list.d/mssql-release.list

# 5. Install the ODBC Driver
RUN apt-get update && ACCEPT_EULA=Y apt-get install -y msodbcsql17

# 6. Setup App
WORKDIR /app

COPY requirements.txt .
COPY etlarchive.py .

RUN pip install -r requirements.txt

CMD ["python", "etlarchive.py"]