# 🌊 Containerized AI Utility Dispatch Agent

A production-ready, containerized AI backend designed to autonomously monitor municipal water network telemetry and generate emergency dispatch plans using stateful LLM routing. 

This project bridges the gap between theoretical AI and deployable MLOps by encasing a LangGraph-powered decision engine within a network-isolated Docker environment. It is designed to handle real-world utility logic, minimizing compute waste by only triggering the LLM pipeline when critical anomalies (e.g., pipe bursts, valve failures) are detected in the network.



## 🏗️ System Architecture & Tech Stack

- **REST API:** `FastAPI` & `Uvicorn`
- **Stateful AI Engine:** `LangGraph` 
- **Local LLM:** `Ollama` (Llama 3.2)
- **MLOps & Infrastructure:** `Docker` 

### The LangGraph Decision Flow
The AI acts as an autonomous dispatcher rather than a simple chatbot. It utilizes a **Conditional Edge Graph**:
1. **Detector Node:** Receives live PSI and GPM telemetry. Evaluates mathematically if the system is healthy.
2. **Conditional Router:** - *If Healthy:* Terminates the graph immediately to save compute resources.
   - *If Anomaly Detected:* Routes the data to the LLM Dispatcher.
3. **Dispatcher Node:** Prompts Llama 3.2 to generate a strict, 3-step emergency mitigation plan for repair crews.
4. **Alert Node:** Formats the payload into a priority response object.

## 🚀 Getting Started

### Prerequisites
- Docker Desktop
- Ollama installed locally with the Llama 3.2 model pulled (`ollama run llama3.2`)

### Installation & Deployment

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/utility-ai-agent.git](https://github.com/YOUR_USERNAME/utility-ai-agent.git)
   cd utility-ai-agent
