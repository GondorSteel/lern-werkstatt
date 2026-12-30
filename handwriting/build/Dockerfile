FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
      libpango-1.0-0 libpangoft2-1.0-0 poppler-utils \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir weasyprint==70.0 fonttools==4.69.1
RUN useradd -m -u 1000 app
USER app
WORKDIR /work
