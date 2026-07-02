from fastapi import FastAPI
import uvicorn
from datetime import datetime

app = FastAPI(title="${{ values.serviceName }}", description="${{ values.description }}")

@app.get("/")
def root():
    return {"service": "${{ values.serviceName }}", "status": "running", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=${{ values.port }})
