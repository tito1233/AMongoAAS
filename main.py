import uvicorn
from fastapi import FastAPI

from routers import routers

app = FastAPI()
app.include_router(routers.router)

def main():
    uvicorn.run("postgres:app",reload=True)


if __name__ == "__main__":
    main()
