from .user_router import router as user_routes
from .chat_router import router as chat_routes
from .loader_router import router as loader_routes


__all__ = [
    user_routes,
    chat_routes,
    loader_routes
]