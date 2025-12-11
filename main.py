from fastapi import FastAPI
from routes.user_routes import router as userRouter
from routes.protected_route import router as protectedRouter
app = FastAPI()

app.include_router(userRouter,prefix="/users")
app.include_router(protectedRouter,prefix="/protected")

@app.get("/")
async def read_root():
    return {"Hello": "World"}


