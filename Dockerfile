FROM python:3.13-slim

# Install system dependencies required by OpenCV (libxcb and X11/graphics libs)
# and build tools required to compile dlib (a dependency of face-recognition)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    libxcb1 \
    libxkbcommon0 \
    libdbus-1-3 \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    libx11-6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
