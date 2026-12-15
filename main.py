from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from API import admin, auth, catalog, events, game
from Exceptions.BusinessLogic.errors import BusinessError, Kind

STATUS: dict[Kind, int] = {
    "unauthorized": 401, "forbidden": 403, "not_found": 404, "rule": 409, "invalid": 422, "internal": 500}


app = FastAPI()
app.include_router(admin.router)
app.include_router(catalog.router)
app.include_router(events.router)
app.include_router(auth.router)
app.include_router(game.router)


@app.exception_handler(BusinessError)
async def business_error(request: Request, error: BusinessError) -> JSONResponse:
    return JSONResponse({"detail": error.message}, STATUS[error.kind])


@app.exception_handler(RequestValidationError)
async def invalid_request(request: Request, error: RequestValidationError) -> JSONResponse:
    return JSONResponse({"detail": "Проверьте правильность заполнения полей"}, 422)
