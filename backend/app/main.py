from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.routers.game_router import router as game_router
from app.routers.health import router as health_router

app = FastAPI(
    title="Қадам (Проект-тест) API",
    version="0.1.0",
    description="Оқу процесін, тестілеуді және жергілікті LLM мүмкіндіктерін біріктіретін платформа",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)
app.include_router(health_router)
app.include_router(game_router)
