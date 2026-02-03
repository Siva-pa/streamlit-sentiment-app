FROM python:3.10-slim

WORKDIR /app

COPY app.py /app

RUN pip install --no-cache-dir streamlit textblob \
    && python -m textblob.download_corpora

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
