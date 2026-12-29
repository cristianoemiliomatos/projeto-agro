from pydantic import BaseModel, Field
from datetime import date
from database.connect import connect

class AreaInput(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    tamanho:float = Field(gt=0)
    cultura: str = Field(min_length=2, max_length=100)



class InsumosInput(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    quantidade:int = Field(gt=0, le=1000)
    preco: float = Field(gt=0)

class AplicacaoInput(BaseModel):
    id_insumo: int = Field(gt=0)
    id_area: int = Field(gt=0)

class Admininput(BaseModel):
    login: str = Field(min_length=2, max_length=100)
    senha: str = Field(min_length=2, max_length=100)

class Historico(BaseModel):
    id_insumo: int = Field(gt=0)
    id_area: int = Field(gt=0)
    data: date 
    cultura: str = Field(min_length=2, max_length=100)

class AreasLoteInput(BaseModel):
    areas: list[AreaInput]

class DeleteArea(BaseModel):
    id: int = Field(gt=0)