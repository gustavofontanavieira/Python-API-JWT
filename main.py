from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
async def base():
    try:
        return {"hello world"}
    except Exception as e:
        raise e
    
    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)