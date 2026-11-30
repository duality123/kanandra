import json
import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError, ResponseValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError
from starlette.middleware.cors import CORSMiddleware

from app.routers.dashboard_router import router as dashboard_router
from app.routers.pencacahan_router import router as pencacahan_router
from app.routers.unit_router import router as unit_router
from app.utils.exceptions import GlobalInputException

app = FastAPI(title="Farmspices API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Daftarkan router API

app.include_router(dashboard_router, prefix="/api/dashboard", tags=["dashboard"])
app.include_router(unit_router, prefix="/api/units", tags=["units"])
app.include_router(pencacahan_router, prefix="/api/pencacahan", tags=["pencacahan"])

# Mount static / media jika direktori tersedia
media_dir = Path("app/media")
media_dir.mkdir(parents=True, exist_ok=True)
app.mount("/media", StaticFiles(directory=str(media_dir)), name="media")

# ============================================================
# FRONTEND / NUXT
# ============================================================

FRONTEND_DIR = Path("app/frontend/.output/public")
NUXT_ASSETS_DIR = FRONTEND_DIR / "_nuxt"
NUXT_INDEX = FRONTEND_DIR / "index.html"

# Pastikan folder ada
if FRONTEND_DIR.exists():

    # Static files Nuxt
    app.mount(
        "/_nuxt",
        StaticFiles(directory=str(NUXT_ASSETS_DIR)),
        name="nuxt_assets"
    )

    # Media
    app.mount(
        "/media",
        StaticFiles(directory=str(media_dir)),
        name="media"
    )


# ============================================================
# NUXT SPA FALLBACK
# ============================================================

@app.get("/{path:path}")
async def serve_nuxt_app(path: str):

    # Jangan fallback API ke Nuxt
    if path.startswith("api/"):
        return JSONResponse(
            status_code=404,
            content={"detail": "Not Found"}
        )

    # Jangan fallback asset _nuxt ke index.html
    # Kalau JS/CSS/image tidak ditemukan,
    # kembalikan 404 supaya browser tidak menerima HTML.
    if path.startswith("_nuxt/"):
        return JSONResponse(
            status_code=404,
            content={"detail": "Nuxt asset not found"}
        )

    if not NUXT_INDEX.exists():
        return JSONResponse(
            status_code=404,
            content={"detail": "Frontend build not found"}
        )

    return FileResponse(
        str(NUXT_INDEX),
        media_type="text/html"
    )

def custom_openapi():
    openapi_schema = get_openapi(
        title="SIMOKA API",
        version="1.0.0",
        summary="SISTEM MONITORING KUALITAS AIR API",
        description="this is the api of simoka",
        routes=app.routes,
    )
    openapi_schema["info"]["x-logo"] = {
        "url": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png"
    }
    app.openapi_schema = openapi_schema
    with open("openapi.json", "w", encoding="utf-8") as file:
        json.dump(openapi_schema, file)
    return app.openapi_schema


app.openapi = custom_openapi


def _format_validation_errors(exc: RequestValidationError | ResponseValidationError | ValidationError) -> dict:
    formatted_errors: dict[str, str] = {}
    for idx, error in enumerate(exc.errors()):
        loc = error.get("loc", ())
        if len(loc) > 1:
            field_key = str(loc[1])
        elif len(loc) == 1:
            field_key = str(loc[0])
        else:
            field_key = f"field_{idx}"
        formatted_errors[field_key] = str(error.get("msg", "Invalid input")).replace("Value error, ", "")
    return formatted_errors


@app.exception_handler(500)
async def internal_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=jsonable_encoder({"code": 500, "msg": "Internal Server Error"}),
    )


@app.exception_handler(400)
async def bad_request_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=400,
        content=jsonable_encoder({"code": 400, "msg": "Bad Request Error"}),
    )


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=jsonable_encoder(_format_validation_errors(exc)),
    )


@app.exception_handler(ResponseValidationError)
async def response_validation_exception_handler(request: Request, exc: ResponseValidationError):
    return JSONResponse(
        status_code=422,
        content=jsonable_encoder(_format_validation_errors(exc)),
    )


@app.exception_handler(GlobalInputException)
async def global_input_exception_handler(request: Request, exc: GlobalInputException):
    return JSONResponse(
        status_code=422,
        content=jsonable_encoder(exc.messages),
    )


@app.get("/{path:path}")
async def serve_nuxt_app(path: str):
    if path.startswith("api/"):
        return JSONResponse(status_code=404, content={"detail": "Not Found"})

    nuxt_index = Path("app/frontend/.output/public/index.html")
    if nuxt_index.exists():
        return FileResponse(str(nuxt_index), media_type="text/html")

    return JSONResponse(status_code=404, content={"detail": "Frontend build not found"})