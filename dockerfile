FROM python:3.13-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# اول فایل requirements رو کپی کن
COPY requirement.txt /app/

RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirement.txt

# محتویات پوشه core رو مستقیم داخل /app کپی کن
COPY ./core/ /app/
