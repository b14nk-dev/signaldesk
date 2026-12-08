from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health_check():
    return {"Message": "Server is ok"}
