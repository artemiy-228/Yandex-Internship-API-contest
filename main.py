import argparse

import uvicorn
from fastapi import FastAPI

from routers import router

app = FastAPI()
app.include_router(router)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080, help="Port")
    args = parser.parse_args()

    uvicorn.run(app, host="0.0.0.0", port=args.port)
