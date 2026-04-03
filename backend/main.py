from fastapi import FastAPI
import uvicorn 
from app.routes.issues import router as issues_router
from app.routes.auth import router as auth_routes
from app.middleware.timer import timer_middleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.middleware("http")(timer_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(issues_router)
app.include_router(auth_routes)

if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host ="localhost",
        port =8000,
        reload=True
    )
