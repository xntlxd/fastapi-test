import uvicorn
import random

from typing import Union

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


class AnswerSchema(BaseModel):
    """
    The class that I will use to return the response
    """

    data: Union[dict | list] | None = []
    message: str | None = "No detail"
    cached: bool | None = False


app = FastAPI(
    title="PytestAPI",
)

# Create a list with items
#! YOU SHOULD NOT DO THIS IN PRODUCTION
items = [
    {
        "id": 1,
        "name": "Item 1",
        "description": "This is item 1",
        "price": round(random.randint(1, 1000) / random.randint(1, 10), 2),
    },
    {
        "id": 2,
        "name": "Item 2",
        "description": "This is item 2",
        "price": round(random.randint(1, 1000) / random.randint(1, 10), 2),
    },
    {
        "id": 3,
        "name": "Item 3",
        "description": "This is item 3",
        "price": round(random.randint(1, 1000) / random.randint(1, 10), 2),
    },
    {
        "id": 4,
        "name": "Item 4",
        "description": "This is item 4",
        "price": round(random.randint(1, 1000) / random.randint(1, 10), 2),
    },
    {
        "id": 5,
        "name": "Item 5",
        "description": "This is item 5",
        "price": round(random.randint(1, 1000) / random.randint(1, 10), 2),
    },
]


@app.get("/", response_model=AnswerSchema, summary="Hello world!", tags=["Root"])
async def root():
    """
    A root endpoint that simply says "Hello world!"
    """
    return AnswerSchema(data={"ping": "pong!"}, message="Hello world!")


@app.get(
    "/items/{item_id}",
    response_model=AnswerSchema,
    summary="Getting an item by ID",
    tags=["Items"],
)
async def get_item(item_id: int):
    """
    Getting an item from a list by its ID
    """
    # Validate that item_id is positive
    if item_id < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Item ID must be greater than 1!",
        )

    # Search for item in the list
    for item in items:
        if item["id"] == item_id:
            return AnswerSchema(data=item, message="Item found!")
    else:  # No item found after checking all items
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found!"
        )



if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
