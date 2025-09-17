from fastapi import FastAPI
import uvicorn
from src.schemas.login_schema import LoginPayload

from src.services.jwt_login import loginJWT



app = FastAPI()

@app.get("/")
async def base():
    try:
        return {"hello world"}
    except Exception as e:
        raise e
    
@app.post("/login")
async def login(payload: LoginPayload):
    try:
        serviceLogin = loginJWT()
        return serviceLogin.createAcessToken(payload)
    except Exception as e:
        raise e
    
    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)