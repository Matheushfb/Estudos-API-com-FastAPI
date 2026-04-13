from fastapi import APIRouter

from app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse, summary="Healthcheck da API")
async def healthcheck() -> HealthResponse:
    """
    Healthcheck da API para verificar se a API está funcionando corretamente.
    
    """
    return HealthResponse(status="ok", service="estudo-api")

