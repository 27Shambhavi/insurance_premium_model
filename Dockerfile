FROM python:3.11-slim AS builder

RUN apt-get update && apt-get install -y \
    build-essential gfortran gcc g++ python3-dev \
    libgomp1 libstdc++6 && rm -rf /var/lib/apt/lists/*

WORKDIR /builder

COPY requirements.txt .

RUN pip install --prefix=/install --no-cache-dir -r requirements.txt


FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    libgomp1 libstdc++6 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY --from=builder /install /usr/local
COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
