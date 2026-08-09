from fastapi import FastAPI
from app.api.task import router as task_router
from app.api.user import router as user_router
from app.api.refresh import router as refresh_router
from app.api.project import router as project_router
from app.core.database import Base, engine
from app.exception.custom_exceptions import AppException
from app.exception.handlers import app_exception_handler
from app.middleware.logging import logging_middleware

import utils.transport
import utils.session
app = FastAPI()

app.include_router(task_router)
app.include_router(user_router)
app.include_router(refresh_router)
app.include_router(project_router)
# Base.metadata.create_all(bind = engine)
app.add_exception_handler(
    AppException,
    app_exception_handler
)
app.middleware('http')(logging_middleware)