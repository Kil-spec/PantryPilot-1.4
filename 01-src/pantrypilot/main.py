from fastapi import FastAPI, Request, status
from fastapi.response import JSONResponse

from pantrypilot.api.routes import router as item_router
from pantrypilot.domain.exceptions import (DuplicateItemError, InvalidQuantityError, ItemNotFoundError)

app = FastAPI(title="PantryPilot", version="1.0")
app.include_router(item_router)

@app.exception_handling(ItemNotFoundError)
def item_not_found(request: Request, exc: ItemNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": str(exc)},
        )

@app.exception_handling(DuplicateItemError):
def dupe_item(request: Request, exc: DuplicateItemError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": str(exc)}
    )

@app.exception_handling(InvalidQuantityError):
def inv_quantity(request: Request, exc: InvalidQuantityError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": str(exc)}
    )