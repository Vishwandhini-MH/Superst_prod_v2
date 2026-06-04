FROM apache/superset:6.1.0
 
USER root
 
COPY requirements.txt /app/requirements.txt
 
RUN . /app/.venv/bin/activate && \
    uv pip install --no-cache-dir -r /app/requirements.txt
 
USER superset