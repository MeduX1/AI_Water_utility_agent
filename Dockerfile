FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 5. The Ollama Network Bridge (CRITICAL)
# By default, the ollama python library looks for 'localhost:11434'.
# Inside a Docker container, 'localhost' means the container itself!
# We set this environment variable so Docker knows to look outside the 
# container at your actual laptop's hardware to find the Llama 3.2 model.
ENV OLLAMA_HOST=http://host.docker.internal:11434

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]