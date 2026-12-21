from fastapi import FastAPI, Request
from database import Database
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from routers import auth

app = FastAPI(title="ShopEase API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

app.include_router(auth.router)


@app.get("/health/db")
def database_health(db: Database):
    with db.cursor() as cursor:
        cursor.execute("SELECT DATABASE()")
        (database_name,) = cursor.fetchone()

    return {
        "database": database_name,
        "status": "DB Connected"
    }


@app.exception_handler(RequestValidationError)
async def validation_error(
    request: Request,
    exc: RequestValidationError
):
    if request.method == "POST" and request.url.path == "/auth/register":
        detail = [
            {
                "loc": error["loc"],
                "msg": error["msg"],
                "type": error["type"]
            }
            for error in exc.errors()
        ]

        return JSONResponse(
            status_code=422,
            content={"detail": detail}
        )

    return await request_validation_exception_handler(request, exc)


@app.get("/test-db")
def test_db(db: Database):
    with db.cursor() as cursor:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()

    return {
        "status": "Connected to MySQL",
        "result": result
    }

@app.get('/products')
def get_products(db:Database):
    with db.cursor(dictionary=True) as cursor:
        cursor.execute(
            """SELECT id,name,brand,price,image,category,budget,
            rating from catalog_products order by id"""
        )
        return cursor.fetchall()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)