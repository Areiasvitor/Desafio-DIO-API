from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from fastapi_pagination import Page, add_pagination, paginate
from database import Base, engine, get_db
from models import Atleta
from schemas import AtletaCreate, AtletaResponse
from crud import criar_atleta, listar_atletas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Workout API")

@app.post("/atletas", response_model=AtletaResponse)
def criar_atleta_endpoint(atleta: AtletaCreate, db: Session = Depends(get_db)):
    return criar_atleta(db, atleta)

@app.get("/atletas", response_model=Page[AtletaResponse])
def listar_atletas_endpoint(
    nome: str = Query(None),
    cpf: str = Query(None),
    db: Session = Depends(get_db)
):
    atletas = listar_atletas(db, nome, cpf)
    return paginate(atletas)

add_pagination(app)
