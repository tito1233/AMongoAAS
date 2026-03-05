import uvicorn
from fastapi import FastAPI

from routers import routers

app = FastAPI()
app.include_router(routers.router)

def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()

