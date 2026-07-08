FROM python:3.13-slim

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/main.py .

# Non-root user: required by the platform's disallow-root Kyverno policy
# (and just good hygiene - previews run arbitrary PR code). uid 1000 is
# what the preview chart's securityContext.runAsUser expects.
RUN useradd --uid 1000 --user-group --create-home appuser
USER 1000

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
