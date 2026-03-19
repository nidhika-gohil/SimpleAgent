import uvicorn

from app.core.config import settings
def main():
    uvicorn.run(
        "app.main:api",
        host=settings.HOST,
        port=settings.UVICORN_PORT,
        reload=settings.RELOAD
    )

if __name__ == "__main__":
    main()
