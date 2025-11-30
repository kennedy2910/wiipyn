from fastapi import FastAPI

# IMPORTS ÚNICOS E CORRETOS
from app.modules.users.router import router as users_router
from app.modules.assessments.router_qi import router as qi_router
from app.modules.assessments_voc.router import router as voc_router
from app.modules.reports.router import router as reports_router
# Atenção: remover router_report se for duplicado
# from app.modules.results.router_report import router as report_router

# CRIA UMA ÚNICA INSTÂNCIA FASTAPI
app = FastAPI(
    title="WIIPYN API",
    version="0.3.0"
)

@app.get("/health")
def health():
    return {"status": "ok"}

# REGISTRO DE ROTAS — APENAS UMA VEZ
app.include_router(users_router, prefix="/auth", tags=["Users"])
app.include_router(qi_router, prefix="/assessments/qi", tags=["Assessments"])
app.include_router(voc_router, prefix="/assessments/voc", tags=["Vocational"])
app.include_router(reports_router, prefix="/reports", tags=["Reports"])

# Se existir outro módulo reports, REMOVA ele do backend
# app.include_router(report_router, prefix="/reports")
