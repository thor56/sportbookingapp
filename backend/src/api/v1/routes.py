from fastapi import APIRouter
from .vendor_demo import router as vendor_demo_router
from .venues import router as venues_router


router = APIRouter()
router.include_router(vendor_demo_router)
router.include_router(venues_router)

@router.get("/test")
def test():
    return {"msg": "API working"}
