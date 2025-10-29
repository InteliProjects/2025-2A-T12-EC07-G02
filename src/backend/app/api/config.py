from fastapi import APIRouter
from app.api.routes import user_routes
from app.api.routes import role_routes
from app.api.routes import maintenance_routes
from app.api.routes import machine_routes
from app.api.routes import model_routes
from app.api.routes import daily_time_routes
from app.api.routes import prediction_made_routes
from app.api.routes import predict_routes
from app.api.routes import model_machine_routes

router = APIRouter()


# Aqui inclue rotas de cada coisa que criarmos
router.include_router(user_routes.router, prefix="/user", tags=["Users"])
router.include_router(role_routes.router, prefix="/role", tags=["Roles"])
router.include_router(maintenance_routes.router, prefix="/maintenance", tags=["Maintenances"])
router.include_router(machine_routes.router, prefix="/machine", tags=["Machines"])
router.include_router(model_routes.router, prefix="/model", tags=["Models"])
router.include_router(daily_time_routes.router, prefix="/daily-time", tags=["Daily Times"])
router.include_router(prediction_made_routes.router, prefix="/prediction-made", tags=["Predictions Made"])
router.include_router(predict_routes.router, prefix="/predict", tags=["Predict - API Model"])
router.include_router(model_machine_routes.router, prefix="/model_machine", tags=["Model Machine"])

