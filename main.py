import uvicorn

from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel

class AnswerSchema(BaseModel):
    data: Union[dict | list] | None = []
    message: str | None = "No detail"
    cached: bool | None = False

app = FastAPI(
    title="PytestAPI"
)

@app.get("/", response_model=AnswerSchema, summary="Hello world!", tags=["Root"])
async def root():
    return AnswerSchema(
        data={
            "ping": "pong!"
        }, message="Hello world!"
    )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        reload=True
    )