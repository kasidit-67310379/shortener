# Dockerfile แบบ multi-stage ของแอปลิงก์สั้น
#   stage 1 (builder): ติดตั้ง dependency ลง venv ที่ /opt/venv
#   stage 2 (runtime): คัดลอกเฉพาะ venv กับโค้ดแอปมา ไม่มี cache ของ pip และไฟล์ที่ไม่จำเป็น
# build:  docker build -t shortener:ch04 .

# ---------- stage 1: builder ----------
FROM python:3.12-slim AS builder
RUN python -m venv /opt/venv
# คัดลอก requirements.txt ก่อนโค้ด: ถ้าแก้แค่โค้ด Docker ใช้ layer ที่ติดตั้งแพ็กเกจจาก cache ได้เลย
COPY requirements.txt .
RUN /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

# ---------- stage 2: runtime ----------
FROM python:3.12-slim
# ไม่เขียนไฟล์ .pyc และพิมพ์ log ออก stdout ทันที (ไม่ค้างใน buffer)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH" \
    DATABASE_PATH=/app/data/links.db
# สร้าง user ธรรมดาชื่อ app (ไม่ใช่ root) และโฟลเดอร์ data ที่ user นี้เขียนได้ (ไว้ใช้กับ SQLite)
RUN useradd --create-home --uid 10001 app \
    && mkdir -p /app/data && chown app:app /app/data
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY app/ ./app/
USER app
EXPOSE 8000
# Docker เรียก /healthz ทุก 10 วินาที ถ้าล้ม 3 ครั้งติดกันสถานะจะเป็น unhealthy
# ใช้ python ที่มีอยู่แล้วใน image แทน curl (python:3.12-slim ไม่มี curl)
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/healthz', timeout=2)"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
