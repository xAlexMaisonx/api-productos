from fastapi import FastAPI

app = FastAPI(title="OmniTrace Framework")

@app.get("/")
def read_root():
    return {"status": "success", "message": "OmniTrace Framework backend operativo."}