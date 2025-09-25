from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.config import Config
import jwt
import time


app = FastAPI()

JWT_SECRET = Config.SECRET_KEY
JWT_ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/token")
async def issue_token():
    payload = {
        "sub": "user1",
        "role": "admin",
        "iat": int(time.time()),
        "exp": int(time.time()) + 3600
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}


async def jwt_auth(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        if payload.get("exp") < int(time.time()):
            raise HTTPException(status_code=401, detail="Token expired")
        return payload
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


@app.get("/api/v1/orders")
async def get_orders(user=Depends(jwt_auth)):
    return {"message": f"Orders list for user {user['sub']} with role {user['role']}"}


@app.get("/")
async def root():
    return {"message": "Welcome to API Gateway"}
