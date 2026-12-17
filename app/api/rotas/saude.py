from fastapi import APIRouter

router = APIRouter(tags=["saúde"])


@router.get("/saude")
def saude() -> dict[str, str]:
    return {"status": "ok"}
