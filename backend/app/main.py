from fastapi import FastAPI

from app.api.routes import (
    auth,
    media,
    information,
    search,
    collections,
    dashboard,
    admin
)
from app.core.logging import setup_logging
import app.models.user
import app.models.collection
import app.models.document
import app.models.media
import app.models.metadata
import app.models.audit_log

from app.core.exceptions import register_exception_handlers


app = FastAPI(

    title="CWS Media & Information Hub",

    description=(
        "Internal wildlife media and institutional "
        "information retrieval platform."
    ),

    version="1.0.0"

)

setup_logging()

app = FastAPI(
    title="CWS Media & Information Hub",
    description="Internal wildlife media and information retrieval platform.",
    version="1.0.0"
)

register_exception_handlers(app)


# Register API routers

app.include_router(
    auth.router,
    prefix="/api"
)

app.include_router(
    media.router,
    prefix="/api"
)

app.include_router(
    information.router,
    prefix="/api"
)

app.include_router(
    search.router,
    prefix="/api"
)

app.include_router(
    collections.router,
    prefix="/api"
)

app.include_router(
    dashboard.router,
    prefix="/api"
)

app.include_router(
    admin.router,
    prefix="/api"
)


@app.get("/")
def root():

    return {
        "message": "CWS Media & Information Hub API is running."
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }